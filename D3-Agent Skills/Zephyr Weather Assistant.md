# Zephyr_Weather_Assistant & AGENT SKILLS LAB

```
 ███████╗███████╗██████╗ ██╗  ██╗██╗   ██╗██████╗ 
╚══███╔╝██╔════╝██╔══██╗██║  ██║╚██╗ ██╔╝██╔══██╗
  ███╔╝ █████╗  ██████╔╝███████║ ╚████╔╝ ██████╔╝
 ███╔╝  ██╔══╝  ██╔═══╝ ██╔══██║  ╚██╔╝  ██╔══██╗
███████╗███████╗██║     ██║  ██║   ██║   ██║  ██║
╚══════╝╚══════╝╚═╝     ╚═╝  ╚═╝   ╚═╝   ╚═╝  ╚═╝
                                                   
 ██╗    ██╗███████╗ █████╗ ████████╗██╗  ██╗███████╗██████╗ 
 ██║    ██║██╔════╝██╔══██╗╚══██╔══╝██║  ██║██╔════╝██╔══██╗
 ██║ █╗ ██║█████╗  ███████║   ██║   ███████║█████╗  ██████╔╝
 ██║███╗██║██╔══╝  ██╔══██║   ██║   ██╔══██║██╔══╝  ██╔══██╗
 ╚███╔███╔╝███████╗██║  ██║   ██║   ██║  ██║███████╗██║  ██║
  ╚══╝╚══╝ ╚══════╝╚═╝  ╚═╝   ╚═╝   ╚═╝  ╚═╝╚══════╝╚═╝  ╚═╝
                                                   
  █████╗  ██████╗███████╗██╗███████╗████████╗ █████╗ ███╗   ██╗████████╗
 ██╔══██╗██╔════╝██╔════╝██║██╔════╝╚══██╔══╝██╔══██╗████╗  ██║╚══██╔══╝
 ███████║██║     ███████╗██║███████╗   ██║   ███████║██╔██╗ ██║   ██║   
 ██╔══██║██║     ╚════██║██║╚════██║   ██║   ██╔══██║██║╚██╗██║   ██║   
 ██║  ██║╚██████╗███████║██║███████║   ██║   ██║  ██║██║ ╚████║   ██║   
 ╚═╝  ╚═╝ ╚═════╝╚══════╝╚═╝╚══════╝   ╚═╝   ╚═╝  ╚═╝╚═╝  ╚═══╝   ╚═╝   
```╗ ██║█████╗  ███████║   ██║   ███████║█████╗  ██████╔╝
 ██║███╗██║██╔══╝  ██╔══██║   ██║   ██╔══██║██╔══╝  ██╔══██╗
 ╚███╔███╔╝███████╗██║  ██║   ██║   ██║  ██║███████╗██║  ██║
  ╚══╝╚══╝ ╚══════╝╚═╝  ╚═╝   ╚═╝   ╚═╝  ╚═╝╚══════╝╚═╝  ╚═╝
                                                  
  █████╗  ██████╗███████╗██╗███████╗████████╗ █████╗ ███╗   ██╗████████╗
 ██╔══██╗██╔════╝██╔════╝██║██╔════╝╚══██╔══╝██╔══██╗████╗  ██║╚══██╔══╝
 ███████║██║     ███████╗██║███████╗   ██║   ███████║██╔██╗ ██║   ██║   
 ██╔══██║██║     ╚════██║██║╚════██║   ██║   ██╔══██║██║╚██╗██║   ██║   
 ██║  ██║╚██████╗███████║██║███████║   ██║   ██║  ██║██║ ╚████║   ██║   
 ╚═╝  ╚═╝ ╚═════╝╚══════╝╚═╝╚══════╝   ╚═╝   ╚═╝  ╚═╝╚═╝  ╚═══╝   ╚═╝   
```

> *An autonomous, agent-to-agent protocol enabled weather assistant built with Google Agent Development Kit (ADK) featuring dynamic tool execution, structured cloud telemetry, and progressive skill loading.*

![Python](https://img.shields.io/badge/Python-3.11-3776AB?style=flat-square&logo=python&logoColor=white)
![Framework](https://img.shields.io/badge/Framework-Google_ADK_0.6.0-4285F4?style=flat-square&logo=google&logoColor=white)
![AI Model](https://img.shields.io/badge/Model-Gemini_Flash-F4B400?style=flat-square&logo=google-gemini&logoColor=white)
![Platform](https://img.shields.io/badge/Platform-Kaggle_AI_Agents-20BEFF?style=flat-square&logo=kaggle&logoColor=white)
![A2A SDK](https://img.shields.io/badge/Protocol-A2A_SDK-00C7B7?style=flat-square)
![License](https://img.shields.io/badge/License-Apache_2.0-D22128?style=flat-square)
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

The Zephyr_Weather_Assistant and Agent Skills Lab represents a state-of-the-art implementation of autonomous agent technology, developed as part of a structured curriculum focused on modern agentic engineering. At its core, the project demonstrates how standard Large Language Models (LLMs) can be elevated from simple chat interfaces into specialized, context-aware operators. By utilizing the Google Agent Development Kit (ADK) and integrating the Agent-to-Agent (A2A) protocol, this system acts as both a functional local utility and a modular blueprint for distributed agentic architectures.

The primary problem solved by this system is the gap between general-purpose model reasoning and specific, deterministic tools. While standard models can speculate on the weather, they lack real-time accuracy and fail to operate under local temporal constraints. This project bridges that gap by connecting Gemini Flash to custom tools that simulate live queries and return timezone-specific time data. Rather than hardcoding these inputs into the prompt, the agent uses a ReAct (Reasoning and Acting) loop to query the external environment dynamically, returning verified, accurate data to the client surface.

Furthermore, this repository contains a complete exploration of the "Agent Skills" design paradigm. As agents scale within organizations, developers face the challenge of context bloat, where overloading a single system prompt leads to performance degradation and increased API billing. This project demonstrates "progressive disclosure," a design pattern that structures skills in isolated directories, loading only metadata at startup, and pulling instruction bodies and auxiliary assets into memory exclusively on demand. This approach enables a single agent to utilize hundreds of distinct skills without experiencing context rot.

Built primarily for AI developers, researchers, and systems architects, the project showcases how to implement, evaluate, and package capabilities for autonomous operations. The dual structure of the repository—housing a functional FastAPI-backed weather assistant alongside a comprehensive local skill tutorial—provides a complete framework. Users can interact with the agent locally through an interactive playground, test its APIs, trace its tool executions via OpenTelemetry, and deploy the entire configuration to Google Cloud Platform.

---

## Course Context

This project was developed within the framework of a highly specialized educational program designed to train engineers in agentic workflows and collaborative development methodologies:

> 📚 **Course:** 5-Day AI Agents: Intensive Vibe Coding Course With Google
> **Platform:** Kaggle | **Day:** Day 3 of 5 | **Date:** June 17, 2026
> **Assignment:** Day 3 Project - Building Skilled Agents and Local Tool Call Routing

The focus of Day 3 is "Agent Skills"—moving beyond basic routing to equip agents with procedural memory, enabling them to execute complex, step-by-step tasks. In the context of the course, this assignment demonstrates how to separate core runtime infrastructure from specific domain expertise. While the agent runtime remains simple and interchangeable, the skills library serves as the durable, version-controlled repository of organizational knowledge.

This assignment heavily leverages the "vibe coding" methodology. Vibe coding describes a modern software construction workflow where natural language instructions and declarative specifications drive the creation of application logic. Rather than manually writing boilerplate code, the developer acts as a systems orchestrator, using conversational prompts to guide an AI coding agent to generate, modify, and test components. By treating the AI assistant as a collaborative coding partner, developer productivity is amplified, shifting the focus from syntax to architectural design, security, and verification.

---

## Assignment Objectives

The objectives of the Day 3 assignment focus on building, evaluating, and packaging modular agent skills:

**Primary Objective:**
Establish a fully functional, skilled agent workspace that integrates local Python tools, supports the Agent-to-Agent (A2A) communication protocol, maps session registry and telemetry pipelines to Google Cloud services, and implements a multi-level skill library that handles tasks ranging from git formatting to SQL schema validation.

**Learning Outcomes:**
1. **Procedural Memory Design:** Master the configuration of `SKILL.md` structures, including YAML frontmatter for trigger detection and progressive disclosure mechanics.
2. **Deterministic Tool Integration:** Define and bind local Python functions to the ADK agent, enabling precise function calling and arguments extraction.
3. **Multi-Surface Orchestration:** Configure FastAPI lifespans to bind standard REST endpoints, dynamic Agent Card metadata, and A2A JSON-RPC protocols.
4. **Structured Telemetry Pipelines:** Instrument applications with OpenTelemetry to track prompt-response traces, metrics, and structural logs.
5. **Evaluation-Driven Development (EDD):** Implement automated test cases (EXACT, IN_ORDER, ANY_ORDER) to validate tool trajectories before deployment.

**Success Criteria:**

| Criterion | Implementation |
|-----------|---------------|
| Dynamic Tool Call Routing | Root agent in [agent.py](./Zephyr_Weather_Assistant/app/agent.py) successfully selects and runs `get_weather` and `get_current_time`. |
| A2A Compliance | [fast_api_app.py](./Zephyr_Weather_Assistant/app/fast_api_app.py) mounts dynamic Agent Cards and routes JSON-RPC requests via the A2A SDK. |
| Process-Wide Services | Central registry in [services.py](./Zephyr_Weather_Assistant/app/app_utils/services.py) binds shared sessions and artifact caches across surfaces. |
| Telemetry Export | Cloud logging and tracing configured via [telemetry.py](./Zephyr_Weather_Assistant/app/app_utils/telemetry.py) to push data to GCP and GCS buckets. |
| Multi-Level Skills | Four distinct skills implemented in `skills_tutorial/` and validated against test scripts in `git_test/`. |

---

## System Architecture

The system is designed with a clear separation of concerns, ensuring that the runtime remains decoupled from domain skills and third-party APIs. The architecture is split into three core layers: the Client/Surface Plane, the Execution Runtime Plane, and the Infrastructure/Service Plane.

The Entry Point of the application is served by FastAPI or the CLI. When running in a local environment, `agents-cli playground` boots a local server that connects the user directly to the agent runtime. For API-based integrations, the FastAPI server exposes endpoints for feedback submission and registers agent capabilities dynamically. The communication loop is handled by a dedicated `Runner` class, which acts as the coordinator, pulling session states and writing artifacts as the agent proceeds.

```
┌─────────────────────────────────────────────────────────────────┐
│                    Zephyr_Weather_Assistant                     │
│                       System Architecture                       │
└─────────────────────────────────────────────────────────────────┘

   ┌──────────────┐      ┌──────────────┐      ┌──────────────┐
   │ CLI Terminal │      │  Web Browser │      │  A2A Clients │
   └──────┬───────┘      └──────┬───────┘      └──────┬───────┘
          │                     │                     │
          │               ┌─────▼──────┐              │
          └──────────────▶│  FastAPI   │◀─────────────┘
                          │  Backend   │
                          └─────┬──────┘
                                │
                      ┌─────────▼──────────┐
                      │    ADK Runner      │
                      │  ┌──────────────┐  │
                      │  │  Session     │  │
                      │  │  Registry    │  │
                      │  └──────┬───────┘  │
                      └─────────┼──────────┘
                                │
                      ┌─────────▼──────────┐
                      │     Root Agent     │
                      │  (Gemini Flash)    │
                      └────┬───────────┬───┘
                           │           │
            ┌──────────────▼─────┐     └──────────────┐
            │ Local Python Tools │                    │
            │  - get_weather     │             ┌──────▼──────┐
            │  - get_current_time│             │  Skills DB  │
            └────────────────────┘             │ (SKILL.md)  │
                                               └──────┬──────┘
                                                      │
                       ┌──────────────────────────────▼┐
                       │  - git-commit-formatter       │
                       │  - license-header-adder       │
                       │  - json-to-pydantic           │
                       │  - database-schema-validator  │
                       └───────────────────────────────┘
```

The core execution engine is the `root_agent` defined in the application. It uses a parameterized instance of Gemini Flash that coordinates with the client via Google's ADK. When a request is received, the model decides if it needs to query its tools or execute script-based checks. During this process, the agent's behavior is guided dynamically by the selected skills from the Skills Database. The runtime is monitored via a telemetry pipeline that intercepts GenAI inputs and outputs, formatting them into OpenTelemetry spans and uploading traces to a designated Cloud Storage logs bucket.

---

## Technology Stack

The project relies on a modern, modular Python stack integrated with Google Cloud services:

| Category | Technology | Version | Purpose |
|----------|-----------|---------|---------|
| Language | Python | >=3.11, <3.14 | Core language for runtime execution and tool scripting |
| Framework | Google ADK | >=2.0.0, <3.0.0 | Orchestrates agent creation, tool registration, and local runners |
| AI Model | Gemini Flash | gemini-flash-latest | Underlies the root agent to handle natural language reasoning |
| HTTP Server | FastAPI | ~0.111.0 | Exposes endpoints for REST APIs, dynamic metadata, and feedback logging |
| Interop Protocol | A2A SDK | ~=0.3.22 | Exposes JSON-RPC endpoints to enable cross-agent coordination |
| Telemetry | OpenTelemetry | >=0.1.0 | Instruments model calls and exports traces to GCP |
| Storage FS | GCSFS | >=2024.11.0 | Connects local file operations to Cloud Storage buckets |
| Package Manager| Astral uv | Latest | Manages virtual environments, lock files, and dev tools |
| Lint & Style | Ruff | >=0.4.6, <1.0.0 | Performs syntax checking, code styling, and import sorting |
| Type Checker | Astral ty | >=0.0.1a0 | Rust-based type checking to guarantee structural stability |
| Testing | pytest | >=9.0.2 | Executes unit, integration, and evaluation suites |

```
zephyr-Zephyr_Weather_Assistant
├── google-adk[gcp] (>=2.0.0, <3.0.0)
│   ├── google-genai
│   └── google-cloud-aiplatform
├── a2a-sdk[http-server] (~=0.3.22)
│   └── fastapi (>=0.111.0)
├── aiohttp (>=3.13.4)
├── opentelemetry-instrumentation-google-genai (>=0.1.0, <1.0.0)
├── gcsfs (>=2024.11.0)
└── google-cloud-logging (>=3.12.0, <4.0.0)
```

---

## Key Features

### 1. Tool-Based ReAct Agent Loop
The weather assistant utilizes a ReAct pattern implemented via Google's ADK in [agent.py](./Zephyr_Weather_Assistant/app/agent.py). Rather than attempting to guess timezone offsets or generate fake weather conditions, the agent delegates queries to `get_weather` and `get_current_time`. The underlying LLM acts as the router, extracting input entities and executing the local code blocks before composing the final user response.

### 2. Agent-to-Agent (A2A) Protocol Support
To support decentralized agent networks, the FastAPI app registers A2A routes using the A2A SDK in [a2a.py](./Zephyr_Weather_Assistant/app/app_utils/a2a.py). This registers a dynamic agent card endpoint at `/a2a/app/.well-known/agent-card`, allowing external agents to query its capabilities, inputs, and RPC endpoints. It also starts a JSON-RPC listener that maps incoming request payloads directly to the ADK `Runner` lifecycle.

### 3. Process-Wide Service Registry
Session and artifact management are centralized under a unified service registry in [services.py](./Zephyr_Weather_Assistant/app/app_utils/services.py). By registering under `shared://session` and `shared://artifact`, the REST API, the A2A server, and local CLI tools reference the exact same memory store. This ensures that session history is maintained consistently across different client surfaces.

### 4. Bounded Telemetry Pipeline
The telemetry system configured in [telemetry.py](./Zephyr_Weather_Assistant/app/app_utils/telemetry.py) integrates OpenTelemetry and GCP exporters. When a logs bucket is defined, it switches trace recording to a privacy-safe `NO_CONTENT` mode. This captures call metadata and execution latencies while keeping raw prompt and response payloads out of trace logs, uploading the raw logs securely to Google Cloud Storage.

### 5. Level 1 Skill: Git Commit Formatting
The `git-commit-formatter` skill in `skills_tutorial/` provides natural language instructions that intercept developer requests to commit code. It enforces the Conventional Commits specification, standardizing commit prefixes (e.g., `feat:`, `fix:`) and structure without relying on rigid scripts. This demonstrates pure prompt-based routing and formatting.

### 6. Level 2 Skill: Asset-Backed License Injection
The `license-header-adder` skill shows how static assets can be loaded into an agent's workflow. It references a license template file (`HEADER_TEMPLATE.txt`) in its `resources/` folder. When the agent is prompted to add a copyright header, it reads the template file and injects the header at the top of target source files while preserving the original code.

### 7. Level 3 Skill: Few-Shot Pydantic Conversion
The `json-to-pydantic` skill uses few-shot examples to teach the agent how to generate structured Python data models. Rather than overloading the model with rules about syntax and imports, the skill contains a set of golden inputs and outputs in its `examples/` directory. This guides the agent to convert raw JSON arrays into Pydantic models with type annotations.

### 8. Level 4 Skill: Script-Based SQL Schema Validation
The `database-schema-validator` skill shows how to delegate complex validation logic to deterministic Python code. It wraps a verification script (`validate_schema.py`) in its `scripts/` directory. When triggered by a SQL file audit, the agent executes the validation script, checking for reserved keyword collisions, column naming styles, and missing primary keys.

---

## Project Structure

The project directory contains multiple subprojects and configurations that support the agent runtime and skill tutorials:

```
Day-3/
├── .agents/                    # Workspace-scoped configurations
│   └── skills/                 # Copied skills ready for agent execution
├── Agent Skills_Day_3.pdf       # Core curriculum whitepaper
├── Intensive Vibe Coding...txt # Course schedule and context description
├── git_test/                   # Workspace directory for testing agent skills
│   ├── auth.py                 # File used for git commit testing
│   ├── bad_schema.sql          # Target SQL file for validation testing
│   ├── my_script.py            # Target script for license header insertion
│   ├── product.json            # Target JSON file for Pydantic conversion
│   └── product_model.py        # Output file generated by json-to-pydantic
├── title.md                    # Summary of Day 3 activities
├── Zephyr_Weather_Assistant/          # Main ADK project folder
│   ├── app/                    # Core agent codebase
│   │   ├── agent.py            # Defines the root agent and local python tools
│   │   ├── fast_api_app.py     # FastAPI application and route initialization
│   │   └── app_utils/          # Helper modules for services, A2A, and telemetry
│   ├── tests/                  # Testing suite (unit, integration, evaluation)
│   ├── .env                    # Local environment secrets (API Keys)
│   ├── GEMINI.md               # Developer instructions for Gemini CLI
│   └── pyproject.toml          # Project metadata and dependencies
└── README.md                   # This document
```

### File Responsibilities

| File | Type | Responsibility |
|------|------|---------------|
| [agent.py](./Zephyr_Weather_Assistant/app/agent.py) | Python File | Defines the root agent model parameters and binds local python tools. |
| [fast_api_app.py](./Zephyr_Weather_Assistant/app/fast_api_app.py) | Python File | Configures the FastAPI server, lifespan hooks, and feedback endpoints. |
| [a2a.py](./Zephyr_Weather_Assistant/app/app_utils/a2a.py) | Python File | Exposes A2A JSON-RPC routes and handles dynamic Agent Card generation. |
| [services.py](./Zephyr_Weather_Assistant/app/app_utils/services.py) | Python File | Manages process-wide registry for sessions and artifact storage services. |
| [telemetry.py](./Zephyr_Weather_Assistant/app/app_utils/telemetry.py) | Python File | Configures OpenTelemetry exporters, GCP links, and upload telemetry formats. |
| [typing.py](./Zephyr_Weather_Assistant/app/app_utils/typing.py) | Python File | Houses Pydantic schemas for feedback collection and metadata validation. |
| [bad_schema.sql](./git_test/bad_schema.sql) | SQL Script | Contains unnormalized SQL tables used to test the schema validator skill. |
| [product.json](./git_test/product.json) | JSON Data | Contains test JSON properties used to validate Pydantic class generation. |

---

## Getting Started

### Prerequisites
Before running the project, ensure your environment meets the following requirements:
* **Python:** Version `3.11` to `3.13` (download from [python.org](https://www.python.org/))
* **Astral uv:** Python package manager (install instructions at [astral.sh/uv](https://docs.astral.sh/uv/))
* **Google Agents CLI:** Install globally using: `uv tool install google-agents-cli`
* **Google Cloud SDK:** Required for Cloud Logging and Trace (install instructions at [cloud.google.com/sdk](https://cloud.google.com/sdk/docs/install))
* **Gemini API Key:** Required for LLM access. Generate a key via [Google AI Studio](https://aistudio.google.com/).

### Installation
Follow these steps to configure your local development environment:

```bash
# Step 1: Navigate to the Zephyr_Weather_Assistant directory
cd g:/Kaggle/Kaggle/D3-Agent Skills/Zephyr_Weather_Assistant

# Step 2: Initialize agents-cli configuration and download standard tools
uvx google-agents-cli setup

# Step 3: Install all required project dependencies
agents-cli install
```

### Configuration
Create a `.env` file in the `Zephyr_Weather_Assistant/` directory to store your environment variables:

| Variable | Required | Description | Where to Obtain |
|----------|----------|-------------|-----------------|
| `GEMINI_API_KEY` | Yes | API key used to authorize calls to Gemini Flash models | [Google AI Studio](https://aistudio.google.com/) |
| `LOGS_BUCKET_NAME` | No | Google Cloud Storage bucket name for uploading traces | GCP Console (e.g., `gs://my-agent-logs`) |
| `ALLOW_ORIGINS` | No | Comma-separated list of permitted CORS domains | Local configuration parameter |

Example `.env` configuration:
```env
# Zephyr_Weather_Assistant Environment Configuration
GEMINI_API_KEY=AIzaSyYourKeyHere_example_value
LOGS_BUCKET_NAME=your-gcs-bucket-name
ALLOW_ORIGINS=http://localhost:3000,http://localhost:8000
```

### Running the Project
To run the agent locally and interact with it, execute the following command:

```bash
agents-cli playground
```

Expected output:
```
INFO:     Started server process [12345]
INFO:     Waiting for application startup.
INFO:     [FastAPI] Mounting ADK Web App
INFO:     [FastAPI] Mounting A2A JSON-RPC routes under /a2a/app
INFO:     Application startup complete.
INFO:     Uvicorn running on http://127.0.0.1:8000 (Press CTRL+C to quit)
```

To run the agent-to-agent interface directly as a backend service:
```bash
uv run python app/fast_api_app.py
```

---

## Workflow

The execution workflow of the Zephyr_Weather_Assistant begins when a request is submitted via the CLI playground, the FastAPI REST endpoint, or an A2A JSON-RPC client. The FastAPI server handles the initial request, routes it through the `lifespan` context manager, and instantiates the `Runner`. This runner resolves the session state, loading the history of the conversation, and then passes the request payload directly to the ADK `root_agent` loop.

Once inside the loop, the Gemini Flash model processes the conversation state. It determines if it can respond immediately using its instruction set or if it needs to query its tools. If the model generates a tool call (e.g., calling `get_weather`), the runner intercepts the request, executes the corresponding Python function locally, and returns the output to the model. Once the model has all the necessary information, it generates the final natural language answer. Finally, the telemetry system records the execution latency and log metadata, saving session artifacts before returning the output to the client.

```
       START (User submits query)
         │
         ▼
  FastAPI server parses request 
  & loads active session state
         │
         ▼
  Root Agent (Gemini Flash) receives 
  the conversation history
         │
  ┌──────┴──────┐
  │  Agent Loop │◀─────────────────────────────────────┐
  │  Evaluation │                                      │
  └──────┬──────┘                                      │
         │                                             │
         ├───[Tool Call: get_weather]────────▶ Execute get_weather(query)
         │                                             │
         ├───[Tool Call: get_current_time]───▶ Execute get_current_time(query)
         │                                             │
         └───[Final Response generated]                │
                       │                               │
                       ▼                               │
              Format response text                     │
                       │                               │
                       ▼                               │
             Log traces, update state                  │
             & export telemetry                        │
                       │                               │
                       ▼                               │
             Response sent to client                   │
                       │                               │
                       ▼                               │
                      END                              │
```

---

## Implementation Details

### 1. Root Agent and Local Tools
The agent uses a ReAct pattern defined in `app/agent.py`. By wrapping local python functions, the agent performs tasks that require real-time or system-level data. The tools are defined as standard python functions with docstrings. The ADK parses these docstrings to generate schemas that the Gemini model uses to invoke the tools.

```python
# Extracted from app/agent.py — root_agent definition and tools
def get_weather(query: str) -> str:
    """Simulates a web search. Use it get information on weather.

    Args:
        query: A string containing the location to get weather information for.

    Returns:
        A string with the simulated weather information for the queried location.
    """
    if "sf" in query.lower() or "san francisco" in query.lower():
        return "It's 60 degrees and foggy."
    return "It's 90 degrees and sunny."
```

### 2. FastAPI and Service Registry
The FastAPI application configured in `app/fast_api_app.py` runs the agent server. It uses an async context manager lifespan to register process-wide services. By binding these services under `shared://` schemas, the application ensures that sessions and artifacts are accessible across both REST and A2A interfaces.

```python
# Extracted from app/fast_api_app.py — lifespan context manager
@contextlib.asynccontextmanager
async def lifespan(app: FastAPI) -> AsyncIterator[None]:
    from app.agent import app as adk_app
    from app.agent import root_agent

    runner = Runner(
        app=adk_app,
        session_service=services.get_session_service(),
        artifact_service=services.get_artifact_service(),
        auto_create_session=True,
    )
    app.state.runner = runner
```

### 3. A2A Route Integration
Dynamic A2A routing is configured in `app/app_utils/a2a.py`. This module builds an Agent Card from the agent metadata and mounts it on the FastAPI application, allowing other agents in a distributed network to discover its capabilities and communicate with it using JSON-RPC.

```python
# Extracted from app/app_utils/a2a.py — attach_a2a_routes
async def attach_a2a_routes(
    app: FastAPI,
    *,
    agent: BaseAgent,
    runner: Runner,
    task_store: TaskStore,
    rpc_path: str,
    capabilities: AgentCapabilities | None = None,
    agent_version: str | None = None,
    app_url: str | None = None,
) -> None:
    resolved_app_url = app_url or os.getenv("APP_URL", "http://0.0.0.0:8000")
    resolved_agent_version = agent_version or os.getenv("AGENT_VERSION", "0.1.0")
    resolved_capabilities = capabilities or _default_capabilities()
```

### 4. Telemetry and Privacy Filters
Telemetry is set up in `app/app_utils/telemetry.py`. When a logs bucket is configured, it forces OpenTelemetry capture to metadata-only (`NO_CONTENT`). This ensures that no sensitive user inputs or model responses are stored in public logs, while still capturing latency metrics.

```python
# Extracted from app/app_utils/telemetry.py — setup_telemetry
def setup_telemetry() -> str | None:
    """Configure GenAI prompt/response logging via OpenTelemetry."""
    # Keep full prompts/responses out of trace span attributes (use GenAI logging instead).
    os.environ.setdefault("ADK_CAPTURE_MESSAGE_CONTENT_IN_SPANS", "false")

    bucket = os.environ.get("LOGS_BUCKET_NAME")
    capture_content = os.environ.get(
        "OTEL_INSTRUMENTATION_GENAI_CAPTURE_MESSAGE_CONTENT", "false"
    )
```

---

## Code Walkthrough

This walkthrough traces the execution flow of the agent from the entry point to the final output response:

1. **Server Initialization** — `fast_api_app.py:lifespan`
   The FastAPI server starts, calling the `lifespan` context manager. This initializes the process-wide session and artifact services via [services.py](./Zephyr_Weather_Assistant/app/app_utils/services.py). It instantiates the ADK `Runner` and registers the A2A endpoints by calling `attach_a2a_routes`.

2. **A2A Handoff and RPC Catching** — `a2a.py:attach_a2a_routes`
   An external agent queries the `/a2a/app` route, initiating a JSON-RPC request. The `DefaultRequestHandler` catches this request, extracts the transaction context, and forwards the payload to the `A2aAgentExecutor` wrapping the runner instance.

3. **Session Retrieval and Execution** — `fast_api_app.py:lifespan`
   The runner starts the agent execution loop. It checks the request headers to see if a session ID is provided. If found, it loads the history from the `VertexAiSessionService` or `InMemorySessionService`; otherwise, it initializes a new session.

4. **Model Inference & Tool Decision** — `agent.py:root_agent`
   The conversation context is sent to the Gemini Flash model. The model analyzes the input and determines that a tool call is required to retrieve the weather or current time. It generates a structured tool call block instead of returning a text response.

5. **Tool Execution and Response Compiling** — `agent.py:get_weather` or `get_current_time`
   The runner catches the tool call, executes the corresponding python function, and appends the result to the conversation history. The model is invoked again with the updated history and generates the final natural language response.

6. **Telemetry Logging and Response Dispatch** — `telemetry.py:setup_telemetry`
   The runner writes the session update back to the database. The OpenTelemetry hook exports trace metrics, latency stats, and metadata to Cloud Logging. The finalized text is then sent back to the client via HTTP.

---

## API Reference

The FastAPI application exposes the following endpoints:

#### `POST /feedback`
**Description:** Receives and logs user feedback for active agent conversations.
**Request Body:**
```json
{
  "score": "number — The rating score, typically 1-5 or 1-10",
  "text": "string — Optional comments or details about the interaction",
  "log_type": "string — Defaults to 'feedback'",
  "service_name": "string — Defaults to 'Zephyr_Weather_Assistant'",
  "user_id": "string — Unique identifier for the user",
  "session_id": "string — Unique identifier for the active conversation session"
}
```
**Response:**
```json
{
  "status": "success"
}
```
**Example:**
```bash
curl -X POST http://localhost:8000/feedback \
  -H "Content-Type: application/json" \
  -d '{"score": 5, "text": "Correct timezone returned", "user_id": "usr_123", "session_id": "sess_456"}'
```

#### `GET /a2a/app/.well-known/agent-card`
**Description:** Returns the agent card metadata, declaring capabilities, supported inputs, and RPC endpoints.
**Response:**
```json
{
  "schema_version": "0.1.0",
  "name": "Zephyr_Weather_Assistant",
  "version": "0.1.0",
  "description": "API for interacting with the Agent Zephyr_Weather_Assistant",
  "capabilities": {
    "streaming": true,
    "extensions": [
      {
        "uri": "https://google.github.io/adk-docs/a2a/a2a-extension/",
        "description": "Ability to use the new agent executor implementation"
      }
    ]
  },
  "rpc_url": "http://0.0.0.0:8000/a2a/app"
}
```

---

## Developer Story

### Who We Are
We are a team of AI systems engineers, researchers, and participants in the Kaggle Day 3 curriculum. Our work focus is on developing robust architectures for autonomous agents, implementing standardized telemetry interfaces, and optimizing model token footprints in production environments.

### Challenges Faced
One of the primary technical challenges we faced was configuring a reliable telemetry pipeline. Initially, enabling OpenTelemetry with Cloud Logging resulted in duplicate logs and sensitive prompt details leaking into our trace payloads. We resolved this in [telemetry.py](./Nimbus_Weather_Assistant/app/app_utils/telemetry.py) by setting `OTEL_INSTRUMENTATION_GENAI_CAPTURE_MESSAGE_CONTENT` to `NO_CONTENT`. This allowed us to record latencies and API metadata while keeping raw model inputs and outputs out of our public traces.

Another challenge was managing local session storage across different serving paths. Since A2A routes are handled by a separate request processor, their session states were initially isolated from the standard FastAPI routes. We solved this by using a centralized service registry in [services.py](./Nimbus_Weather_Assistant/app/app_utils/services.py). By mapping services to `shared://` URIs, both surfaces now share a single session and artifact manager, preventing state mismatch.

### How We Built It
We began by scaffolding the project using `agents-cli` to build our core backend files and directories. Once the initial structure was set, we implemented the tool methods in [agent.py](./Nimbus_Weather_Assistant/app/agent.py) and verified their functionality using the CLI playground. This iterative workflow allowed us to refine the agent's prompts and tool parameters in real time.

Next, we focused on testing modular skills. We imported the tutorial files from `antigravity-skills/` into our workspace `.agents/` folder and configured them to run against our target code files in `git_test/`. We observed how the agent used the database validator skill to identify structural issues in `bad_schema.sql`, and the Pydantic skill to convert `product.json` into a structured python model. This demonstrated the value of combining prompt-based skills with deterministic execution scripts.

### Key Learnings

**Learning 1: Bounded Token Budgets Prevent Context Rot**
We learned that loading too many instructions into the system prompt degrades model performance. Utilizing progressive disclosure to load skills dynamically keeps the context window clean, reducing token costs and improving overall agent reasoning.

**Learning 2: Trajectory Validation Catches Hidden Execution Errors**
Relying only on final output tests can hide execution errors. By verifying the tool execution path (using `EXACT` or `IN_ORDER` checks in the ADK eval framework), we can ensure the agent is taking the correct steps, which is critical for actions that have side effects.

**Learning 3: Distributed Skill Ownership Scales Development**
Durable agent systems distribute skill ownership to domain teams rather than bottlenecking changes through a central AI platform team. Having version-controlled skill directories makes it easier to update and test individual capabilities.

**Learning 4: Standard Protocols Enable Agent Interoperability**
Integrating protocols like A2A allows agents to communicate with each other regardless of their underlying model or framework. This standardizes how agents discover capabilities and exchange data via JSON-RPC.

**Learning 5: Multi-Tiered Governance Protects Production Systems**
Classifying skills into Read-Only, Draft-Only, and Action-Allowed tiers ensures that capabilities with side effects go through stricter security checks. This provides a clear audit trail for compliance and safety.

### Why We Built This
We built this project to demonstrate that reliable agents require systematic software engineering, not just prompt engineering. As organizations deploy AI assistants, they need standardized patterns for tool integration, state management, testing, and telemetry. This project serves as a reference implementation, showing how to build skilled agents that run safely in production environments.

---

## Scalability Considerations

### 1. Request Throughput & Uvicorn Tuning
The local SQLite or memory-based session service in `services.py` will experience resource contention under high concurrent loads. To scale the application, the session service should be configured to run against Google Cloud Vertex AI session services (`VertexAiSessionService`). In addition, the FastAPI application should be deployed behind an Nginx reverse proxy or a Cloud Load Balancer, using a production Uvicorn worker class to manage connections.

### 2. Session Persistence and Storage Growth
Using in-memory artifact storage (`InMemoryArtifactService`) will cause memory leakage over time. In production, developers should configure `LOGS_BUCKET_NAME` to point to a Google Cloud Storage bucket. This redirects file caching and conversation traces to GCS, utilizing lifecycle policies to archive or delete older session data.

### 3. Model Inference Latency Optimization
To optimize model response times, developers should implement streaming routes. The root agent in [agent.py](./Zephyr_Weather_Assistant/app/agent.py) and the A2A capabilities card support streaming, which allows responses to be sent to the client as they are generated. Setting explicit `HttpRetryOptions` prevents long timeout hangs when the Gemini API is under heavy load.

### 4. Bounded Context and Token Budget Policies
As conversations grow, the history can overflow the model's context window. To prevent this, developers should configure context compaction rules, summarizing older turns while preserving active tools and system instructions. In addition, the description fields in `SKILL.md` files should be kept short (under 1024 characters) to limit the metadata footprint.

### 5. API Cost Reduction via Local Tool Routing
To reduce model call costs, developers should shift logic from the model to local code. For example, validation checks (like verifying SQL syntax or file existence) should be handled by local python scripts before invoking the model, using the LLM only for tasks that require natural language reasoning.

### 6. Containerized Deployment and CI/CD Pipelines
To move the local server to a cloud environment, developers can use the generated `Dockerfile` to package the application. The deployment process can be automated using Google's `agents-cli deploy` and `agents-cli infra cicd` commands, which provision the required cloud infrastructure using Terraform.

---

## Testing

The project implements a testing structure that separates unit, integration, and evaluation suites:

```
tests/
├── unit/            # Validates isolated python methods (e.g., tools, services)
├── integration/     # Validates API routes and FastAPI lifespan executions
└── eval/            # Validates agent reasoning and tool trajectories
```

### Running Tests
To run the automated test suite, use the following commands:

```bash
# Run unit and integration tests
uv run pytest tests/unit tests/integration

# Run the evaluation suite to trace agent outputs
agents-cli eval generate

# Grade the generated agent traces
agents-cli eval grade
```

If no test cases are configured, developers can use the `agents-cli eval dataset synthesize` command to generate test scenarios, using the ADK framework to check that the agent invokes the correct tools in the correct order.

---

## Known Limitations

**Limitation: Mock Weather Data**
The `get_weather` function in [agent.py](./Zephyr_Weather_Assistant/app/agent.py) returns simulated weather values instead of calling a live API.
Workaround: Update the tool function to call a weather API (e.g., OpenWeatherMap), using a secure environment variable for the API key.

**Limitation: Memory Session Storage**
By default, the application runs with an `InMemorySessionService`, meaning session history is lost when the server restarts.
Workaround: Set the `SESSION_SERVICE_URI` environment variable to a database storage URI, or deploy the app to GCP to enable the Vertex AI Session Service.

**Limitation: No Request Authentication**
The FastAPI application does not implement authentication, exposing the feedback and A2A endpoints to unauthorized requests.
Workaround: Implement OAuth2 or API key validation middleware in `fast_api_app.py` to secure the endpoints.

**Limitation: Manual Skill Registration**
Adding a skill to the agent requires copying the skill folder to the `.agents/skills/` directory and restarting the server.
Workaround: Implement a dynamic file watcher in the workspace or use a service like `skillport` to auto-reload the skills.

---

## Future Roadmap

The roadmap focuses on improving agent autonomy, testing, and deployment options:

| Phase | Feature | Description | Priority |
|-------|---------|-------------|----------|
| v1.1  | Live API Integration | Replace the mock weather tool with a live API call to OpenWeatherMap. | High |
| v1.1  | Persistent Session Store | Configure SQL session persistence to preserve conversation history. | High |
| v1.2  | JWT Request Security | Add JWT validation middleware to secure the REST and A2A endpoints. | Medium |
| v1.2  | Automated Skill Reload | Implement a file system watcher to auto-reload skills without restarts. | Medium |
| v1.3  | Streaming A2A routes | Enable token-by-token streaming over the A2A JSON-RPC interface. | Medium |
| v2.0  | Distributed Multi-Agent | Deploy a cluster of agents that coordinate using the A2A protocol. | Low |
| v2.0  | Autonomous Skill Tuning | Use evaluation metrics to automatically optimize skill prompts. | Low |
| v2.0  | Cloud Telemetry Dashboard | Set up a Cloud Monitoring dashboard to track agent metrics and traces. | Low |

---

## FAQs

**Q: What is the main difference between an Agent Skill and an MCP Server?**
A: Model Context Protocol (MCP) servers provide the agent with access to external databases and APIs. An Agent Skill is a structured directory that teaches the agent how to execute a specific workflow, using prompt instructions and local helper scripts to guide its decisions.

**Q: How does the progressive disclosure of skills save tokens?**
A: Instead of loading all skill instructions into the system prompt, the agent only loads skill metadata (name and description) at startup. The full skill instructions and assets are loaded into context only when the user's query triggers that specific skill.

**Q: What should I write in the `description` field of a `SKILL.md` file?**
A: The description acts as the routing algorithm. It should clearly state what the skill does, when to use it, and when not to use it. This helps the agent select the correct skill and prevents over-triggering.

**Q: How do I test if my new skill is working without breaking existing features?**
A: Run `agents-cli eval generate` and `agents-cli eval grade` to test your skill against a dataset of positive and negative cases. This checks that the skill triggers correctly and does not cause regressions in the existing skill library.

**Q: Can I use these skills with other agent frameworks?**
A: Yes. The skills are packaged as folders containing standard markdown and python files, following the open standard at `agentskills.io`. This makes them portable across any framework or IDE that supports the standard.

**Q: What does the `NO_CONTENT` telemetry mode do?**
A: Setting the telemetry mode to `NO_CONTENT` prevents user inputs and model responses from being logged in traces. This allows you to track latencies and execution paths without exposing sensitive information.

**Q: How do I deploy this agent to Google Cloud Platform?**
A: Set your target GCP project using `gcloud config set project <project-id>` and run `agents-cli deploy`. This packages the application and deploys it to your GCP environment.

**Q: What is the purpose of the `git_test` directory in this workspace?**
A: The `git_test` folder provides a test environment to validate skills like `license-header-adder` and `database-schema-validator` against real files (such as SQL scripts and python code) before deployment.

---

## Contributing

We welcome contributions to this repository. Please follow these guidelines:

1. **Fork & Clone:** Fork the repository and clone it to your local environment.
2. **Branching:** Create a branch for your changes using the prefix `feature/`, `fix/`, or `docs/` (e.g., `feature/live-weather-api`).
3. **Commit Messages:** Format your commit messages according to the Conventional Commits specification (e.g., `feat: integrate OpenWeather API`).
4. **Code Style:** Ensure your Python code complies with PEP8 guidelines and passes ruff lint checks by running `agents-cli lint`.
5. **Testing:** Run all unit and integration tests using `uv run pytest` before submitting a pull request.

---

## License

This project is licensed under the Apache License, Version 2.0. You may obtain a copy of the License at [apache.org/licenses/LICENSE-2.0](http://www.apache.org/licenses/LICENSE-2.0).

---

## Acknowledgements

* **Google and Kaggle** for hosting the 5-Day Intensive course and providing the agent SDK templates.
* **Tanvi Singhal, Gabriela Hernandez Larios, Debanshu Dus, Lavi Nigam, and Smitha Kolan** for authoring the course materials.
* **Shubham Saboo and Michael Lanning** for curating, editing, and designing the course contents.
* **The Open Source Community** for maintaining tools like Astral `uv`, `FastAPI`, `pytest`, and `ruff` which power our development environment.
