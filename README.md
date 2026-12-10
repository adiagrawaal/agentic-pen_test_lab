# Agentic Penetration Testing Lab

An educational, container-based project exploring **LLM-powered security workflows**: agent foundations, RAG, tool use, LangGraph orchestration, reusable agent skills, governance, human approval, audit logging, and report generation.

> **Scope:** This is a learning and experimentation lab, not a production penetration-testing platform. Some modules make real HTTP requests to the configured local lab services. Run them only against systems you own or are explicitly authorised to test.

## What is in the lab?

| Area | What it demonstrates |
|---|---|
| `00_foundations/` | Agent architecture, cognitive-loop concepts, and a small traditional/agentic RAG comparison using an in-code knowledge base and keyword retrieval. |
| `01_cobalt_flow/` | A Scout/Breacher workflow experiment. Scout uses the configured lab tools; the Breacher simulation includes a real local SQL-injection check, while persistence and post-exploitation actions are printed as simulations only. |
| `02_langgraph_agent/` | Stateful LangGraph nodes for reconnaissance, enumeration, vulnerability assessment, exploitation, and reporting. Treat this workflow as experimental and review its routing before use. |
| `03_agent_skills/` | Skill files for planning reconnaissance, scanning, and gaining access, selected and injected into an LLM workflow. |
| `04_target_app/` | The local Flask target application used by the lab. |
| `05_reporting/` | An LLM-assisted Markdown report-generation demonstration. The current generator uses sample findings in the script; it is not yet wired to every live workflow result. |
| `06_hitl_governance/` | Scope-validation demonstration, audit logging, and a LangGraph checkpoint that pauses before exploitation for an operator decision. |
| `labs/`, `experiments/` | Guided learning exercises and exploratory experiment artefacts. |
| `gui/`, `lab_gui.py` | GUI-oriented interfaces for selected demonstrations. |

## Architecture at a glance

```text
User objective
     |
     v
LLM + LangChain tools
     |
     v
Agent workflow / LangGraph state
     |
     +--> Reconnaissance and web enumeration
     |
     +--> Assessment against local lab targets
     |
     +--> Human approval checkpoint (HITL demo)
     |
     v
Audit events and investigation/report output
```

## Technology

- Python 3.10+
- LangChain and LangGraph
- Groq LLM API by default (provider adapters are defined in `shared/llm_client.py`)
- Docker Compose
- Flask, WebGoat, and DVWA as local practice targets
- pytest for scope-guard regression tests

## Setup

### 1. Clone and create a virtual environment

```bash
git clone https://github.com/adiagrawaal/agentic-pen_test_lab.git
cd agentic-pen_test_lab

python3 -m venv .venv
source .venv/bin/activate
python -m pip install --upgrade pip
pip install -r requirements.txt
```

On Windows PowerShell, activate with:

```powershell
.venv\Scripts\Activate.ps1
```

### 2. Configure the LLM

```bash
cp .env.example .env
```

Add your own provider key to `.env`. The default configuration uses Groq:

```dotenv
LLM_PROVIDER=groq
LLM_MODEL=llama-3.3-70b-versatile
GROQ_API_KEY=replace_with_your_key

LAB_TARGET_URL=http://127.0.0.1:8080
LAB_TARGET_DOMAIN=127.0.0.1
WEBGOAT_URL=http://127.0.0.1:8081/WebGoat
WEBGOAT_IP=127.0.0.1
DVWA_URL=http://127.0.0.1:8082
DVWA_IP=127.0.0.1

MAX_ITERATIONS=15
LOG_LEVEL=INFO
AUDIT_LOG_FILE=audit.log
```

Do not commit `.env` or place API keys in source code. The example values point to the Docker services published on loopback. Keep those services local; do not expose intentionally vulnerable targets to a public network.

### 3. Start the local target services

```bash
docker compose up -d --build
docker compose ps
```

The Compose file binds the host ports to loopback:

| Lab service | Local URL |
|---|---|
| Flask lab target | http://127.0.0.1:8080 |
| WebGoat | http://127.0.0.1:8081 |
| DVWA | http://127.0.0.1:8082 |

Stop the services when finished:

```bash
docker compose down
```

### 4. Run selected demonstrations

```bash
# Agent architecture and cognitive-loop demonstrations
python 00_foundations/agent_arch.py

# Traditional RAG vs Agentic RAG demonstration
python 00_foundations/rag_demo.py

# Scope and governance demonstration
python hour3_governance.py

# Scope-guard regression tests
pytest -q
```

Other workflow entry points are available in the root scripts and subdirectories. Review the script and its target configuration before running any workflow that performs live requests.

## Scope and safety controls

The shared tool layer checks the **parsed hostname** against an explicit allowlist of configured lab hosts. The regression tests include hostname-suffix, URL-path, user-info, invalid-port, and unsupported-scheme cases that must be rejected.

This is a code-level guard, not a substitute for network isolation or written authorisation. Use disposable local targets, keep the Docker services bound to loopback, and do not point the tools at public IP addresses, third-party websites, institutional systems, or production services without explicit written permission.

The Breacher demo prints persistence, credential-scraping, database-dump, exfiltration, and log-cleanup commands as illustrative text; those printed commands are not executed by that simulation. Other modules can perform real HTTP-based checks against the configured lab endpoints.

## Repository hygiene

- Create your local environment in `.venv/`; virtual environments are not source code and are excluded from version control.
- Keep API keys and local configuration in `.env`.
- Generated reports and audit logs should be treated as local artefacts, not committed by default.
- Do not add real client data, credentials, or third-party assessment results to this educational repository.

## Current limitations

- This is a collection of demonstrations and experiments, not one fully integrated autonomous testing product.
- The RAG example uses a small hard-coded knowledge base and keyword overlap retrieval, not a production vector database.
- The report generator uses illustrative sample findings unless you connect it to a workflow output.
- LLM-generated decisions and summaries require human verification; they are not authoritative security findings.
- Workflow routing, tool outputs, and target assumptions should be tested in the local lab before each demonstration.

## Author

**Aditya Agrawal**  
M.Tech, Computer Engineering (Cyber Security)  
National Institute of Technology Kurukshetra, India

Research interests: Digital Forensics, DFIR, Cybersecurity, and the safe application of Agentic AI to security workflows.
