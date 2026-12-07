# BikolBridge

Low-resource machine-translation project for English, Viracnon, and Viganon.

## Repository layout

- `PHASE1_CORPUS/` — corpus handling notes and conservative cleaning/splitting utility.
- `PHASE2_MODEL_TRAINING/` — model-training setup, artifact notes, and reproducibility caveats.
- `PHASE3_SYSTEM/` — original FastAPI backend, translator web interface, dependency list, environment example, and run documentation.
- `PHASE4_EVALUATION/` — evaluation evidence summary and limitations.
- `docs/` — repository completeness and provenance notes.

## Existing project packages

The following original packages are preserved at the repository root:
- [BIKOLBRIDGE_SOURCE_CODE.zip](BIKOLBRIDGE_SOURCE_CODE.zip)
- [BIKOLBRIDGE_GITHUB_UPLOAD.zip](BIKOLBRIDGE_GITHUB_UPLOAD.zip)
- [BIKOLBRIDGE_FINAL_SUBMISSION-20261206T111413Z-1-001.zip](BIKOLBRIDGE_FINAL_SUBMISSION-20261206T111413Z-1-001.zip)

These archives preserve the original packaged corpus workbook, notebooks, documentation, and application materials. The Phase 2 Viracnon→English notebook and the evaluation evidence summary are also available as individual files in their phase folders. The archived Phase 3 app package has been extracted into `PHASE3_SYSTEM/`. Its provenance and a discrepancy between the archived inference code and the December 6 deployment description are documented in that folder; it is not yet confirmed as byte-for-byte identical to the final deployed app.

## Recorded project configuration

- Base model: `facebook/nllb-200-distilled-600M`
- Fine-tuning: LoRA / PEFT
- Corpus: 1,000 aligned English–Viracnon–Viganon triples; recorded split 700 train, 150 validation, 150 test.
- Evaluation evidence summary: 900 direction-level records and reported overall exact-match accuracy of 88.67%.

These are project-reported figures, not a claim that every metric or direction has been independently reproduced in this repository. Consult the packaged evaluation evidence and final documentation for metric coverage and qualifications.

## Language-code limitation

NLLB-200 has no dedicated Viracnon language token. The Phase 2 notebook and Phase 3 prototype use `bcl_Latn` (Central Bikol) as a proxy. The system must therefore be described as a Viracnon-oriented prototype using a proxy language code, not as native NLLB Viracnon support.

## Running the Phase 3 prototype

See [PHASE3_SYSTEM/README.md](PHASE3_SYSTEM/README.md). The API can start for interface testing without a LoRA adapter, but translation endpoints return an unavailable response when the model has not loaded. Set `ADAPTER_PATH` to the trained adapter directory before conducting model inference.

## Model artifacts and reproducibility

Large LoRA adapter weights and checkpoints are not committed to ordinary Git history. They remain in the project’s external storage. A clean clone is not sufficient for trained-model inference or complete training reproduction until the adapter, exact dataset version, training environment, and required original scripts are supplied and verified.

## Known submission gaps

See [docs/REPOSITORY_COMPLETENESS.md](docs/REPOSITORY_COMPLETENESS.md). The original archives remain the authoritative packaged source for binary files and original notebook materials; the phase folders provide an organized guide and source-level entry points. Do not represent this repository as a fully reproducible end-to-end training release until the noted artifacts are unpacked and checked.
