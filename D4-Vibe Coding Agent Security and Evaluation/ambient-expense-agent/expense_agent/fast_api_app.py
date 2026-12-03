# Copyright 2026 Google LLC
#
# Licensed under the Apache License, Version 2.0 (the "License");
# you may not use this file except in compliance with the License.
# You may obtain a copy of the License at
#
#     https://www.apache.org/licenses/LICENSE-2.0
#
# Unless required by applicable law or agreed to in writing, software
# distributed under the License is distributed on an "AS IS" BASIS,
# WITHOUT WARRANTIES OR CONDITIONS OF ANY KIND, either express or implied.
# See the License for the specific language governing permissions and
# limitations under the License.

"""Ambient expense-agent web service.

Stands up a local FastAPI server on port 8080 that accepts Pub/Sub push
messages at ``POST /pubsub``, normalizes the subscription path to a short
name, and feeds each event through the ADK workflow graph via
``Runner.run_async``.

Usage::

    python -m expense_agent.fast_api_app          # direct
    uvicorn expense_agent.fast_api_app:app --port 8080   # via uvicorn

Or via the Makefile::

    make serve
"""

from __future__ import annotations

import json
import logging
import os
from contextlib import asynccontextmanager
from typing import Any

from dotenv import load_dotenv
from fastapi import FastAPI, Request
from fastapi.responses import JSONResponse
from google.adk.artifacts import InMemoryArtifactService
from google.adk.runners import Runner
from google.adk.sessions.in_memory_session_service import InMemorySessionService
from google.genai import types

load_dotenv()

logger = logging.getLogger(__name__)
logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s  %(levelname)-8s  %(name)s  %(message)s",
)

# ---------------------------------------------------------------------------
# Process-wide singletons — created once in the lifespan context manager
# ---------------------------------------------------------------------------

_session_service = InMemorySessionService()
_artifact_service = InMemoryArtifactService()

AGENT_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


@asynccontextmanager
async def lifespan(application: FastAPI):
    """Create the ADK Runner once and store it on ``app.state``."""
    from expense_agent.agent import app as adk_app

    runner = Runner(
        app=adk_app,
        session_service=_session_service,
        artifact_service=_artifact_service,
        auto_create_session=True,
    )
    application.state.runner = runner
    application.state.app_name = adk_app.name
    logger.info("ADK Runner initialised for app '%s'", adk_app.name)
    yield


# ---------------------------------------------------------------------------
# FastAPI application — otel_to_cloud=False (no Cloud exporters)
# ---------------------------------------------------------------------------

app = FastAPI(
    title="ambient-expense-agent",
    description=(
        "Event-driven expense agent. POST Pub/Sub push messages to /pubsub."
    ),
    lifespan=lifespan,
)


def _normalize_subscription(subscription: str) -> str:
    """Turn a fully-qualified Pub/Sub subscription path into a short name.

    ``projects/my-proj/subscriptions/expense-sub``  →  ``expense-sub``

    If the input is already a bare name, return it unchanged.
    """
    return subscription.rsplit("/", 1)[-1]


@app.post("/pubsub")
async def handle_pubsub(request: Request) -> JSONResponse:
    """Accept a Pub/Sub push message and run it through the expense workflow.

    Expected body (standard Pub/Sub push envelope)::

        {
          "message": {
            "data": "<base64-encoded JSON>",
            "attributes": { ... }
          },
          "subscription": "projects/P/subscriptions/S"
        }

    The ``subscription`` field is normalised to a short name and used as the
    ADK ``user_id`` so session records stay readable.
    """
    body: dict[str, Any] = await request.json()

    # --- Normalise subscription → user_id ---
    raw_sub = body.get("subscription", "local-test")
    user_id = _normalize_subscription(raw_sub)
    logger.info("Pub/Sub push received — subscription=%s  user=%s", raw_sub, user_id)

    # --- Build the user message for the workflow ---
    # Forward the full body as a JSON string so parse_expense_email can
    # handle both Pub/Sub-wrapped and direct payloads.
    message_payload = body.get("message", body)
    user_message = types.Content(
        role="user",
        parts=[types.Part(text=json.dumps(message_payload))],
    )

    # --- Run the workflow ---
    runner: Runner = request.app.state.runner
    session = await _session_service.create_session(
        app_name=request.app.state.app_name,
        user_id=user_id,
    )

    collected_events: list[dict[str, Any]] = []
    async for event in runner.run_async(
        user_id=user_id,
        session_id=session.id,
        new_message=user_message,
    ):
        event_dict: dict[str, Any] = {
            "author": getattr(event, "author", "agent"),
        }
        if hasattr(event, "content") and event.content:
            raw_content = event.content.model_dump(exclude_none=True)
            event_dict["content"] = json.loads(json.dumps(raw_content, default=str))
        if hasattr(event, "actions") and event.actions:
            event_dict["actions"] = str(event.actions)
        collected_events.append(event_dict)
        logger.info("Event: author=%s", event_dict["author"])

    logger.info(
        "Workflow complete — %d events emitted for user=%s session=%s",
        len(collected_events),
        user_id,
        session.id,
    )

    return JSONResponse(
        content={
            "status": "ok",
            "user_id": user_id,
            "session_id": session.id,
            "events": collected_events,
        }
    )


@app.get("/health")
async def health() -> dict[str, str]:
    """Simple liveness probe."""
    return {"status": "healthy"}


# ---------------------------------------------------------------------------
# Main
# ---------------------------------------------------------------------------

if __name__ == "__main__":
    import uvicorn

    uvicorn.run(app, host="0.0.0.0", port=8080)
