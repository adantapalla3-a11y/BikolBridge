# BikolBridge Live System Verification — December 7, 2026

## Scope
This report records the latest runtime checks performed in the Colab-hosted Phase 3 application. It supplements the archived source snapshots in this repository; it does not claim that the current Colab files have been synchronized byte-for-byte into this GitHub repository.

## Runtime and health
- Colab-hosted FastAPI server responded to `GET /health` with HTTP 200.
- Health response: `{"status":"ok","model_loaded":true,"device":"cpu"}`.
- The browser interface loaded through the Colab port proxy.
- The runtime backend source was located at `Phase3_Viracnon_Viganon_App/backend/main.py` in Google Drive.
- Runtime configuration used the NLLB-200 distilled 600M base model and the checkpoint-1500 LoRA adapter.
- Adapter loading emitted an unexpected-key warning for `base_model.model.lm_head.token_adapter.trainable_tokens_delta`. Correct restoration of that particular weight remains unverified.

## API smoke tests
- Six source/target direction requests returned HTTP 200 with non-empty translation text.
- Feedback endpoint accepted a test record and returned HTTP 200 with feedback ID 3; the record was confirmed in SQLite.
- Website root, API documentation, OpenAPI JSON, and health routes returned HTTP 200.

HTTP success confirms endpoint operation, not translation correctness for every language direction.

## Browser test
- The translator page rendered with English, Viracnon, and Viganon selectors, text input, Translate, and translation-result area.
- A live English-to-Viracnon request for `When does the election happen?` returned `Kasuarin nangyayari an eleksyon?`.
- Reported latency was approximately 38.2 seconds on CPU.
- The UI displayed a confidence estimate of 0.9912. This score is not calibrated and must not be interpreted as a 99.12% probability of correctness.
- Copy Translation and Submit Feedback buttons have not yet both been verified through actual browser interaction.

## Known translation-quality issue
A live request with Viganon selected as the target returned Viracnon wording (`Kasuarin nangyayari an eleksyon?`) instead of the expected Viganon wording for the tested sentence (`Kaano nangyayari an eleksyon?`). This is consistent with the weaker Viganon-target results in the checkpoint-1500 evaluation. The issue is documented, not silently treated as a successful Viganon translation.

## Repository synchronization boundary
The current deployed Colab backend is named `backend/main.py`, while the tracked Phase 3 source snapshot in this repository is `PHASE3_SYSTEM/app.py` with `PHASE3_SYSTEM/templates/index.html`. The live test report is now committed, but the exact current Colab backend and frontend source files have not yet been copied into the tracked GitHub tree. Do not treat this documentation commit as a source-code synchronization.

## Current interpretation
The four project phases are reported complete in the project workflow. The checks above are final runtime verification and repository documentation updates. Remaining technical limitations are the Viganon-target output issue, slow CPU inference, unverified adapter token-delta restoration, and pending browser interaction checks for Copy and Submit Feedback.
