# Phase 3 — System and API

The original Phase 3 application source is preserved in the root-level project archives. This folder is an index and run guide, not a substitute implementation: the original backend, frontend, database, and model-loading code have not yet been extracted and verified file-by-file in this directory.

## Reported system surface
- FastAPI web application
- `GET /` website
- `GET /health` model health
- `POST /api/v1/translate` translation endpoint
- `POST /api/v1/feedback` SQLite feedback capture

These endpoints and successful HTTP smoke tests are reported in the final project documentation. An HTTP 200 response alone does not establish translation quality.

## Model integration caveat
The final documentation says the deployed inference path uses a source-prefix convention of the form `<2source_language> to <2target_language>: source sentence`, with target labels tokenized as plain target text. Inspect the original Phase 3 source before changing model input formatting.

NLLB-200 has no dedicated Viracnon language code. The project used `bcl_Latn` as a Central Bikol proxy; disclose this limitation.

## Run instructions
Extract the original Phase 3 project folder from the root-level source package and follow its included README and dependency files. Do not infer the exact startup command or environment variables from this index alone. The LoRA adapter and tokenizer remain external large artifacts in the project Google Drive folder.

## Status
Original source extraction and clean-environment verification are still pending. No reconstructed placeholder implementation is presented here as the deployed application.
