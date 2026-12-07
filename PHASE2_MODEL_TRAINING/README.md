# Phase 2 — Model Training

## Recorded setup
- Base model: `facebook/nllb-200-distilled-600M`
- Adaptation: PEFT / LoRA
- Recorded project checkpoint: `checkpoint-1500` (the separate recovery/training conversation later records further training work; verify the final checkpoint state in Drive before citing it).
- The available packaged notebook is a Viracnon-to-English workflow. It is not evidence by itself that all six translation directions were trained in one run.

## Run
Open [`notebooks/Phase2_Viracnon_to_English_NLLB_LoRA.ipynb`](notebooks/Phase2_Viracnon_to_English_NLLB_LoRA.ipynb) in Google Colab. This notebook covers Viracnon → English; it is not a six-direction training notebook. Review every path and checkpoint reference before executing. Install the notebook dependencies and mount the project Drive folder.

## Model artifacts
Do not commit adapter weights, optimizer states, or full checkpoints to normal Git history. Keep the large adapter and its backup in Google Drive and add a stable, access-controlled download link when preparing the final handoff.

## Important limitations
NLLB-200 does not provide a dedicated Viracnon language code. The application uses `bcl_Latn` (Central Bikol) as a proxy; disclose this limitation. The current corpus contains 1,000 aligned triples, below the project instruction target of 1,500–3,000 pairs.
