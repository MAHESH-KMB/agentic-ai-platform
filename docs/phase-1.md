# Phase 1: orchestration scaffold

Run `pip install -r requirements.txt` and `uvicorn app.main:app --reload` from the repository root. Open `/docs` for the API interface. POST `/run` with `{"request":"Prepare a data report"}`.

The current router is deterministic and the specialist nodes return task plans, not actual research or analytics. LLM integration, tool execution, evaluation and tests remain future work. No secrets are required for this scaffold.
