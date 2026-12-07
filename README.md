# BikolBridge

BikolBridge is a low-resource machine-translation project for English, Viracnon, and Viganon.

## Repository contents

The repository currently includes these packaged archives:

- `BIKOLBRIDGE_SOURCE_CODE.zip`
- `BIKOLBRIDGE_GITHUB_UPLOAD.zip`
- `BIKOLBRIDGE_FINAL_SUBMISSION-20261206T111413Z-1-001.zip`

The source archive is preserved in the repository. The individual source files have **not yet been unpacked into browsable folders** on the default branch. This README does not claim that the unpacked source tree is already present.

## Project phases

| Phase | Description |
|---|---|
| Phase 1 | Aligned English–Viracnon–Viganon corpus and data preparation |
| Phase 2 | NLLB-200 distilled 600M model with LoRA fine-tuning |
| Phase 3 | FastAPI translation application and feedback endpoint |
| Phase 4 | Quantitative evaluation and error analysis |

## Model and evaluation notes

- Base model: `facebook/nllb-200-distilled-600M`
- Fine-tuning method: LoRA
- Reported training checkpoint: `checkpoint-1500`
- Evaluation summary: 900 direction-level records; reported overall exact-match accuracy 88.67%.

These are project-reported results; consult the evaluation evidence and documentation files for direction-level metrics and limitations.

## Important reproducibility note

The trained adapter weights are large and are not included in this repository's visible root listing. Do not assume that cloning this repository alone is sufficient to run inference or reproduce training. The full unpacked application source, training scripts, environment requirements, and model artifacts must be added or linked separately before this repository can be considered a complete, reproducible code submission.

## Next repository organization step

Unpack `BIKOLBRIDGE_SOURCE_CODE.zip` and commit the actual source files into clearly named directories (for example, `Phase1_Corpus/`, `Phase2_Model_Training/`, `Phase3_System/`, and `Phase4_Evaluation/`). Keep large model checkpoints out of ordinary Git history; use an appropriate large-file or external artifact store and document the download procedure.
