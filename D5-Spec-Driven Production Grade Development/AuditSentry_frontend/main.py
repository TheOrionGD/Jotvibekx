import os
import sys
import logging
import asyncio
import sqlite3
from typing import List, Optional
from fastapi import FastAPI, HTTPException
from fastapi.responses import HTMLResponse, JSONResponse
from pydantic import BaseModel
from dotenv import load_dotenv

# Add paths dynamically to make importing expense_agent reliable
current_dir = os.path.dirname(os.path.abspath(__file__))
parent_dir = os.path.dirname(current_dir)
sys.path.append(parent_dir)
sys.path.append(os.path.join(parent_dir, "ambient-expense-agent"))

# Try importing ADK modules
try:
    from google.adk.sessions.vertex_ai_session_service import VertexAiSessionService
    from google.adk.sessions.sqlite_session_service import SqliteSessionService
    from google.adk.runners import Runner
    from google.genai import types
    from expense_agent.agent import app as adk_app
except ImportError as e:
    logging.error(f"Failed to import ADK or expense_agent components: {e}")
    adk_app = None

# Load environment variables
load_dotenv()

# Configure logging
logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(name)s - %(message)s"
)
logger = logging.getLogger("manager_dashboard")

app = FastAPI(
    title="Manager Dashboard Service",
    description="Stand-alone service to review and resolve pending expense approval tasks."
)

class ActionRequest(BaseModel):
    approved: bool
    interrupt_id: str

def get_sqlite_db_path() -> Optional[str]:
    """Finds the local sqlite session database path if it exists."""
    possible_paths = [
        "ambient-expense-agent/expense_agent/.adk/session.db",
        "../ambient-expense-agent/expense_agent/.adk/session.db",
        "expense_agent/.adk/session.db"
    ]
    for path in possible_paths:
        abs_path = os.path.abspath(os.path.join(current_dir, "..", path))
        if os.path.exists(abs_path):
            return abs_path
        if os.path.exists(path):
            return os.path.abspath(path)
    return None

@app.get("/", response_class=HTMLResponse)
async def serve_dashboard():
    """Serves the interactive manager dashboard HTML page."""
    index_path = os.path.join(current_dir, "index.html")
    try:
        with open(index_path, "r", encoding="utf-8") as f:
            return HTMLResponse(content=f.read())
    except FileNotFoundError:
        logger.error("index.html not found in current directory.")
        raise HTTPException(status_code=404, detail="index.html template not found")

@app.get("/api/pending")
async def get_pending_approvals():
    """Queries the session service to retrieve unresolved approvals.

    Supports both Vertex AI (when environment variables are set) and local SQLite
    fallback mode for development.
    """
    gcp_project = os.environ.get("GOOGLE_CLOUD_PROJECT") or os.environ.get("GCP_PROJECT")
    agent_runtime_id = os.environ.get("AGENT_RUNTIME_ID")
    location = os.environ.get("GOOGLE_CLOUD_AGENT_ENGINE_LOCATION") or os.environ.get("GOOGLE_CLOUD_LOCATION") or "us-central1"

    app_name = "expense_agent"
    use_vertex = bool(gcp_project and agent_runtime_id)

    try:
        if use_vertex:
            logger.info(f"Enterprise Mode: Listing sessions from Vertex AI ({agent_runtime_id})")
            session_service = VertexAiSessionService(
                project=gcp_project,
                location=location,
                agent_engine_id=agent_runtime_id
            )
        else:
            db_path = get_sqlite_db_path()
            if not db_path:
                logger.error("No Vertex AI credentials and local session.db not found.")
                return JSONResponse(
                    status_code=500,
                    content={"error": "Required environment variables (GOOGLE_CLOUD_PROJECT/AGENT_RUNTIME_ID) or local session.db not found."}
                )
            logger.info(f"Local Dev Mode: Listing sessions from local SQLite DB ({db_path})")
            session_service = SqliteSessionService(db_path=db_path)

        # List all sessions
        sessions_response = await session_service.list_sessions(app_name=app_name)
        sessions = sessions_response.sessions

        # Fetch histories concurrently
        async def fetch_full_session(sess):
            try:
                return await session_service.get_session(
                    app_name=app_name,
                    user_id=sess.user_id,
                    session_id=sess.id
                )
            except Exception as e:
                logger.warning(f"Failed to fetch history for session {sess.id} (user: {sess.user_id}): {e}")
                return None

        tasks = [fetch_full_session(s) for s in sessions]
        full_sessions = await asyncio.gather(*tasks)

        pending_approvals = []

        for session in full_sessions:
            if not session or not session.events:
                continue

            pending_by_id = {}
            compliance_review = None

            # Iterate through all events to find pending function calls and responses
            for event in session.events:
                # Capture LLM review agent's output text
                if event.author == "review_agent" and event.content and event.content.parts:
                    for part in event.content.parts:
                        if part.text:
                            compliance_review = part.text

                # Parse parts for function calls or responses
                if event.content and event.content.parts:
                    for part in event.content.parts:
                        # Identify an input request event (function call)
                        if part.function_call and part.function_call.name == "adk_request_input":
                            fc = part.function_call
                            if fc.id:
                                args = fc.args or {}
                                expense_payload = args.get("expense") or args.get("payload") or {}
                                msg = args.get("message") or "Expense requires manager approval. Approve or reject."
                                pending_by_id[fc.id] = {
                                    "session_id": session.id,
                                    "interrupt_id": fc.id,
                                    "expense": expense_payload,
                                    "message": msg,
                                    "timestamp": event.timestamp,
                                    "compliance_review": None
                                }
                        # Identify an input response event (function response)
                        elif part.function_response and part.function_response.name == "adk_request_input":
                            fr = part.function_response
                            if fr.id in pending_by_id:
                                del pending_by_id[fr.id]

            # Bind compliance review to active pending approvals
            if compliance_review:
                for item in pending_by_id.values():
                    item["compliance_review"] = compliance_review

            pending_approvals.extend(pending_by_id.values())

        # Sort the final list by timestamp descending
        pending_approvals.sort(key=lambda x: x["timestamp"], reverse=True)
        return pending_approvals

    except Exception as e:
        logger.error(f"Error querying pending approvals: {e}", exc_info=True)
        return JSONResponse(
            status_code=500,
            content={"error": f"Failed to query pending approvals: {str(e)}"}
        )

@app.post("/api/action/{session_id}")
async def resume_session(session_id: str, request_data: ActionRequest):
    """Resumes the paused session with approval/rejection decision."""
    gcp_project = os.environ.get("GOOGLE_CLOUD_PROJECT") or os.environ.get("GCP_PROJECT")
    agent_runtime_id = os.environ.get("AGENT_RUNTIME_ID")
    location = os.environ.get("GOOGLE_CLOUD_AGENT_ENGINE_LOCATION") or os.environ.get("GOOGLE_CLOUD_LOCATION") or "us-central1"

    use_vertex = bool(gcp_project and agent_runtime_id)

    # Resume payload matches the required SDK user-input structure
    resume_payload = {
        "role": "user",
        "parts": [
            {
                "function_response": {
                    "id": request_data.interrupt_id,
                    "name": "adk_request_input",
                    "response": {
                        "approved": request_data.approved
                    }
                }
            }
        ]
    }

    try:
        if use_vertex:
            logger.info(f"Enterprise Mode: Resuming session {session_id} on Vertex AI")
            def call_agent_engine_query():
                vertexai.init(project=gcp_project, location=location)
                engine = AgentEngine(agent_runtime_id)
                return engine.query(
                    message=resume_payload,
                    user_id="default-user",
                    session_id=session_id
                )
            response = await asyncio.to_thread(call_agent_engine_query)
            return {"status": "success", "response": response}
        else:
            db_path = get_sqlite_db_path()
            if not db_path:
                raise HTTPException(status_code=500, detail="Local session.db database not found.")

            logger.info(f"Local Dev Mode: Resuming session {session_id} locally")
            
            # Fetch user_id for the session from database to avoid session ownership errors
            conn = sqlite3.connect(db_path)
            cursor = conn.cursor()
            cursor.execute("SELECT user_id FROM sessions WHERE id = ?", (session_id,))
            row = cursor.fetchone()
            conn.close()

            if not row:
                raise HTTPException(status_code=404, detail=f"Session {session_id} not found in database.")
            user_id = row[0]

            # Reconstruct the decision message object
            decision_message = types.Content(
                role="user",
                parts=[
                    types.Part(
                        function_response=types.FunctionResponse(
                            id=request_data.interrupt_id,
                            name="adk_request_input",
                            response={"approved": request_data.approved}
                        )
                    )
                ]
            )

            # Initialize local session service & runner
            session_service = SqliteSessionService(db_path=db_path)
            runner = Runner(
                app=adk_app,
                session_service=session_service,
                auto_create_session=True
            )

            # Run local workflow async generator until complete
            events_emitted = []
            async for event in runner.run_async(
                user_id=user_id,
                session_id=session_id,
                new_message=decision_message
            ):
                events_emitted.append(event.id)

            return {"status": "success", "local_events_processed": len(events_emitted)}

    except Exception as e:
        logger.error(f"Error resuming session {session_id}: {e}", exc_info=True)
        raise HTTPException(
            status_code=500,
            detail=f"Failed to resume session: {str(e)}"
        )

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8081)
