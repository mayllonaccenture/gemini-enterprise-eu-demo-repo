# Gemini Enterprise EU Sovereign Demo (VendorOps Guardian)

A complete, end-to-end reference architecture and live demonstration kit for **Gemini Enterprise**, **Google ADK (Agent Development Kit)**, **MCP (Model Context Protocol)**, and **Model Armor**, engineered with strict **EU Data Residency (`eu` / `europe-west1`)** and **Zero-Trust IAM** best practices.

## Repository Structure

```text
gemini-enterprise-eu-demo/
├── README.md                              # Project overview and quickstart
├── CHEATSHEET.md                          # Step-by-step live demo script & commands
├── .gitignore                             # Standard Python & environment ignores
├── docs/                                  # Grounding corpus for EU Data Store (Markdown)
│   ├── POL-FIN-2026-04-Vendor-Policy.md
│   └── approved_vendors.md
├── mcp-server/                            # FastMCP Streamable HTTP server for Cloud Run
│   ├── main.py
│   ├── requirements.txt
│   └── Dockerfile
├── agents/
│   ├── vendor_audit_adk/                  # Google ADK Python agent (europe-west1)
│   │   ├── __init__.py
│   │   ├── agent.py
│   │   └── requirements.txt
│   ├── vendor_guardian_adk/               # ADK orchestrator: MCP toolset + specialist + policy grounding
│   │   ├── agent.py, auth.py              # root agent; Cloud Run ID-token provider (cached, refreshed)
│   │   └── test_offline.py, test_runner.py  # offline pytest; live InMemoryRunner test
│   └── sanctions_guard_agent/             # Specialist A2A / ADK sub-agent (Cloud Shell Editor / Gemini Code Assist)
│       ├── __init__.py
│       ├── agent.py
│       └── test_runner.py
└── presentation/
    └── index.html                         # Interactive 90-min Executive & Technical Deck
```

## Architecture Highlights

1. **Strict EU Data Residency (`eu` / `europe-west1`)**:
   - Cloud Storage buckets, Gemini Enterprise Data Stores, Model Armor templates, Cloud Run MCP servers, and Vertex AI Agent Engine endpoints are pinned to European locations (`eu` multi-region and `europe-west1` Belgium).
2. **Zero-Trust Identity & Access Management (IAM)**:
   - Cloud Run services disable public unauthenticated access (`--no-allow-unauthenticated`) and validate native Google Cloud OIDC tokens issued to specific Service Accounts and Agent Identities (`principal://agents.global...`).
3. **Structured vs. Unstructured Separation**:
   - Policy documents (`.md`) are indexed into a Gemini Enterprise Unstructured Data Store with verifiable citations, while live transactional ERP states and FX conversions are queried deterministically via MCP tools.
4. **Defense-in-Depth Guardrails**:
   - Indirect prompt injection payloads embedded in external vendor memos are neutralized via system instructions and **Model Armor** prompt/response sanitization.

## Quickstart

1. Export your GCP project variables:
   ```bash
   export PROJECT_ID="your-gcp-project-id"
   export REGION="europe-west1"
   export MULTI_REGION="eu"
   ```
2. Follow the step-by-step instructions in [`CHEATSHEET.md`](./CHEATSHEET.md) to deploy the MCP server, upload the grounding docs to GCS, run the ADK agents in Cloud Shell, and present the interactive deck in `presentation/index.html`.
