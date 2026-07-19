# Credit Card Rewards Optimization Agent (Capstone)

A RAG + LangGraph agent that recommends which credit card to use for a
transaction, grounded in retrieved card terms rather than memory. Built to
match the capstone spec's Stage 1 + Stage 2 scope (RAG, structured reward
rules, calculator tool, memory, multi-turn clarification, human approval for
point transfers, and basic guardrails/monitoring).

Uses the **OpenAI API** (chat + embeddings).


| Spec item | This implementation |
|---|---|
**SQLite** (structured tables) + **Chroma** (vector store) — same roles, zero infra to install for a local demo.
| PDF ingestion | `rag/ingest_docs.py` reads `.txt` **and** `.pdf` from `data/raw_docs. Three sample synthetic card-rule docs are included as `.txt` so the demo runs out of the box. |
| Structured reward rules table | `database/seed_data.py` seeds `reward_rules` / `transfer_partners`. |
| Calculator tool | `tools/calculator.py` |
| Retriever tool | `tools/retriever.py` (hybrid: vector chunks + structured SQL lookup) |
| Rule validator tool | `tools/rule_validator.py` (anti-hallucination gate) |
| Transfer calculator tool | `tools/transfer_calculator.py` |
| LangGraph workflow (10 nodes from spec) | `agents/graph.py` + `agents/nodes.py` |
| Human approval for transfers | `human_approval_node` — halts the graph and asks for "confirm" before computing a transfer route |
| Guardrails | `guardrail_node` — flags missing evidence, unmentioned caps, exclusions, missing approval |
| Streamlit UI | `app/streamlit_app.py` |
``



## Folder structure
credit-card-rewards-agent/
  app/streamlit_app.py
  backend/main.py
  agents/          graph.py nodes.py state.py prompts.py
  tools/           calculator.py retriever.py rule_validator.py transfer_calculator.py
  rag/             ingest_docs.py chunk_documents.py
  database/        models.py db.py seed_data.py
  data/raw_docs/   sample card documents
  tests/
``Set up VS Code`
(base) PS C:\IITM AGENTIC AI WORKFLOW\CAPSTON PROJECT\credit-card-rewards-agent> (Set-ExecutionPolicy -Scope Process -ExecutionPolicy RemoteSigned) ; (& "c:\IITM AGENTIC AI WORKFLOW\CAPSTON PROJECT\credit-card-rewards-agent\.venv\Scripts\Activate.ps1")
\CAPSTON PROJECT\credit-card-rewards-agent> pip install -r requirements.txt                                                                                                                      
\CAPSTON PROJECT\credit-card-rewards-agent> python -c "from dotenv import load_dotenv; load_dotenv(); import os; print(os.getenv('OPENAI_API_KEY')[-8:])"                                        
KxvBSJIA              
\CAPSTON PROJECT\credit-card-rewards-agent> python -c "from dotenv import load_dotenv; load_dotenv(); import os; from openai import OpenAI; client=OpenAI(api_key=os.getenv('OPENAI_API_KEY')); print(client.models.list())"

\CAPSTON PROJECT\credit-card-rewards-agent> streamlit run app\streamlit_app.py                                
