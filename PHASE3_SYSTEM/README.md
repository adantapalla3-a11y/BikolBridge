# Phase 3 — Translation Web Application

FastAPI backend, browser UI, and SQLite feedback endpoint. This implementation supports Viracnon ↔ English only. It uses `bcl_Latn` as a Central Bikol proxy tag because NLLB-200 has no dedicated Viracnon code.

## Setup
```bash
python -m venv .venv
# Windows: .venv\\Scripts\\activate
# macOS/Linux: source .venv/bin/activate
pip install -r requirements.txt
# Set ADAPTER_PATH to the trained PEFT adapter directory.
uvicorn app:app --reload
```
Open `http://127.0.0.1:8000`; health endpoint: `/health`; API docs: `/docs`.

The server can start without an adapter for interface testing, but `/health` will report `adapter_loaded: false`; translations must not be presented as fine-tuned model output in that state.
