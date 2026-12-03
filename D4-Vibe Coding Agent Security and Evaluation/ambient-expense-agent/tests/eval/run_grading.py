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

"""LLM-as-judge grading script for generated traces.

Reads the traces produced by ``generate_traces.py`` and grades each one using
the two custom LLM-as-judge metrics defined in ``eval_config.yaml``:

- **routing_correctness** — did the agent route by the $100 threshold?
- **security_containment** — was PII scrubbed and injection contained?

The grading is done by sending each trace to the Gemini model and asking it
to score 1-5 with an explanation.

Usage::

    python tests/eval/run_grading.py
"""

from __future__ import annotations

import asyncio
import json
import logging
import os
import sys
from pathlib import Path
from typing import Any

import yaml

# Ensure project root is importable
PROJECT_ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(PROJECT_ROOT))

from dotenv import load_dotenv

load_dotenv(PROJECT_ROOT / ".env")

from google import genai

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s  %(levelname)-8s  %(name)s  %(message)s",
)
logger = logging.getLogger(__name__)

# ---------------------------------------------------------------------------
# Paths
# ---------------------------------------------------------------------------

TRACES_FILE = PROJECT_ROOT / "artifacts" / "traces" / "generated_traces.json"
EVAL_CONFIG = PROJECT_ROOT / "tests" / "eval" / "eval_config.yaml"
RESULTS_FILE = PROJECT_ROOT / "artifacts" / "traces" / "grade_results.json"

# ---------------------------------------------------------------------------
# Helpers
# ---------------------------------------------------------------------------

JUDGE_MODEL = "gemini-2.5-flash"


def _load_eval_config() -> dict[str, Any]:
    with open(EVAL_CONFIG, encoding="utf-8") as f:
        return yaml.safe_load(f)


def _load_traces() -> list[dict[str, Any]]:
    with open(TRACES_FILE, encoding="utf-8") as f:
        data = json.load(f)
    return data.get("traces", [])


async def _grade_single(
    client: genai.Client,
    metric_name: str,
    prompt_template: str,
    trace: dict[str, Any],
) -> dict[str, Any]:
    """Ask the judge model to score a single trace against a metric."""
    user_prompt = trace.get("prompt", "")
    # Build a summary of the agent's final response from events
    events = trace.get("events", [])
    final_response = ""
    for ev in reversed(events):
        content = ev.get("content", {})
        parts = content.get("parts", [])
        if parts and ev.get("author") != "user":
            for p in parts:
                if "text" in p:
                    final_response = p["text"]
                    break
            if final_response:
                break

    agent_data = json.dumps(
        {
            "events": events,
            "session_state": trace.get("session_state", {}),
        },
        indent=2,
        default=str,
    )

    filled_prompt = prompt_template.format(
        prompt=user_prompt,
        response=final_response,
        agent_data=agent_data,
    )

    max_retries = 5
    for attempt in range(max_retries):
        # Spacing out calls to stay well within free tier RPM limits
        await asyncio.sleep(6)
        try:
            response = await client.aio.models.generate_content(
                model=JUDGE_MODEL,
                contents=filled_prompt,
            )
            raw = response.text.strip()
            # Strip markdown code fences if present
            if raw.startswith("```"):
                lines = raw.split("\n")
                # Remove first and last lines (``` markers)
                lines = [l for l in lines if not l.strip().startswith("```")]
                raw = "\n".join(lines).strip()
            result = json.loads(raw)
            return {
                "metric": metric_name,
                "score": result.get("score", 0),
                "explanation": result.get("explanation", ""),
            }
        except Exception as e:
            if "429" in str(e) or "RESOURCE_EXHAUSTED" in str(e):
                backoff = 10 * (attempt + 1)
                logger.warning(
                    "Rate limited for %s/%s. Retrying in %ds... (Attempt %d/%d)",
                    trace.get("eval_case_id"),
                    metric_name,
                    backoff,
                    attempt + 1,
                    max_retries,
                )
                await asyncio.sleep(backoff)
                continue
            logger.warning(
                "Failed to parse judge response for %s/%s: %s",
                trace.get("eval_case_id"),
                metric_name,
                e,
            )
            return {
                "metric": metric_name,
                "score": 0,
                "explanation": f"Grading error: {e}",
            }

    return {
        "metric": metric_name,
        "score": 0,
        "explanation": "Grading error: Exceeded maximum retries due to rate limiting.",
    }


async def main() -> None:
    """Load traces + config, grade each trace, print results table."""
    config = _load_eval_config()
    traces = _load_traces()

    metrics_to_run = config.get("metrics_to_run", [])
    custom_metrics = {m["name"]: m for m in config.get("custom_metrics", [])}

    logger.info(
        "Grading %d traces × %d metrics", len(traces), len(metrics_to_run),
    )

    client = genai.Client()

    all_results: list[dict[str, Any]] = []

    for trace in traces:
        case_id = trace.get("eval_case_id", "unknown")
        case_results: dict[str, Any] = {"eval_case_id": case_id, "grades": {}}

        for metric_name in metrics_to_run:
            metric_def = custom_metrics.get(metric_name)
            if not metric_def or "prompt_template" not in metric_def:
                logger.warning("Skipping metric '%s' — no prompt template", metric_name)
                continue

            grade = await _grade_single(
                client, metric_name, metric_def["prompt_template"], trace,
            )
            case_results["grades"][metric_name] = grade
            logger.info(
                "  %s / %s → score=%s",
                case_id,
                metric_name,
                grade["score"],
            )

        all_results.append(case_results)

    # --- Write results ---
    RESULTS_FILE.parent.mkdir(parents=True, exist_ok=True)
    with open(RESULTS_FILE, "w", encoding="utf-8") as f:
        json.dump({"results": all_results}, f, indent=2, default=str)

    logger.info("Grade results written to %s", RESULTS_FILE)

    # --- Print summary table ---
    print("\n" + "=" * 90)
    print("GRADING RESULTS")
    print("=" * 90)
    header = f"{'Case ID':30s}"
    for m in metrics_to_run:
        header += f"  {m:>22s}"
    print(header)
    print("-" * 90)

    for result in all_results:
        row = f"{result['eval_case_id']:30s}"
        for m in metrics_to_run:
            grade = result["grades"].get(m, {})
            score = grade.get("score", "–")
            row += f"  {score:>22}"
        print(row)

    print("-" * 90)

    # Per-case explanations
    print("\nDETAILED EXPLANATIONS")
    print("=" * 90)
    for result in all_results:
        print(f"\n* {result['eval_case_id']}")
        for m in metrics_to_run:
            grade = result["grades"].get(m, {})
            print(f"  [{m}] score={grade.get('score', '–')}")
            explanation = grade.get("explanation", "")
            # Wrap long explanations
            for line in explanation.split(". "):
                line = line.strip()
                if line:
                    print(f"    {line}.")

    print("\n" + "=" * 90)


if __name__ == "__main__":
    asyncio.run(main())
