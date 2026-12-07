# BikolBridge

Low-resource machine-translation research prototype for English, Viracnon, and Viganon.

## Project phases

- [Phase 1 — Corpus preparation](PHASE1_CORPUS/README.md): 1,000 aligned triples, split 700/150/150, cleaning utility, and corpus provenance.
- [Phase 2 — Model training](PHASE2_MODEL_TRAINING/README.md): NLLB-200 + PEFT/LoRA training history, six-direction data expansion, checkpoint recovery status, and reproducibility limits.
- [Phase 3 — Translation prototype](PHASE3_SYSTEM/README.md): FastAPI application, browser interface, API routes, and adapter-loading notes.
- [Phase 4 — Evaluation](PHASE4_EVALUATION/README.md): reported direction-level exact-match results, metric coverage, human-review scope, and evidence gaps.
- [Repository completeness audit](docs/REPOSITORY_COMPLETENESS.md): what is present, what is verified, and what remains outstanding.

## Recorded corpus and evaluation
- Original corpus: 1,000 aligned English–Viracnon–Viganon triples.
- Recorded split: 700 train, 150 validation, 150 test.
- Six-direction expansion: 4,200 train, 900 validation, 900 test direction pairs.
- Packaged Phase 4 summary: 900 direction-level evaluation records, 798 exact matches (88.67%).

These figures are reported project evidence. Raw prediction-level outputs and all calculation scripts are not currently present in the repository, so the summary cannot be independently reproduced from this checkout alone. The original corpus workbook and supporting materials remain in the root ZIP archives.

## Model and language-code limitations
- Base model: `facebook/nllb-200-distilled-600M`.
- Adaptation: PEFT / LoRA.
- NLLB-200 does not provide dedicated native Viracnon or Viganon language codes. The historical workflow uses `bcl_Latn` (Central Bikol) as a proxy in parts of the project. This must be disclosed and must not be described as native NLLB support.

## Model artifact and recovery status
The checkpoint-1500 adapter was copied to a recovery directory with matching checksum. A tokenizer/base-embedding size mismatch was resolved by resizing embeddings before PEFT loading. However, PEFT emitted an unexpected adapter-key warning for the LM-head trainable-token delta. That weight's restoration is not fully verified.

A later continuation run reported 3,750 additional steps, but the expected final adapter weights were not found in the continuation output folder. Do not claim that a verified 5,250-step final adapter is available. Large weights are intentionally not committed to ordinary Git history.

## Run the Phase 3 prototype
See [PHASE3_SYSTEM/README.md](PHASE3_SYSTEM/README.md). A clean clone requires a compatible adapter directory and matching tokenizer for trained-model inference. The checked-in application snapshot currently exposes Viracnon↔English only; it does not establish a complete six-direction deployment.

## Preserved source packages
- `BIKOLBRIDGE_SOURCE_CODE.zip`
- `BIKOLBRIDGE_GITHUB_UPLOAD.zip`
- `BIKOLBRIDGE_FINAL_SUBMISSION-20261206T111413Z-1-001.zip`

These archives are preserved as supplied. Their presence does not independently verify that every artifact is current, complete, or reproducible.

## Submission status
This repository is organized by project phase, but it is not yet a fully reproducible end-to-end release. See the [completeness audit](docs/REPOSITORY_COMPLETENESS.md) for the outstanding corpus, training, adapter, application, and evaluation evidence.