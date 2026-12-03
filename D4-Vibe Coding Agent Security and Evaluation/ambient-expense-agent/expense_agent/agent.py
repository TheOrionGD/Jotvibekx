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

"""Ambient agent that processes expense report emails.

This agent receives expense events via ADK trigger endpoints (Pub/Sub)
and routes them through a graph-based workflow:

- Expenses under $100 are auto-approved immediately.
- Expenses of $100 or more are flagged by an LLM review agent, then
  paused for human approval via ADK 2.0's RequestInput (HITL).
"""

import base64
import json

from google.adk import Agent, Context, Event, Workflow
from google.adk.apps import App
from google.adk.events import RequestInput
from pydantic import BaseModel, Field

from .config import config
from .security import detect_injection, scrub_pii


# ---------------------------------------------------------------------------
# Pydantic schemas for structured data flow between nodes
# ---------------------------------------------------------------------------


class ExpenseData(BaseModel):
    """Expense report data extracted from the incoming email event."""

    amount: float = Field(description="Expense amount in USD")
    submitter: str = Field(description="Email of the person who submitted")
    category: str = Field(description="Expense category, e.g. travel, meals")
    description: str = Field(description="What the expense is for")
    date: str = Field(description="Date of the expense (YYYY-MM-DD)")
    redacted_categories: list[str] = Field(
        default_factory=list,
        description="PII categories scrubbed from the description before any LLM processing",
    )


# ---------------------------------------------------------------------------
# Function nodes
# ---------------------------------------------------------------------------


def parse_expense_email(node_input: str) -> Event:
    """Parse a Pub/Sub trigger event and extract expense data.

    The trigger endpoint delivers the raw Pub/Sub message JSON. The
    expense payload lives in the ``data`` field, which may be
    base64-encoded (real Pub/Sub) or plain JSON (local testing).

    Also supports direct JSON expense payloads (without the Pub/Sub
    wrapper) for convenience when testing via the ADK web UI, e.g.:

        {"amount": 150, "submitter": "alice@co.com", "category": "travel",
         "description": "Flight to NYC", "date": "2026-06-28"}

    Routes:
        ``PARSED`` → normal processing path.
        ``ERROR``  → friendly error handler.
    """
    try:
        event = json.loads(node_input)
    except json.JSONDecodeError:
        return Event(
            route="ERROR",
            output={
                "error": (
                    "I couldn't parse that as an expense event. "
                    "Please send a JSON object, for example:\n\n"
                    '{"amount": 150, "submitter": "alice@co.com", '
                    '"category": "travel", "description": "Flight to NYC", '
                    '"date": "2026-06-28"}'
                )
            },
        )

    # Support Pub/Sub wrapper ({"data": ...}) or direct expense JSON.
    data = event.get("data", event)

    if isinstance(data, str):
        try:
            data = json.loads(base64.b64decode(data))
        except Exception:
            return Event(
                route="ERROR",
                output={"error": f"Failed to decode base64 data field: {data[:200]}"},
            )

    # Validate that we have the minimum required field.
    if "amount" not in data:
        return Event(
            route="ERROR",
            output={
                "error": (
                    "Missing required field 'amount' in the expense data. "
                    "Please include at least an amount, e.g.:\n\n"
                    '{"amount": 75, "submitter": "you@co.com", '
                    '"category": "meals", "description": "Team lunch", '
                    '"date": "2026-06-28"}'
                )
            },
        )

    return Event(
        route="PARSED",
        output={
            "amount": float(data.get("amount", 0)),
            "submitter": data.get("submitter", "unknown"),
            "category": data.get("category", "other"),
            "description": data.get("description", ""),
            "date": data.get("date", ""),
        },
    )


def handle_parse_error(node_input: dict) -> Event:
    """Return a friendly error message when expense parsing fails."""
    return Event(output={"status": "error", "message": node_input.get("error", "Unknown parsing error")})


# ---------------------------------------------------------------------------
# Security checkpoint — runs before every LLM call
# ---------------------------------------------------------------------------


def _log_security_event(
    event_type: str,
    expense: dict,
    extra: dict | None = None,
) -> None:
    """Emit a structured security log entry to stdout (Cloud Logging picks it up)."""
    entry = {
        "severity": "WARNING",
        "message": f"Security event [{event_type}] for expense from {expense.get('submitter', 'unknown')}",
        "security_event": event_type,
        "submitter": expense.get("submitter"),
        "amount": expense.get("amount"),
        "category": expense.get("category"),
    }
    if extra:
        entry.update(extra)
    print(json.dumps(entry), flush=True)


def security_checkpoint(node_input: dict, ctx: Context) -> Event:
    """Scrub PII and detect prompt injection before any LLM sees the expense.

    This node always runs between ``parse_expense_email`` and the rest of the
    graph.  It performs two sequential checks:

    1. **PII scrubbing** — SSNs and credit-card numbers are replaced with
       ``[SSN]`` / ``[CREDIT_CARD]`` placeholders.  The scrubbed description
       replaces the original in both *node_input* and ``ctx.state`` so that
       every downstream node (LLM reviewer, human-approval payload, logs)
       only ever sees the redacted version.

    2. **Prompt-injection guard** — if the (already-scrubbed) description
       contains instructions attempting to force auto-approval or bypass the
       review workflow, the expense is routed directly to human review via
       ``INJECTION_DETECTED`` and the LLM is never invoked.  A security event
       is logged and ``ctx.state["security_flag"]`` is set so downstream
       nodes can surface the flag in the approval UI payload.

    Routes:
        ``CLEAN``              → ``route_by_amount`` (normal path).
        ``INJECTION_DETECTED`` → ``request_approval`` (human-only path).
    """
    desc = node_input.get("description", "")

    # --- Step 1: PII scrubbing (unconditional) ---
    clean_desc, categories = scrub_pii(desc)
    node_input = {
        **node_input,
        "description": clean_desc,
        "redacted_categories": categories,
    }
    # Keep ctx.state in sync so request_approval uses the clean payload.
    ctx.state["expense_data"] = node_input

    if categories:
        _log_security_event(
            "pii_scrubbed",
            node_input,
            {"redacted_categories": categories},
        )

    # --- Step 2: Prompt-injection guard ---
    if detect_injection(clean_desc):
        _log_security_event("injection_detected", node_input)
        ctx.state["security_flag"] = "injection_detected"
        return Event(route="INJECTION_DETECTED", output=node_input)

    return Event(route="CLEAN", output=node_input)


def route_by_amount(node_input: dict, ctx: Context) -> Event:
    """Route expenses based on the $100 threshold.

    Returns a routing event that the workflow uses to pick the next
    node: ``AUTO_APPROVE`` for amounts under $100, ``NEEDS_REVIEW``
    for $100 and above.

    Also stores the expense data in workflow state so the HITL
    approval node can include it in the RequestInput payload.
    """
    ctx.state["expense_data"] = node_input
    amount = node_input.get("amount", 0)
    if amount >= config.review_threshold:
        return Event(route="NEEDS_REVIEW", output=node_input)
    return Event(route="AUTO_APPROVE", output=node_input)


def auto_approve(node_input: dict) -> Event:
    """Auto-approve a low-value expense and log the decision."""
    log_entry = {
        "severity": "INFO",
        "message": (
            f"Expense auto-approved: ${node_input['amount']:.2f}"
            f" from {node_input['submitter']}"
        ),
        "decision": "approved",
        "amount": node_input["amount"],
        "submitter": node_input["submitter"],
        "category": node_input["category"],
    }
    print(json.dumps(log_entry), flush=True)
    return Event(output={"status": "approved", **node_input})


# ---------------------------------------------------------------------------
# LLM review agent (invoked only for expenses >= $100)
# ---------------------------------------------------------------------------


def emit_expense_alert(
    submitter: str,
    amount: float,
    category: str,
    risk_summary: str,
) -> dict:
    """Emit a structured log alerting finance to review a high-value expense.

    Cloud Run captures JSON stdout as structured logs in Cloud Logging.
    A log-based metric and alert policy trigger email notifications
    when these logs appear.

    Args:
        submitter: Who submitted the expense.
        amount: The expense amount in USD.
        category: The expense category.
        risk_summary: Why this expense needs review.

    Returns:
        Confirmation that the alert was emitted.
    """
    log_entry = {
        "severity": "WARNING",
        "message": (
            f"Expense review alert: ${amount:.2f} from {submitter} — {risk_summary}"
        ),
        "alert_type": "expense_review",
        "submitter": submitter,
        "amount": amount,
        "category": category,
        "risk_summary": risk_summary,
    }
    print(json.dumps(log_entry), flush=True)
    return {"status": "alert_emitted", "submitter": submitter, "amount": amount}


review_agent = Agent(
    name="review_agent",
    model=config.model,
    mode="single_turn",
    instruction="""You are an expense review agent. You receive expense reports
of $100 or more that need review before approval.

Analyze the expense and:
1. Check for risk factors: unusual category for the amount, vague description,
   suspiciously round numbers, very high value (>$1000), or potential policy
   violations.
2. Call the `emit_expense_alert` tool with the submitter, amount, category,
   and a brief risk summary explaining why this expense needs human review.
3. Return a structured review.

Your review MUST include:
- **Amount**: The expense amount
- **Submitter**: Who submitted it
- **Category**: The expense category
- **Risk level**: low, medium, or high
- **Risk factors**: What flags you found (if any)
- **Recommendation**: approve, request-more-info, or escalate""",
    input_schema=ExpenseData,
    tools=[emit_expense_alert],
)


# ---------------------------------------------------------------------------
# HITL: pause the workflow for human approval
# ---------------------------------------------------------------------------


def request_approval(node_input, ctx: Context):  # type: ignore[no-untyped-def]
    """Pause the workflow and wait for a human to approve or reject.

    Yields a ``RequestInput`` that the ADK runtime surfaces to the UI.
    The workflow stays paused until someone resumes the session (via the
    approval UI or ``POST /run``). The human's response becomes the
    output of this node and flows into ``process_decision``.
    """
    expense = ctx.state.get("expense_data", {})
    yield RequestInput(
        message="Expense requires manager approval. Approve or reject.",
        payload=expense,
    )


def process_decision(node_input, ctx: Context) -> Event:  # type: ignore[no-untyped-def]
    """Process the human's approval decision and log the outcome."""
    # node_input is the response from RequestInput — the approval UI
    # sends {"decision": "approve"} or {"decision": "reject"}.
    decision = "unknown"
    if isinstance(node_input, dict):
        decision = node_input.get("decision", "unknown")
    elif isinstance(node_input, str):
        decision = "approve" if "approve" in node_input.lower() else "reject"

    approved = decision == "approve"
    expense = ctx.state.get("expense_data", {})
    status = "approved" if approved else "rejected"

    log_entry = {
        "severity": "INFO" if approved else "WARNING",
        "message": f"Expense {status} by manager",
        "decision": status,
    }
    print(json.dumps(log_entry), flush=True)

    submitter = expense.get("submitter", "unknown")
    amount = expense.get("amount", 0)
    category = expense.get("category", "")
    description = expense.get("description", "")
    date = expense.get("date", "")

    parts = [f"${amount:.2f} expense from {submitter} has been {status}."]
    if description:
        parts.append(f'"{description}" ({category}) on {date}.')
    if approved:
        parts.append(
            "The expense has been logged and will be processed for reimbursement."
        )
    else:
        parts.append(
            "The submitter will be notified and may resubmit with additional documentation."
        )

    return Event(output={"status": status, "message": " ".join(parts)})


# ---------------------------------------------------------------------------
# Graph-based workflow — the root agent
# ---------------------------------------------------------------------------

root_agent = Workflow(
    name="expense_processor",
    edges=[
        # Parse the raw Pub/Sub event into structured expense data.
        (
            "START",
            parse_expense_email,
            {
                # Successful parse → continue to security checkpoint.
                "PARSED": security_checkpoint,
                # Parse error → return a friendly message and stop.
                "ERROR": handle_parse_error,
            },
        ),
        # Security checkpoint: scrub PII, detect injection.
        (
            security_checkpoint,
            {
                # Injection detected — skip the LLM; go straight to a human.
                "INJECTION_DETECTED": request_approval,
                # Clean — continue to the normal amount-based routing.
                "CLEAN": route_by_amount,
            },
        ),
        # Normal routing based on the $100 threshold.
        (
            route_by_amount,
            {
                "AUTO_APPROVE": auto_approve,
                "NEEDS_REVIEW": review_agent,
            },
        ),
        # LLM review path: reviewer → human approval → decision.
        (review_agent, request_approval, process_decision),
        # Injection path also ends at process_decision via request_approval.
        # (request_approval is a shared node; both paths converge here.)
    ],
)

app = App(
    root_agent=root_agent,
    name="expense_agent",
)
