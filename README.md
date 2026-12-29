# 🎓 CampusGuide AI
A college rulebook assistant: Streamlit, ChromaDB, pypdf, MCP and Groq.

## Setup (Windows PowerShell)
    python -m venv venv
    venv\Scripts\activate
    pip install -r requirements.txt
    copy .env.example .env      # then paste your Groq key into .env
    python -m pytest -q
    streamlit run app.py

The first upload downloads a small embedding model, so it needs internet.
Set your college's real criteria in `eligibility.json`.

## Structure
    app.py, ui.py, .streamlit/  UI and theme
    config.py, eligibility.json settings and criteria
    rag.py                      PDF chunking, storage, search
    eligibility.py              rule checks
    mcp_server/server.py        the two MCP tools
    mcp_client/groq_mcp_client.py  tool choice and grounded answers
    tests/, sample_docs/, docs/

## College data (Global Academy of Technology)
- `sample_docs/gat_academic_rules_summary.pdf` is a short summary of the official AY 2026-27 regulations.
- For official page numbers, upload the full PDF: https://gat.ac.in/documents/Academic%20Regulations%20AY%202026-27.pdf
- Placement criteria (CGPA 7, no backlogs) come from third-party college sites; 75% attendance is an assumption.
