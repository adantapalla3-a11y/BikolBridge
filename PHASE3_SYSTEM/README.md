# Phase 3 – Viracnon to English Translation App

## Project files
- `app.py` – FastAPI backend, NLLB + PEFT adapter integration, SQLite feedback API.
- `templates/index.html` – browser interface with language dropdowns, translate, copy, and report buttons.
- `requirements.txt` – Python dependencies.
- `.env.example` – model and adapter path configuration.

## Prepare the LoRA adapter
Copy the adapter directory saved at the end of Phase 2 into this project as `adapter/`. It should contain PEFT adapter files such as `adapter_config.json` and `adapter_model.safetensors`. Otherwise set `ADAPTER_PATH` to the actual directory.

## Install and run
Python 3.10 or 3.11 is recommended.

```bash
python -m venv .venv
# Windows: .venv\\Scripts\\activate
# macOS/Linux: source .venv/bin/activate
pip install -r requirements.txt
uvicorn app:app --reload
```

Open `http://127.0.0.1:8000`. API docs: `/docs`; health check: `/health`.

## API
- `GET /` – translator web interface.
- `GET /health` – model load and adapter status.
- `POST /api/v1/translate` – translation request.
- `POST /api/v1/feedback` – save translation feedback to SQLite.
- `GET /api/v1/feedback/count` – feedback count.

The response confidence is an approximate selected-token probability, not a calibrated measure of translation correctness.

## Research limitation
NLLB-200 has no dedicated Viracnon language code. This implementation uses `bcl_Latn` (Central Bikol) as a proxy, matching the Phase 2 notebook. Do not describe this as native NLLB Viracnon support.

## Final checks
- Confirm `/health` reports `adapter_loaded: true`.
- Test translations with held-out Viracnon examples.
- Confirm feedback reports are written to SQLite.
- Do not report placeholder values as experimental results.
