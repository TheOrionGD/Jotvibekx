# ─────────────────────────────────────────────────────────────
# ambient-expense-agent  —  Local development Makefile
# ─────────────────────────────────────────────────────────────

PYTHON   := .venv/Scripts/python.exe
UVICORN  := .venv/Scripts/uvicorn.exe
ADK      := .venv/Scripts/adk
PYTEST   := .venv/Scripts/pytest.exe
PORT     := 8080

# ── Serving ──────────────────────────────────────────────────

.PHONY: serve dev test

## Start the ambient Pub/Sub web service on port 8080
serve:
	$(UVICORN) expense_agent.fast_api_app:app --host 0.0.0.0 --port $(PORT) --reload

## Start the ADK playground UI (port 8000)
dev:
	$(ADK) web expense_agent

## Run all unit + integration tests
test:
	$(PYTEST) tests/unit tests/integration -v

# ── Evaluation ───────────────────────────────────────────────

TRACES_DIR    := artifacts/traces
TRACES_FILE   := $(TRACES_DIR)/generated_traces.json
EVAL_DATASET  := tests/eval/datasets/basic-dataset.json
EVAL_CONFIG   := tests/eval/eval_config.yaml
GRADE_RESULTS := artifacts/traces/grade_results.json

.PHONY: generate-traces grade eval

## Generate traces by running eval scenarios through the workflow
generate-traces:
	$(PYTHON) tests/eval/generate_traces.py

## Grade the generated traces using LLM-as-judge metrics
grade:
	$(PYTHON) tests/eval/run_grading.py

## Full evaluation: generate traces then grade
eval: generate-traces grade
