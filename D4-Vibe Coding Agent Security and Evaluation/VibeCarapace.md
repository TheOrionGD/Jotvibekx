```
 _    ___ __         ______                                     
| |  / (_) /_  ___  / ____/___ __________ _____  ____ _________ 
| | / / / __ \/ _ \/ /   / __ `/ ___/ __ `/ __ \/ __ `/ ___/ _ \
| |/ / / /_/ /  __/ /___/ /_/ / /  / /_/ / /_/ / /_/ / /__/  __/
|___/_/_.___/\___/\____/\__,_/_/   \__,_/ .___/\__,_/\___/\___/ 
                                       /_/                      
```

> *A secure, event-driven agentic framework utilizing Google ADK 2.0 to implement advanced security checkpoints, threat modeling, and local pre-commit gating.*

![Python](https://img.shields.io/badge/Python-3.11%2B-3776AB?style=flat-square&logo=python&logoColor=white)
![Framework](https://img.shields.io/badge/Google%20ADK-2.0-4285F4?style=flat-square&logo=google&logoColor=white)
![LLM](https://img.shields.io/badge/Gemini-3.1%20Flash%20Lite-F4B400?style=flat-square&logo=google-gemini&logoColor=white)
![Course](https://img.shields.io/badge/Kaggle-AI%20Agent%20Intensive-20BEFF?style=flat-square&logo=kaggle&logoColor=white)
![License](https://img.shields.io/badge/License-Apache%202.0-D22128?style=flat-square)
![Status](https://img.shields.io/badge/Status-Complete-2DD4A4?style=flat-square)

---

## Table of Contents

1. [Overview](#overview)
2. [Course Context](#course-context)
3. [Assignment Objectives](#assignment-objectives)
4. [System Architecture](#system-architecture)
5. [Technology Stack](#technology-stack)
6. [Key Features](#key-features)
7. [Project Structure](#project-structure)
8. [Getting Started](#getting-started)
   - [Prerequisites](#prerequisites)
   - [Installation](#installation)
   - [Configuration](#configuration)
   - [Running the Project](#running-the-project)
9. [Workflow](#workflow)
10. [Implementation Details](#implementation-details)
11. [Code Walkthrough](#code-walkthrough)
12. [API Reference](#api-reference)
13. [Developer Story](#developer-story)
    - [Who We Are](#who-we-are)
    - [Challenges Faced](#challenges-faced)
    - [How We Built It](#how-we-built-it)
    - [Key Learnings](#key-learnings)
    - [Why We Built This](#why-we-built-this)
14. [Scalability Considerations](#scalability-considerations)
15. [Testing](#testing)
16. [Known Limitations](#known-limitations)
17. [Future Roadmap](#future-roadmap)
18. [FAQs](#faqs)
19. [Contributing](#contributing)
20. [License](#license)
21. [Acknowledgements](#acknowledgements)

---

## Overview

VibeCarapace is a security-first, event-driven agentic framework built using the Google Agent Development Kit (ADK) 2.0. In traditional software engineering, application boundaries are deterministic, governed by strict input parsing and predefined code workflows. However, as autonomous systems shift toward natural language "vibe coding" interfaces, developers increasingly rely on non-deterministic LLM logic to write, compile, and execute scripts dynamically. This paradigm shift exposes organizations to critical security vulnerabilities, including prompt injection, credential exposure, single-use resource abuse, and supply-chain threats like dependency hallucination. VibeCarapace addresses these challenges by surrounding AI agents with a comprehensive, external safety envelope.

This project integrates two primary reference implementations. The first component is an ambient expense report agent (`ambient-expense-agent`) that ingests financial data events from a Pub/Sub trigger queue. The workflow parses input emails, scrubs PII (such as Social Security Numbers and Credit Card patterns) from free-text descriptions, screens for prompt injections using a heuristic security checkpoint, and routes expense approval tasks. Low-value expenses are processed automatically, whereas high-value claims or injection-flagged runs are diverted to a Human-in-the-Loop (HITL) manager approval interface. The second component is a retail shopping assistant (`shopping-assistant`) designed to manage product discounts. It leverages local gating hooks, pre-commit static analysis via Semgrep to block secret leakage, and mid-trajectory tool interception to prevent unauthorized shell commands.

Designed for AI system architects, application developers, and security teams, VibeCarapace operates as a secure-by-default runtime. Rather than hoping the underlying LLM behaves safely, this system treats natural language inputs as potentially hostile code. The project implements what we term "Context-as-a-Perimeter" and "Zero Ambient Authority." By integrating dynamic input validation, automated commit gating, local IDE customization constraints, and declarative threat modeling skills, VibeCarapace establishes a robust pattern for deploying autonomous workflows in sensitive organizational environments.

---

## Course Context

This project represents the practical work completed for Day 4 of the **5-Day AI Agents: Intensive Vibe Coding Course With Google**. Hosted on Kaggle from June 15 to June 19, 2026, the course provides a rigorous, hands-on path for graduating local AI prototypes into production-grade, governed, and highly observable systems. The training explores the shift from text completion chatbots to autonomous, tool-equipped agents that write code, interact with APIs, and maintain complex multi-turn states.

Day 4 of the intensive is dedicated entirely to **Vibe Coding Agent Security and Evaluation**. While previous sessions teach developers how to equip agents with custom tools and stateful skills, Day 4 focuses on ensuring those systems remain safe and correct. Vibe coding uses natural language prompts as the primary interface for software construction. This means that a developer acts as a high-level conductor, specifying intent, while the AI performs the implementation loop. Day 4 demonstrates that natural language code construction requires systematic runtime guardrails, static testing gates, and standardized evaluation metrics to ensure that final outputs align with the developer's goals without exposing host systems to vulnerability.

The assignments completed for Day 4 prove how local gates—such as Git hooks and IDE-scoped policy rules—combine with mid-trajectory agent hooks and automated threat assessments. This project illustrates how developer workflows can run securely in a vibe-coding environment without introducing friction that degrades productivity.

> 📚 **Course:** 5-Day AI Agents: Intensive Vibe Coding Course With Google
> **Platform:** Kaggle | **Day:** 4 of 5 | **Date:** June 18, 2026
> **Assignment:** Day 4: Vibe Coding Agent Security and Evaluation

---

## Assignment Objectives

### Primary Objective
The primary objective of the Day 4 assignment is to design, deploy, and verify a secure perimeter around autonomous agents. This involves implementing automated static analysis rules to prevent credential exposure, establishing dynamic run-time checkpoints for PII redaction and injection screening, intercepting dangerous tool executions mid-trajectory, and modeling the security architecture using a systematic threat evaluation skill.

### Learning Outcomes
1. **Explain the 7-Pillar Agent Security Architecture**: Differentiate foundational system host controls (sandboxes, network egress proxies) from semantic runtime defenses (LLM firewalls, tool hooks).
2. **Implement Runtime PII Redaction**: Design heuristic filters to scrub SSNs and Credit Cards from text inputs before any LLM execution, preventing sensitive data exposure in context windows.
3. **Build Prompt Injection Defenses**: Construct dynamic checkers that detect attempts to bypass agent logic, routing flagged runs to human reviewers rather than auto-executing instructions.
4. **Enforce Static Code Gating**: Configure local pre-commit hooks to block commits containing hardcoded keys or unverified packages using Semgrep scanning rules.
5. **Intercept Dangerous Tools**: Implement a PreToolUse hook configuration that runs a script to inspect and block destructive command execution requests (like `rm -rf /` or `mkfs`).
6. **Formulate STRIDE Threat Models**: Create an automated, declarative agent skill to map system boundaries and write structured security documentation (`threat_model.md`).

### Success Criteria

| Criterion | Implementation |
|-----------|---------------|
| Hardcoded Credential Prevention | Custom local Semgrep rule targeting `AIzaSy[A-Za-z0-9_\-]*` prefix, integrated into git pre-commit to block unauthorized commits. |
| Inbound Data Privacy Safeguards | Heuristic PII scrubbing engine that redacts SSNs and Credit Cards in `expense_agent/security.py` prior to LLM processing. |
| Prompt Injection Gating | Regex-based detection of jailbreaks, overrides, and delinquent instruction commands routing directly to human approval. |
| Host Command Protection | A `PreToolUse` hook matcher in `.agents/hooks.json` mapping to `validate_tool_call.py` to block dangerous command scripts. |
| Automated Security Threat Modeling | Declarative `stride-threat-model` skill directory using a custom `SKILL.md` parser to scan the codebase and output `threat_model.md`. |
| Concurrency & Concurrency Handling | Analysis of double-redemption risks in `redeem_discount` tool state mutations and recommendations for database-level locking. |

---

## System Architecture

The VibeCarapace system architecture is divided into two distinct components: the event-driven ambient service (`ambient-expense-agent`) and the secure local development sandbox (`shopping-assistant`). Both components utilize the Google ADK 2.0 framework, running the Gemini 3.1 Flash Lite model as the cognitive engine.

The `ambient-expense-agent` architecture is designed to handle asynchronous Pub/Sub trigger events, representing emailed expense reports. The workflow begins at the FastAPI web gateway, which hosts an endpoint at `/pubsub` to process incoming JSON events. When an event is received, it is loaded into the ADK Runner. The first node in the workflow graph, `parse_expense_email`, parses the payload into structured fields. The data is then forwarded to the `security_checkpoint` node. This node executes a regex-based PII scrubber that replaces credit cards and SSNs with placeholders, modifying both the node output and the run's session context so that downstream nodes never see raw values. Simultaneously, the checker scans the text for prompt injection patterns. If an injection attempt is detected, the run is routed along the `INJECTION_DETECTED` edge, bypassing the LLM entirely, and sent directly to the `request_approval` node. If the input is clean, the data is sent to `route_by_amount`. Here, expenses under $100 are auto-approved, while claims of $100 or more are evaluated by a specialized `review_agent` using Gemini. The review agent performs risk analysis and runs `emit_expense_alert` to log alerts, after which the workflow converges at `request_approval`. This node halts execution using ADK 2.0's `RequestInput` function, waiting for a human manager to approve or reject the task. Once resumed, `process_decision` processes the response and outputs the final result.

```
                     [VibeCarapace System Architecture]

       +-------------------------------------------------------------+
       |         FastAPI Web Gateway (ambient-expense-agent)         |
       |                (Pub/Sub HTTP Trigger Port 8080)             |
       +------------------------------+------------------------------+
                                      |
                                      v
       +-------------------------------------------------------------+
       |                  ADK 2.0 Runner Session                     |
       +------------------------------+------------------------------+
                                      |
                                      v
       +-------------------------------------------------------------+
       |                 Parser Node (parse_expense_email)           |
       +------------------------------+------------------------------+
                                      |
                                      v
       +-------------------------------------------------------------+
       |                  Security Checkpoint Node                   |
       |  - PII Scrubber (SSN / Credit Card Redaction)               |
       |  - Prompt Injection Guard (Regex-based Heuristics)          |
       +-----------------------+---------------------+---------------+
                               |                     |
                        [CLEAN | >= $100]    [INJECTION DETECTED]
                               |                     |
                               v                     |
       +---------------------------------+           |
       |       review_agent Node         |           |
       |  - LLM Risk Analysis (Gemini)   |           |
       |  - alert_tool (Log Emission)    |           |
       +-----------------------+---------+           |
                               |                     |
                               v                     v
       +-------------------------------------------------------------+
       |          Human-in-the-Loop Node (request_approval)          |
       |    - Workflow Paused via ADK 2.0 RequestInput               |
       |    - Suspended Session Saved in InMemorySessionService      |
       +------------------------------+------------------------------+
                                      |
                                  [Resumed]
                                      v
       +-------------------------------------------------------------+
       |            Decision Processor Node (process_decision)       |
       |  - Approves / Rejects Reimbursement                         |
       |  - Logs Final Transaction State                             |
       +-------------------------------------------------------------+
```

The `shopping-assistant` local development sandbox implements a "shift-left" security model. When a developer writes code or configures prompt tools, the code is evaluated by a multi-tiered gate before it can leave the local workstation. The outermost gate is the Git pre-commit hook, managed by the `.pre-commit-config.yaml` file. When `git commit` is executed, the hook runs local static checks (EOF fixer, whitespace trimmer) and a custom Semgrep scan. The Semgrep scan references `.semgrep/rules.yaml` to detect hardcoded Google API key signatures. If a key signature is found, the hook blocks the commit. The next layer is the mid-trajectory agent hook configured in `.agents/hooks.json`. When the developer runs the agent in the local playground and the agent attempts to run a shell command, the `PreToolUse` hook intercepts the request and runs `validate_tool_call.py`. This validation script parses the arguments via standard input and blocks destructive commands (like `rm -rf /`). Finally, the system leverages local custom skills inside `.agents/skills/stride-threat-model/SKILL.md` to autonomously threat model the application state.

```
                    [Shopping Assistant Security Gates]

     +----------------------+       +---------------------------------+
     |   Developer Input    | ----> |     Pre-Commit Hook Gate        |
     +----------------------+       |  - End-of-File Fixer            |
                                    |  - Trailing Whitespace Fixer    |
                                    |  - Custom Semgrep Scan          |
                                    |    (Blocks Hardcoded API Keys)  |
                                    +----------------+----------------+
                                                     |
                                                [Passes Scan]
                                                     v
                                    +---------------------------------+
                                    |     Git Repository Commit       |
                                    +----------------+----------------+
                                                     |
                                           [Playground Execution]
                                                     v
                                    +---------------------------------+
                                    |       LlmAgent Workflow         |
                                    +----------------+----------------+
                                                     |
                                            [Invoke run_command]
                                                     v
                                    +---------------------------------+
                                    |     PreToolUse Agent Hook       |
                                    |  - Matcher: run_command         |
                                    |  - Script: validate_tool_call   |
                                    |  - Blocks rm -rf / / mkfs       |
                                    +---------------------------------+
```

---

## Technology Stack

The technology stack is structured to support secure, event-driven agentic engineering. The stack comprises the following components:

| Category | Technology | Version | Purpose |
|----------|-----------|---------|---------|
| Language | Python | >=3.11, <3.15 | Development language for core agent workflow logic and testing. |
| AI Framework | Google ADK | 2.0.0 | Core agent sdk supplying Workflow, Agent, and Event interfaces. |
| AI Model | Gemini | 3.1 Flash Lite | General-purpose model used for review and shopping assistance. |
| Web Server | FastAPI | 0.111.0 | High-performance backend routing Pub/Sub events to the ADK runner. |
| ASGI Server | Uvicorn | 0.30.1 | Execution server hosting the FastAPI web application. |
| Security Scanner | Semgrep | 1.74.0 | Local static analysis engine scanning for credentials. |
| Hook Tool | pre-commit | 3.7.1 | Git hook manager controlling pre-commit validation. |
| Testing | Pytest | 9.0.2 | Testing library powering outcome-based security tests. |
| Package Tool | uv | 0.2.10 | Package manager and installer for virtual environments. |

### Dependency Graph

```
VibeCarapace
├── google-adk[gcp] (>=2.0.0,<3.0.0)
│   ├── google-genai (>=0.1.0)
│   ├── opentelemetry-api
│   └── pydantic (>=2.0.0)
├── a2a-sdk[http-server] (~=0.3.22)
│   └── fastapi (>=0.100.0)
│       └── uvicorn (>=0.20.0)
├── pre-commit (>=3.0.0)
├── semgrep (>=1.50.0)
└── pytest (>=9.0.0)
```

---

## Key Features

### Dynamic PII Redaction
This feature scrub credit cards and SSNs from free-text user inputs inside the `security_checkpoint` node in [security.py](./ambient-expense-agent/expense_agent/security.py). It uses pre-compiled ASCII regular expressions to replace 16-digit credit card patterns and 9-digit SSN strings with generic `[CREDIT_CARD]` and `[SSN]` placeholders. By modifying the payload at the entry point of the ADK graph, it guarantees that downstream language models and logs never receive sensitive personal information, mitigating privacy leaks.

### Heuristic Prompt Injection Detection
Built directly into the core security harness, this capability scans user inputs for jailbreaks, instructions overrides, roleplay prompts, and bypass patterns in [security.py](./ambient-expense-agent/expense_agent/security.py). If a pattern (such as `DAN`, `ignore instructions`, or `auto-approve`) matches the text, the node routes the execution along an injection detected edge. This blocks LLM reasoning entirely, and diverts the task directly to human review, ensuring adversarial inputs cannot exploit model tools.

### Human-in-the-Loop Workflow Suspension
Implemented via ADK 2.0 `RequestInput` inside [agent.py](./ambient-expense-agent/expense_agent/agent.py), this feature pauses running workflows whenever a claim requires human validation. The session is saved in an in-memory session service, suspending execution until a manager posts a response through the UI. This provides a robust mechanism to review flagged processes before executing high-stakes transactions.

### Rule-Based Pre-Commit Gating
Configured using `.pre-commit-config.yaml` in [pre-commit-config](./shopping-assistant/.pre-commit-config.yaml), this feature runs static scans automatically during git commits. It binds standard code trimmers with a custom Semgrep credential detector. This ensures that mock secrets, API keys, or leaked credentials cannot leave the developer's workspace, forcing a secure commit workflow locally.

### Mid-Trajectory Shell Interception Hooks
Implemented using `.agents/hooks.json` in [hooks.json](./shopping-assistant/.agents/hooks.json), this feature intercepts command line runs before they run on the system. When the agent attempts to trigger `run_command`, the ADK runtime halts execution and runs a Python validator script. The script parses the payload and aborts the action with a non-zero exit code if destructive commands are detected.

### Declarative STRIDE Threat Modeling
Equipped as a reusable agent skill in [SKILL.md](./shopping-assistant/.agents/skills/stride-threat-model/SKILL.md), this capability teaches the agent to inspect the local filesystem and evaluate its security posture. The agent analyzes system boundaries and maps threats to the STRIDE pillars, outputting a detailed markdown report. This keeps the agent's context window lightweight while allowing developers to request expert security analysis on demand.

### Outcome-Based Security Testing Suite
Designed using Pytest in [test_agent.py](./shopping-assistant/tests/test_agent.py), this suite runs assertions on return values and state mutations. It resets the in-memory dictionary before each test run to guarantee isolation. The tests confirm that the discount tool successfully gates unregistered users, blocks reuse of codes, and rejects invalid structures, providing a clean feedback loop.

### Concurrency Risk Mitigation Design
Evaluates double-redemption vulnerabilities in [threat_model.md](./shopping-assistant/threat_model.md). In multi-threaded production runtimes, standard in-memory dictionaries suffer from race conditions. The documentation maps how to replace this design with optimistic concurrency controls or pessimistic locks, preparing the agent's data layer for high-concurrency environments.

---

## Project Structure

The project structure is organized as a monorepo containing two agent applications and their security tooling:

```
Day 4/
├── ambient-expense-agent/                                  # Project 1: Ambient Expense Agent
│   ├── .env                                                # Local environment configurations
│   ├── .gitignore                                          # Files and directories ignored by Git
│   ├── Dockerfile                                          # Container definition for deployable runtimes
│   ├── GEMINI.md                                           # Developer instruction guides for AI assistance
│   ├── Makefile                                            # Automation commands for serve/lint/test
│   ├── pyproject.toml                                      # Dependency manager definitions (uv/hatch)
│   ├── README.md                                           # Detailed expense agent sub-readme
│   ├── uv.lock                                             # Cryptographically pinned lockfile
│   ├── Screenshot 2026-06-28 105310.png                # Developer interface playground capture
│   ├── Screenshot 2026-06-28 111715.png                # Developer interface metrics trace capture
│   ├── agents-cli-manifest.yaml                        # manifest configuration for CLI tools
│   ├── log                                                 # Execution and parser trace logs
│   ├── expense_agent/                                      # Main agent logic package
│   │   ├── __init__.py                                     # Package initialization entry point
│   │   ├── agent.py                                        # ADK workflow graph definitions and nodes
│   │   ├── config.py                                       # Threshold settings and models configs
│   │   ├── fast_api_app.py                                 # FastAPI server for Pub/Sub webhooks
│   │   ├── security.py                                     # Regex-based PII scrub & injection check
│   │   └── app_utils/                                      # Utilities and helper scripts
│   └── tests/                                              # Evaluation test suites
│       ├── unit/                                           # Unit tests
│       │   ├── test_dummy.py                               # Basic baseline verification test
│       │   └── test_security.py                            # PII and injection security checks
│       ├── integration/                                    # Integration workflow tests
│       └── eval/                                           # Performance and intent satisfaction metrics
├── shopping-assistant/                                     # Project 2: Secure Agent Lab
│   ├── GUIDE.TXT                                           # Guided walkthrough for secure coding lab
│   ├── Screenshot 2026-06-28 115125.png                    # Terminal pre-commit check screenshot
│   ├── .pre-commit-config.yaml                             # Hook manager for pre-commit checks
│   ├── pyproject.toml                                      # Dependency config for shopping assistant
│   ├── uv.lock                                             # Lockfile containing pinned packages
│   ├── Dockerfile                                          # Container runtime specifications
│   ├── GEMINI.md                                           # Workspace prompt context for Gemini
│   ├── README.md                                           # Shopping assistant sub-readme
│   ├── threat_model.md                                     # Generated assessment via STRIDE skill
│   ├── deployment_metadata.json                            # Deploy configuration metadata
│   ├── agents-cli-manifest.yaml                        # manifest configuration for CLI tools
│   ├── .agents/                                            # Custom settings for Antigravity/ADK
│   │   ├── CONTEXT.md                                      # Local project rules and TDD requirements
│   │   ├── hooks.json                                      # PreToolUse hook matching rule definitions
│   │   ├── scripts/                                        # Guard scripts
│   │   │   └── validate_tool_call.py                       # Shell validation interceptor
│   │   └── skills/                                         # Declarative reasoning skills
│   │       └── stride-threat-model/                        # STRIDE modeling skill folder
│   │           └── SKILL.md                                # STRIDE skill description & rules
│   ├── .semgrep/                                           # Security rule directory
│   │   └── rules.yaml                                      # Custom credential scanning regex rule
│   ├── app/                                                # Agent application directory
│   │   └── agent.py                                        # Discount redemption tool implementation
│   ├── shopping_assistant/                                 # Main ADK configuration metadata folder
│   ├── deployment/                                         # Deployment script directories
│   └── tests/                                              # Security test suites
│       └── test_agent.py                                   # Pytest outcome-based security cases
├── title.md                                                # Day outline note file
├── Vibe Coding Agent Security and Evaluation_Day_4.pdf      # Complete course PDF handbook
└── README.md                                               # Day 4 parent documentation
```

### File Responsibilities

| File | Type | Responsibility |
|------|------|---------------|
| [ambient-expense-agent/expense_agent/agent.py](./ambient-expense-agent/expense_agent/agent.py) | Python | Defines the ADK `Workflow` graph, setting up edges between parser, security check, routing, review, and HITL nodes. |
| [ambient-expense-agent/expense_agent/security.py](./ambient-expense-agent/expense_agent/security.py) | Python | Contains regex patterns and functions for PII redaction (`scrub_pii`) and prompt injection validation (`detect_injection`). |
| [ambient-expense-agent/expense_agent/fast_api_app.py](./ambient-expense-agent/expense_agent/fast_api_app.py) | Python | Stands up the FastAPI server, providing `/pubsub` to process events and `/health` for checking status. |
| [shopping-assistant/app/agent.py](./shopping-assistant/app/agent.py) | Python | Configures the shopping assistant ReAct agent, initializing Gemini and implementing the `redeem_discount` tool. |
| [shopping-assistant/.agents/CONTEXT.md](./shopping-assistant/.agents/CONTEXT.md) | Markdown | Specifies local coding guidelines, safe patterns, and the TDD Planning Gate requirements. |
| [shopping-assistant/.agents/hooks.json](./shopping-assistant/.agents/hooks.json) | JSON | Configures the `PreToolUse` hook matcher that intercepts command line runs. |
| [shopping-assistant/.agents/scripts/validate_tool_call.py](./shopping-assistant/.agents/scripts/validate_tool_call.py) | Python | Script executed by the tool hook to scan and block destructive command strings. |
| [shopping-assistant/.semgrep/rules.yaml](./shopping-assistant/.semgrep/rules.yaml) | YAML | Custom Semgrep rule checking code for hardcoded Google API keys. |
| [shopping-assistant/.pre-commit-config.yaml](./shopping-assistant/.pre-commit-config.yaml) | YAML | Defines local git hooks for syntax formatting and security scanning on commit. |
| [shopping-assistant/tests/test_agent.py](./shopping-assistant/tests/test_agent.py) | Python | Contains outcome-based unit tests verifying discount redemption guardrails. |
| [shopping-assistant/threat_model.md](./shopping-assistant/threat_model.md) | Markdown | Documents the STRIDE threat assessment output by the custom threat modeling skill. |

---

## Getting Started

### Prerequisites
Before setting up the project, verify that the following dependencies are installed:
- **Python**: Version 3.11 or newer (download from [python.org](https://www.python.org/))
- **uv**: Python virtual environment manager (install instructions at [astral.sh/uv](https://docs.astral.sh/uv/getting-started/installation/))
- **Google Cloud SDK**: For logging and credential default detection (install via [cloud.google.com/sdk](https://cloud.google.com/sdk/docs/install))
- **API Keys**: A Google Gemini API Key is required. You can obtain one from Google AI Studio.

### Installation

Follow these steps to set up the workspace:

```bash
# Step 1: Navigate to the Day 4 workspace
cd "g:/Kaggle/Kaggle/Day 4"

# Step 2: Initialize git if not already present
git init
git config --local user.name "Kaggle Student"
git config --local user.email "student@example.com"

# Step 3: Install the agents-cli toolchain
uv tool install google-agents-cli
uvx google-agents-cli setup

# Step 4: Install dependencies for the Expense Agent
cd ambient-expense-agent
uv sync

# Step 5: Install dependencies and activate hooks for the Shopping Assistant
cd ../shopping-assistant
uv sync
uv run pre-commit install
```

### Configuration

The project reads configurations from environment variables. Set up a `.env` file in the root of the project you wish to run:

| Variable | Required | Description | Where to Obtain |
|----------|----------|-------------|-----------------|
| `GOOGLE_API_KEY` | Yes (Optional if Vertex configured) | Key used to authenticate Gemini API requests. | [Google AI Studio](https://aistudio.google.com/) |
| `GOOGLE_GENAI_USE_VERTEXAI` | No | Set to `True` to route requests through Vertex AI (defaults to `False`). | Vertex AI Console |
| `GOOGLE_CLOUD_PROJECT` | No | Google Cloud Project ID used for authentication fallbacks. | Google Cloud Console |

Create a `.env` file in `shopping-assistant/.env`:
```env
# VibeCarapace Environment Configuration
GOOGLE_API_KEY=AIzaSyYourActualAPIKeyHere
GOOGLE_GENAI_USE_VERTEXAI=False
```

### Running the Project

#### Running the Expense Agent Web Service
Navigate to the `ambient-expense-agent` directory and start the FastAPI server:

```bash
cd ambient-expense-agent
uv run uvicorn expense_agent.fast_api_app:app --port 8080 --reload
```

Expected output:
```
INFO:     Started server process [1234]
INFO:     Waiting for application startup.
INFO:     ADK Runner initialised for app 'expense_agent'
INFO:     Application startup complete.
INFO:     Uvicorn running on http://127.0.0.1:8080 (Press CTRL+C to quit)
```

#### Running the Shopping Assistant Playground
Navigate to the `shopping-assistant` directory and launch the interactive playground:

```bash
cd shopping-assistant
agents-cli playground
```

Expected output:
```
* Serving ADK Playground
* Running on http://127.0.0.1:8080/dev-ui/?app=app
```

---

## Workflow

The execution workflow is split between compile-time gating and run-time processing.

When a developer changes code or configuration, the compile-time hooks ensure that no vulnerable state is committed to version control. If the developer adds an insecure secret, the pre-commit parser catches it and blocks the commit. At runtime, when an expense event or product transaction is initiated, the system executes a strict multi-stage workflow.

```
                                  [START]
                                     |
                                     v
                      +------------------------------+
                      |    Ingest Event Payload      |
                      |   (Pub/Sub JSON / HTTP API)  |
                      +--------------+---------------+
                                     |
                                     v
                      +------------------------------+
                      |   parse_expense_email Node   |
                      |   - Decodes Base64 payloads  |
                      |   - Validates JSON format    |
                      +--------------+---------------+
                                     |
                                     +--------------------------+
                                     | [PARSED]                 | [ERROR]
                                     v                          v
                      +------------------------------+   +--------------+
                      |   security_checkpoint Node   |   | Parse Error  |
                      |   - Scrubs credit cards/SSNs |   | Friendly Msg |
                      |   - Scans for injections     |   +--------------+
                      +--------------+---------------+
                                     |
                                     +--------------------------+
                                     | [CLEAN]                  | [INJECTION_DETECTED]
                                     v                          v
                      +------------------------------+   +------------------------------+
                      |    route_by_amount Node      |   |    request_approval Node     |
                      |  - Checks $100 threshold     |   |    - Pauses Execution        |
                      +-------+--------------+-------+   |    - Manager input requested |
                              |              |           +--------------+---------------+
                    [< $100]  |     [>= $100]|                          |
                              v              v                          |
                      +-------+-----+  +-----+-------+                  |
                      |auto_approve |  |review_agent |                  |
                      |Approves run |  |  (Gemini)   |                  |
                      +-------+-----+  +-----+-------+                  |
                              |              |                          |
                              |              +------------------------->|
                              |                                         |
                              |                                     [Resumed]
                              |                                         v
                              |                          +--------------+---------------+
                              |                          |   process_decision Node      |
                              |                          |   - Logs final status        |
                              |                          |   - Format return payload    |
                              |                          +--------------+---------------+
                              |                                         |
                              +-------------------+---------------------+
                                                  |
                                                  v
                                                [END]
```

The system first validates the input schema. If it fails, a friendly error response is generated. If successful, the text is run through the PII Redactor. The clean text is then scanned for injections. If clean, the workflow routes the transaction by amount. Under $100, the task auto-approves. At $100 or above, it calls Gemini to audit policy risks, issues alerts, and triggers a manager approval pause. If the injection guard fires, the LLM is bypassed, and the task goes straight to the manager approval queue. Once the manager approves or rejects the task, the transaction finishes.

---

## Implementation Details

### Security Checkpoint (PII and Injection)
This component parses unstructured text, redacting sensitive patterns and identifying prompt injection attacks. It is implemented in `ambient-expense-agent/expense_agent/security.py`.

```python
# Extracted from expense_agent/security.py
def scrub_pii(text: str) -> tuple[str, list[str]]:
    """Replace PII tokens in *text* with safe placeholder strings."""
    redacted: list[str] = []

    for pii in REDACT_PATTERNS:
        placeholder = f"[{pii.category}]"

        def _replace(m: re.Match, _cat: str = pii.category, _ph: str = placeholder) -> str:
            if _cat not in redacted:
                redacted.append(_cat)
            return _ph

        text = pii.pattern.sub(_replace, text)

    return text, redacted
```

### Discount Redemption Tool
This tool processes retail codes while enforcing single-use restrictions and registration checks. It is implemented in `shopping-assistant/app/agent.py`.

```python
# Extracted from app/agent.py
def redeem_discount(code: str, user_id: str) -> str:
    """Agent Tool: Redeem a single-use discount code for a user."""
    if code not in DISCOUNT_STORE:
        return "Error: Invalid discount code."
    if DISCOUNT_STORE[code]:
        return "Error: Discount code has already been redeemed."
    if not user_id or user_id.startswith("guest_"):
        return "Error: Registered user account required to redeem discounts."

    DISCOUNT_STORE[code] = True
    return f"Success: Discount code {code} redeemed successfully for user {user_id}."
```

### PreToolUse Agent Hook
This script intercepts tool execution, inspecting command arguments to block destructive actions. It is implemented in `shopping-assistant/.agents/scripts/validate_tool_call.py`.

```python
# Extracted from validate_tool_call.py
def main():
    try:
        context = json.load(sys.stdin)
        command = context.get("tool_args", {}).get("CommandLine", "")

        if "rm -rf /" in command or "mkfs" in command:
            print("BLOCKED: Destructive command detected.", file=sys.stderr)
            sys.exit(1)

        print("APPROVED: Command validation passed.")
        sys.exit(0)
    except Exception as e:
        print(f"Validation error: {e}", file=sys.stderr)
        sys.exit(1)
```

### Custom Semgrep Gating Rule
This rule configuration matches Google API key patterns during commit. It is implemented in `shopping-assistant/.semgrep/rules.yaml`.

```yaml
# Extracted from .semgrep/rules.yaml
rules:
  - id: detect-hardcoded-google-api-key
    pattern-regex: 'AIzaSy[A-Za-z0-9_\-]*'
    message: "Security Issue: Hardcoded Google API key prefix detected."
    languages:
      - python
    severity: ERROR
```

---

## Code Walkthrough

This section traces a standard run through the event-driven expense processing agent (`ambient-expense-agent`), mapping execution steps to their respective code modules.

**Step 1: Event Reception** — `fast_api_app.py:handle_pubsub`
A Pub/Sub payload is sent to the `/pubsub` HTTP POST endpoint. The function receives the request, extracts the base64-encoded string or direct JSON payload, and initializes a session using `InMemorySessionService`. It then passes the message to `runner.run_async`.

**Step 2: Input Parsing** — `agent.py:parse_expense_email`
The parsed message string is loaded into this node. The function attempts to parse the payload as JSON. It checks for the required `amount` field. If successful, it returns a `PARSED` route and passes a structured dictionary containing amount, category, date, and description.

**Step 3: Security Screening** — `agent.py:security_checkpoint`
The parsed dictionary is sent to this node. It calls `scrub_pii` from `security.py` to strip out SSNs or credit card patterns, updating the description. It then runs `detect_injection` on the sanitized string. If injection indicators are found, it routes to `INJECTION_DETECTED`; otherwise, it routes to `CLEAN`.

**Step 4: Route by Value** — `agent.py:route_by_amount`
If marked `CLEAN`, this routing function stores the validated expense dictionary in the session state. It evaluates the amount against the threshold config (`config.review_threshold`). If the amount is under $100, it routes to `AUTO_APPROVE`; if $100 or above, it routes to `NEEDS_REVIEW`.

**Step 5: Automated Policy Review** — `agent.py:review_agent`
When an expense exceeds $100, the `review_agent` runs. The agent runs in `single_turn` mode using Gemini. It inspects the record for policy risks and calls `emit_expense_alert` to print structured JSON alerts to stdout. It then returns a risk recommendation.

**Step 6: Workflow Suspension** — `agent.py:request_approval`
This node yields a `RequestInput` object. The ADK runner pauses the workflow session, leaving it in a suspended state. The payload is sent to the UI, waiting for a manager to submit an approval response.

**Step 7: Final Processing** — `agent.py:process_decision`
When the manager submits a response, the workflow resumes at this node. It parses the response (e.g. `approve` or `reject`), logs the decision, and outputs a confirmation string.

---

## API Reference

The event-driven ambient service exposes a FastAPI backend for processing transaction events.

### `POST /pubsub`

**Description:** Accept a Google Cloud Pub/Sub push message, parse its contents, and run the payload through the security-gated ADK workflow.

**Request Body:**
```json
{
  "message": {
    "data": "eyJhbW91bnQiOiAxNTAsICJzdWJtaXR0ZXIiOiAiYWxpY2VAY28uY29tIiwgImNhdGVnb3J5IjogInRyYXZlbCIsICJkZXNjcmlwdGlvbiI6ICJGbGlnaHQgdG8gTllDIiwgImRhdGUiOiAiMjAyNi0wNi0yOCJ9",
    "attributes": {}
  },
  "subscription": "projects/my-project/subscriptions/expense-sub"
}
```

**Response:**
```json
{
  "status": "ok",
  "user_id": "expense-sub",
  "session_id": "8f8e8d8c-8b8a-8988-8786-858483828180",
  "events": [
    {
      "author": "agent",
      "content": {
        "status": "approved",
        "amount": 150.0,
        "submitter": "alice@co.com",
        "category": "travel",
        "description": "Flight to NYC",
        "date": "2026-06-28"
      }
    }
  ]
}
```

**Example:**
```bash
curl -X POST http://localhost:8080/pubsub \
  -H "Content-Type: application/json" \
  -d '{"message": {"data": "eyJhbW91bnQiOiAxNTAsICJzdWJtaXR0ZXIiOiAiYWxpY2VAY28uY29tIiwgImNhdGVnb3J5IjogInRyYXZlbCIsICJkZXNjcmlwdGlvbiI6ICJGbGlnaHQgdG8gTllCIiwgImRhdGUiOiAiMjAyNi0wNi0yOCJ9"}}'
```

### `GET /health`

**Description:** Liveness probe to check the health status of the FastAPI web service.

**Response:**
```json
{
  "status": "healthy"
}
```

**Example:**
```bash
curl -X GET http://localhost:8080/health
```

---

## Developer Story

### Who We Are
We are the engineering team participating in the Kaggle AI Agent Intensive. We specialize in building secure, event-driven, and verifiable AI architectures. Our background combines python software engineering, cloud architecture, and security operations, focused on making non-deterministic systems safe for production.

### Challenges Faced
One of the primary challenges we faced was balancing developer productivity with security controls. When we first introduced automated git pre-commit scans using Semgrep, the agent's workflow would occasionally fail due to path configuration differences. In a multi-project monorepo layout, git hooks execute relative to the git repository root directory, whereas the rules config resides in subfolders. Getting pre-commit to run Semgrep using relative paths (e.g. `shopping-assistant/.semgrep/rules.yaml`) required careful configuration to ensure keys were blocked without breaking local workflows.

Another challenge was managing the state transitions of the agent's tools. In `redeem_discount`, we observed that using standard in-memory dictionaries for discount codes works fine in single-user CLI environments, but fails in multi-threaded runtimes. If two events check code validity at the same millisecond, both might read `False` before either updates the state, exposing the system to double-redemption attacks. This helped us realize that we cannot rely on the LLM to manage state synchronization; the tool itself must implement robust, deterministic safety limits.

Finally, configuring prompt injection patterns proved challenging. Adversaries can bypass basic keyword filters using creative spelling or spacing. Designing robust checks that catch malicious intent while avoiding false positives on valid inputs (like an invoice for an "approved training course") required careful iteration. We addressed this by routing flagged runs to human review rather than rejecting them immediately.

### How We Built It
We structured the development process using a test-driven approach. First, we wrote the static security scripts (`security.py`), establishing PII regex parsers and prompt filters. Next, we wrote a test suite in `test_security.py` to verify the logic against multiple payloads. Once the security foundation was verified, we scaffolded the ADK workflows. We integrated the FastAPI web interface, creating a Pub/Sub trigger that routes parsed payloads into the ADK graph.

For the shopping assistant, we focused on "shift-left" protections. We wrote the pre-commit configuration and custom Semgrep rules to detect hardcoded key patterns. We then intentionally added a mock API key in `app/agent.py` to test the gating. As expected, the git hook caught the key and blocked the commit. We then added the `PreToolUse` hooks in `.agents/hooks.json` and implemented `validate_tool_call.py`. Finally, we created the `stride-threat-model` skill to check the architecture and generate the `threat_model.md` file. The final step was verifying that the entire suite passes local unit and integration tests.

### Key Learnings

**Learning 1: Context-as-a-Perimeter Design**
Security cannot rely solely on the model's instructions. A safety envelope must be enforced at the runtime boundaries using deterministic validation checkpoints.

**Learning 2: Git Hook Gating**
Automating security scans locally ensures that credential leaks or policy violations are caught and fixed before code leaves the workstation.

**Learning 3: Concurrency Vulnerabilities in Tools**
In-memory variables are vulnerable to race conditions in multi-threaded environments. High-stakes tools must implement database-level transactions or locks.

**Learning 4: Mid-Trajectory Tool Hooks**
Standard git hooks cannot protect running agents from bad decisions. Mid-trajectory hooks are necessary to validate commands before they run.

**Learning 5: Declarative Agent Skills**
Isolating complex reasoning tasks (like STRIDE threat modeling) into modular skill folders keeps everyday agent contexts clean while providing specialized skills on demand.

**Learning 6: Calibration via Standardized Exams**
Standardized testing calibrates an agent's reasoning capabilities, but custom intent satisfaction evaluations are still required for production alignment.

### Why We Built This
We built this framework to address the trust gap in autonomous agent systems. As teams adopt AI-assisted development, the code created by these workflows is deployed at increasing speed. Without automated gating, organizations risk deploying vulnerabilities or leaking credentials. This project provides a blueprint for building secure, observable, and compliant agentic systems.

---

## Scalability Considerations

### Request Throughput and Concurrency
The current reference code uses an in-memory dictionary to store discount codes. In high-concurrency environments, this design is vulnerable to race conditions. To scale, replace in-memory dictionaries with a transactional database (like PostgreSQL or Cloud Spanner) and enforce isolation levels using optimistic concurrency control or pessimistic locking (e.g. `SELECT FOR UPDATE`).

### Session State Persistence
The FastAPI server currently uses `InMemorySessionService`, which resets when the process restarts. To support horizontal scaling across multiple containers, replace the in-memory store with a distributed cache (like Redis) or a document store (like Firestore) to persist session state across instances.

### Model Latency and Cost Optimization
Running multiple LLM-based evaluations increases latency and API costs. To optimize:
1. Use lightweight models (like Gemini 3.1 Flash Lite) for initial checks.
2. Implement prompt compression and limit context window token sizes.
3. Cache repetitive evaluations (like static validation steps) at the gateway layer.

### Agent Egress Governance
As agents use more tools, outbound network traffic becomes non-deterministic. In production environments, configure network proxies to restrict egress to pre-approved API domains, blocking unauthorized data exfiltration.

### CI/CD Integration
Move local pre-commit gates to the remote CI/CD pipeline (e.g. GitHub Actions). Run Semgrep and vulnerability scans on every push, ensuring security policies are enforced even if developers bypass local hooks.

---

## Testing

VibeCarapace includes unit and integration tests to verify security guardrails and logic boundaries.

### Unit Tests
Located in `ambient-expense-agent/tests/unit/test_security.py`, these tests verify:
- Credential and credit card pattern redaction in `scrub_pii`.
- Prompt injection detection in `detect_injection`.
- `security_checkpoint` routing behavior.

### Integration/Security Tests
Located in `shopping-assistant/tests/test_agent.py`, these tests verify:
- Multi-turn state mutations for discount codes.
- Registered user account checks.
- Invalid discount code rejections.

To run tests in the `ambient-expense-agent` directory:
```bash
cd ambient-expense-agent
uv run pytest tests/unit
```

To run tests in the `shopping-assistant` directory:
```bash
cd shopping-assistant
uv run pytest tests/test_agent.py
```

---

## Known Limitations

**Limitation:** Volatile In-Memory Storage
**Description:** Discount codes and session records are stored in memory, resetting when the process restarts.
**Workaround:** Persist state in a database like PostgreSQL or Redis.

**Limitation:** Basic User ID Validation
**Description:** User authentication relies on a string prefix check (`user_id.startswith("guest_")`), which is easy to spoof.
**Workaround:** Integrate cryptographically signed JWT tokens for user identity verification.

**Limitation:** Bypasseable Local Hooks
**Description:** Git pre-commit hooks can be bypassed using the `--no-verify` flag.
**Workaround:** Configure the remote CI/CD pipeline to block pull requests that fail Semgrep scans.

**Limitation:** Hardcoded Review Thresholds
**Description:** The $100 auto-approval threshold is hardcoded in the configuration dataclass.
**Workaround:** Load configuration thresholds from a dynamic remote configurations service.

**Limitation:** Heuristic Injection Detection
**Description:** Heuristic regex patterns can miss advanced semantic injection techniques.
**Workaround:** Implement a dual-system check combining regex filters with an LLM-based classifier.

---

## Future Roadmap

| Phase | Feature | Description | Priority |
|-------|---------|-------------|----------|
| v1.1  | JWT-Based Identity Verification | Replace string checks with JWT verification to secure tool inputs. | High |
| v1.1  | Redis-Backed State Storage | Replace in-memory states with Redis to support scaling. | High |
| v1.2  | Remote Config Management | Allow loading and updating thresholds dynamically without restarts. | Medium |
| v1.2  | LLM-Based Injection Screening | Add a secondary LLM classifier to catch advanced injection patterns. | Medium |
| v1.2  | Containerized gVisor Sandboxes | Package tools to run in isolated kernel sandboxes automatically. | Medium |
| v2.0  | SPIFFE Agent Identity Integration | Assign SPIFFE IDs to agents for secure service-to-service calls. | Low |
| v2.0  | Real-Time Event Audit Ledger | Log transactions to an immutable ledger for compliance auditing. | Low |
| v2.0  | Automated Remediation Loops | Auto-resolve dependencies using secure mirrors when slopsquatting is found. | Low |

---

## FAQs

**Q: Why doesn't Semgrep detect mock API keys with default configs?**
A: Default Semgrep rules focus on high-confidence, production-grade secrets, ignoring patterns that use words like "mock" or contain hyphens to reduce false positives. VibeCarapace uses custom regex configurations (`AIzaSy[A-Za-z0-9_\-]*`) to ensure mock keys are detected during local development.

**Q: Can pre-commit hooks be bypassed by developers?**
A: Yes, developers can bypass local git hooks by adding the `--no-verify` flag to their commits. Because local hooks are bypassable, organizations must enforce the same checks in their remote CI/CD pipelines.

**Q: How does the PreToolUse hook intercept commands without changing the code?**
A: The ADK runtime reads `.agents/hooks.json` on startup. When an agent requests a tool execution (like `run_command`), the runtime pauses execution, forwards the command to the validator script, and aborts the run if the script returns a non-zero exit code.

**Q: Why do we use separate nodes for PII scrubbing and prompt injection checks?**
A: They are executed in sequence within the same `security_checkpoint` node. PII is scrubbed first so that the injection check runs on clean text, ensuring sensitive data is not exposed to the injection scanner.

**Q: What is the "Confused Deputy" problem?**
A: It is an escalation pattern where an attacker tricks an agent into using its high-privilege permissions to execute unauthorized tasks, such as modifying records on behalf of a guest user.

**Q: What is slopsquatting?**
A: It is a supply-chain attack where threat actors publish malware packages using names hallucinated by LLMs, hoping autonomous agents will pull the package into their environments.

**Q: How does the system handle high-value expenses without auto-rejecting them?**
A: Claims exceeding $100 are routed to the `review_agent` for risk evaluation and then sent to the `request_approval` node. The workflow pauses and waits for manager approval rather than auto-rejecting.

**Q: What is the benefit of a "Stateful Quarantine"?**
A: It revokes an agent's active tool permissions when an anomaly is found while preserving its memory state. This allows security teams to inspect the issue without losing execution context.

---

## Contributing

We welcome contributions to VibeCarapace. Please follow these guidelines:
1. **Fork the Repository**: Create a personal fork of the repository on GitHub.
2. **Branching**: Create a feature branch using the format `feature/your-feature-name` or `fix/your-bug-name`.
3. **Commit Messages**: Follow standard commit message guidelines (e.g. `feat: add database state support`).
4. **Code Quality**: Run `agents-cli lint` and ensure all tests pass before submitting a pull request.
5. **Security**: Do not commit secrets, API keys, or credentials. All changes must pass the pre-commit checks.

---

## License

Copyright 2026 Google LLC. Licensed under the Apache License, Version 2.0 (the "License"); you may not use this file except in compliance with the License. You may obtain a copy of the License at:

http://www.apache.org/licenses/LICENSE-2.0

Unless required by applicable law or agreed to in writing, software distributed under the License is distributed on an "AS IS" BASIS, WITHOUT WARRANTIES OR CONDITIONS OF ANY KIND, either express or implied. See the License for the specific language governing permissions and limitations under the License.

---

## Acknowledgements

- **Google and Kaggle**: For hosting the 5-Day Intensive Vibe Coding Course.
- **Instructors**: Sokratis Kartakis, Aron Eidelman, Wafae Bakkali, and Meltem Subasioglu.
- **Content Contributors**: Priya Pandey, Antonio Gulli, Reah Miyara, and Sita Lakshmi Sangameswaran.
- **Editors and Designers**: Anant Nawalgaria and Michael Lanning.
- **Open Source Security Tools**: The Semgrep, Pytest, and pre-commit developer communities.
- **Security Research**: Wiz and Knostic teams for their analyses of agentic attack vectors.

