# Phase 3 — BikolBridge Translation Prototype

## Project files
- `app.py` — FastAPI backend, NLLB + PEFT adapter integration, SQLite feedback API.
- `templates/index.html` — browser interface.
- `requirements.txt` — Python dependencies.
- `.env.example` — model and adapter path configuration.

## Configure the model
Place the adapter directory at `./adapter` or set `ADAPTER_PATH` to its actual location. The directory is expected to contain PEFT adapter files such as `adapter_config.json` and `adapter_model.safetensors`, plus the matching tokenizer files when custom tokens are used.

The application loads the adapter tokenizer when present and resizes the base model's token embeddings to match the tokenizer before calling PEFT. This is required when the adapter refers to added token IDs.

Example environment:

```env
BASE_MODEL=facebook/nllb-200-distilled-600M
ADAPTER_PATH=./adapter
DB_PATH=./feedback.db
```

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
- `GET /` — translator web interface.
- `GET /health` — model load and adapter status, including any adapter-load warning.
- `POST /api/v1/translate` — translation request.
- `POST /api/v1/feedback` — save translation feedback to SQLite.
- `GET /api/v1/feedback/count` — feedback count.

Translation requests accept `bcl_Latn` and `eng_Latn` only in this archived prototype. The extracted UI exposes English and Viracnon, not Viganon. This source snapshot therefore does NOT establish that the GitHub application implements all six translation directions.

## Verification boundary
The recovered checkpoint-1500 adapter passed a basic PEFT load test after embedding resize. The load emitted an unexpected adapter-key warning for `lm_head.token_adapter.trainable_tokens_delta`. Although trainable-token modules were detected, correct restoration of that LM-head weight has not been independently verified. Do not mark this model as fully deployment-validated based on the load test alone.

The continuation run reported 3,750 further steps, but its expected final adapter weights were not found in the output folder. The recovered checkpoint-1500 copy is not the final 5,250-step adapter.

A successful clean-environment model/API test requires the exact intended adapter and tokenizer. Test `/health`, both translation directions supported by this prototype, and feedback persistence before deployment claims.

## Latest live verification (December 7, 2026)
The project workflow reports Phase 3 implementation complete. A Colab-hosted runtime test returned HTTP 200 for `/`, `/docs`, `/openapi.json`, `/health`, six source-target API smoke-test requests, and feedback submission. The test feedback record (ID 3) was confirmed in SQLite. The browser rendered all three language selectors. A live English→Viracnon test returned `Kasuarin nangyayari an eleksyon?` for `When does the election happen?`; CPU latency was approximately 38.2 seconds. A Viganon-target test returned Viracnon wording instead of the expected Viganon wording, so successful HTTP responses must not be interpreted as six-direction linguistic correctness. Copy Translation and Submit Feedback browser interactions remain unverified. See [the live verification report](../docs/LIVE_SYSTEM_VERIFICATION_2026-12-07.md).

## Research limitations
NLLB-200 has no dedicated Viracnon language code. The historical prototype uses `bcl_Latn` (Central Bikol) as a proxy. Do not describe this as native NLLB Viracnon support. Returned confidence is an approximate selected-token score, not a calibrated probability of correctness.

## Source provenance
This source tree was extracted/reconstructed from an archived Phase 3 package. It has not been confirmed byte-for-byte identical to the final deployed Colab application. The historical Phase 2 notebook is a Viracnon→English workflow and does not independently validate a six-direction deployment.