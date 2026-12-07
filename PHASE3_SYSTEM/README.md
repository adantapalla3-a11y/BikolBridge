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

## Source provenance and verification status

The files in this folder were extracted/reconstructed from the archived `Phase3_Viracnon_English_App.zip` package and committed individually. They are not yet verified as byte-for-byte identical to the final deployed Colab application.

**Important integration discrepancy found during repository review (December 7, 2026):**
- The archived `app.py` tokenizes the raw source text and uses NLLB's `forced_bos_token_id` target-language token.
- The December 6 final documentation states that the deployed backend uses a source prefix in the form `<2source_language> to <2target_language>: source sentence`, with target labels tokenized as plain target text.
- The available Phase 2 notebook is specifically Viracnon → English, while the archived API accepts both Viracnon and English language tags. The notebook alone does not verify a trained reverse-direction adapter or the full six-direction deployment.
- The archived interface currently exposes English and Viracnon only; Viganon is not implemented in this extracted UI.

Do not treat the archived API code as the final deployed inference implementation until it is reconciled against the actual deployed `app.py`, tokenizer, adapter, and a clean-environment test. Do not claim all six directions are implemented by this source snapshot.

## Current verification boundary

Repository presence and Python syntax can be checked independently, but a successful model/API test still requires the exact trained adapter and tokenizer artifacts. The historical smoke-test result in the final report is evidence of the earlier running deployment, not a fresh test of this GitHub checkout.
