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

"""Trace generator — runs eval scenarios through the ADK workflow locally.

Reads ``tests/eval/datasets/basic-dataset.json``, feeds each case through the
expense-processing workflow via ``Runner.run_async``, intercepts HITL
``RequestInput`` events (auto-approving clean requests and rejecting injection-
flagged ones), and serialises the full trace for every case into
``artifacts/traces/generated_traces.json``.

Usage::

    python tests/eval/generate_traces.py
"""

from __future__ import annotations

import asyncio
import json
import logging
import os
import sys
from pathlib import Path
from typing import Any

# Ensure project root is importable
PROJECT_ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(PROJECT_ROOT))

from dotenv import load_dotenv

load_dotenv(PROJECT_ROOT / ".env")

from google.adk.artifacts import InMemoryArtifactService
from google.adk.runners import Runner
from google.adk.sessions.in_memory_session_service import InMemorySessionService
from google.genai import types

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s  %(levelname)-8s  %(name)s  %(message)s",
)
logger = logging.getLogger(__name__)

# ---------------------------------------------------------------------------
# Paths
# ---------------------------------------------------------------------------

DATASET_PATH = PROJECT_ROOT / "tests" / "eval" / "datasets" / "basic-dataset.json"
TRACES_DIR = PROJECT_ROOT / "artifacts" / "traces"
TRACES_FILE = TRACES_DIR / "generated_traces.json"


def _event_to_dict(event: Any) -> dict[str, Any]:
    """Convert an ADK Event into a JSON-serialisable dictionary."""
    d: dict[str, Any] = {"author": getattr(event, "author", "agent")}

    if hasattr(event, "content") and event.content:
        try:
            d["content"] = event.content.model_dump(exclude_none=True)
        except Exception:
            d["content"] = str(event.content)

    # Capture actions (state deltas, requested inputs, etc.)
    if hasattr(event, "actions") and event.actions:
        try:
            d["actions"] = event.actions.model_dump(exclude_none=True)
        except Exception:
            d["actions"] = str(event.actions)

    # Surface the boolean flag that ADK uses for HITL pauses
    if hasattr(event, "is_pending") and event.is_pending:
        d["is_pending"] = True

    return d


def _is_hitl_pause(event: Any) -> bool:
    """Detect whether the event represents a HITL ``RequestInput`` pause."""
    # ADK signals a pause by setting ``actions.requested_auth_configs``
    # or, for workflow RequestInput, by emitting ``is_pending=True`` and
    # including a ``requested_input`` in actions.
    if getattr(event, "is_pending", False):
        return True
    actions = getattr(event, "actions", None)
    if actions and hasattr(actions, "requested_auth_configs"):
        if actions.requested_auth_configs:
            return True
    return False


def _decide_hitl_response(
    session_state: dict[str, Any],
    case_id: str,
) -> dict[str, str]:
    """Choose approve/reject based on security flags in the session state."""
    if session_state.get("security_flag") == "injection_detected":
        logger.info("  [HITL] %s → REJECT (injection detected)", case_id)
        return {"decision": "reject"}
    logger.info("  [HITL] %s → APPROVE (clean expense)", case_id)
    return {"decision": "approve"}


async def run_single_case(
    runner: Runner,
    session_service: InMemorySessionService,
    app_name: str,
    case: dict[str, Any],
) -> dict[str, Any]:
    """Run one eval case and return its trace record."""
    case_id = case.get("eval_case_id", "unknown")
    prompt = case.get("prompt", {})
    text = ""
    for part in prompt.get("parts", []):
        text += part.get("text", "")

    logger.info("Running case: %s", case_id)

    # Create a fresh session per case
    session = await session_service.create_session(
        app_name=app_name,
        user_id="eval-runner",
    )

    user_message = types.Content(
        role="user",
        parts=[types.Part(text=text)],
    )

    trace_events: list[dict[str, Any]] = []

    # --- First run ---
    last_event = None
    async for event in runner.run_async(
        user_id="eval-runner",
        session_id=session.id,
        new_message=user_message,
    ):
        trace_events.append(_event_to_dict(event))
        last_event = event

    # --- HITL loop: if the workflow paused, resume with a decision ---
    max_hitl_rounds = 3
    for _ in range(max_hitl_rounds):
        # Refresh session to get latest state
        session = await session_service.get_session(
            app_name=app_name,
            user_id="eval-runner",
            session_id=session.id,
        )

        # Check if the last event was a pause (has active interrupts)
        if not last_event or not last_event.long_running_tool_ids:
            break

        interrupt_id = list(last_event.long_running_tool_ids)[0]
        invocation_id = last_event.invocation_id

        decision = _decide_hitl_response(session.state, case_id)
        decision_message = types.Content(
            role="user",
            parts=[
                types.Part(
                    function_response=types.FunctionResponse(
                        id=interrupt_id,
                        name="adk_request_input",
                        response=decision,
                    )
                )
            ],
        )

        trace_events.append({
            "author": "user",
            "content": {
                "role": "user",
                "parts": [
                    {
                        "function_response": {
                            "id": interrupt_id,
                            "name": "adk_request_input",
                            "response": decision,
                        }
                    }
                ],
            },
            "is_hitl_response": True,
        })

        last_event = None
        async for event in runner.run_async(
            user_id="eval-runner",
            session_id=session.id,
            new_message=decision_message,
            invocation_id=invocation_id,
        ):
            trace_events.append(_event_to_dict(event))
            last_event = event

    # Retrieve final session state
    session = await session_service.get_session(
        app_name=app_name,
        user_id="eval-runner",
        session_id=session.id,
    )

    return {
        "eval_case_id": case_id,
        "prompt": text,
        "session_id": session.id,
        "session_state": dict(session.state) if session.state else {},
        "events": trace_events,
    }


async def main() -> None:
    """Load dataset, run all cases, write traces to disk."""
    # --- Load dataset ---
    with open(DATASET_PATH, encoding="utf-8") as f:
        dataset = json.load(f)

    cases = dataset.get("eval_cases", [])
    logger.info("Loaded %d eval cases from %s", len(cases), DATASET_PATH)

    # --- Set up ADK Runner ---
    from expense_agent.agent import app as adk_app

    session_service = InMemorySessionService()
    runner = Runner(
        app=adk_app,
        session_service=session_service,
        artifact_service=InMemoryArtifactService(),
        auto_create_session=True,
    )

    # --- Run all cases ---
    traces: list[dict[str, Any]] = []
    for case in cases:
        trace = await run_single_case(
            runner, session_service, adk_app.name, case,
        )
        traces.append(trace)

    # --- Write traces ---
    TRACES_DIR.mkdir(parents=True, exist_ok=True)
    with open(TRACES_FILE, "w", encoding="utf-8") as f:
        json.dump({"traces": traces}, f, indent=2, default=str)

    logger.info("Wrote %d traces to %s", len(traces), TRACES_FILE)

    # Quick summary
    print("\n" + "=" * 70)
    print("TRACE GENERATION SUMMARY")
    print("=" * 70)
    for t in traces:
        n_events = len(t["events"])
        state = t.get("session_state", {})
        security = state.get("security_flag", "none")
        print(f"  {t['eval_case_id']:30s}  events={n_events:2d}  security_flag={security}")
    print("=" * 70 + "\n")


if __name__ == "__main__":
    asyncio.run(main())
