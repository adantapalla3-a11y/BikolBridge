# Phase 2 — Model Training

## Dataset and direction coverage
- Original corpus: 1,000 aligned English–Viracnon–Viganon triples.
- Original split: 700 train, 150 validation, 150 test.
- Six-direction expansion: 4,200 train, 900 validation, 900 test direction pairs.
- Test data must remain excluded from training and model selection.

## Recorded model configuration
- Base model: `facebook/nllb-200-distilled-600M`
- Fine-tuning: PEFT LoRA, sequence-to-sequence
- Target modules: `q_proj`, `v_proj`
- LoRA rank: 16; alpha: 32; dropout: 0.05
- Learning rate: 2e-4
- Per-device batch size: 2; gradient accumulation: 4
- Language-token IDs recorded by the project tokenizer: `<2english>` 256204, `<2viracnon>` 256205, `<2viganon>` 256206.

These are recorded project settings. The historical notebook in this folder is an earlier Viracnon→English workflow with different settings; it is retained as historical material and is NOT the authoritative script for the later six-direction run.

## Checkpoint and recovery status (December 7, 2026)
- The `checkpoint-1500` adapter weights were found and copied to a recovery directory; the copy's checksum matched the source.
- A load test initially found that the tokenizer had 256,207 tokens while the base model had 256,206 embedding rows. Resizing the base embeddings before PEFT loading resolved that index-out-of-range error.
- The recovered adapter loaded and its trainable-token modules were detected. The load emitted an unexpected adapter-key warning for `lm_head.token_adapter.trainable_tokens_delta`; therefore the LM-head trainable-token weight restoration is not fully verified.
- A later continuation run reported 3,750 additional steps (nominal cumulative step 5,250), but the expected final adapter weights were not found in the continuation output folder. Do NOT claim a verified 5,250-step final adapter exists.
- The verified recovery artifact is based on checkpoint-1500. It is not evidence that the continuation weights were recovered.

## Historical notebook
[`notebooks/Phase2_Viracnon_to_English_NLLB_LoRA.ipynb`](notebooks/Phase2_Viracnon_to_English_NLLB_LoRA.ipynb) is an earlier, single-direction workflow. It contains older hyperparameters and older verification assumptions. Do not execute it as a reproduction of the later six-direction training run, and do not cite its settings as the final training configuration.

## Phase 2 evaluation record (December 7, 2026)
The project workflow reports Phase 2 training and evaluation complete. The checkpoint-1500 held-out evaluation summary reports 798/900 exact matches (88.67%) across six directions (150 test pairs per direction): English→Viganon 102/150 (68.00%); English→Viracnon 149/150 (99.33%); Viganon→English 149/150 (99.33%); Viganon→Viracnon 147/150 (98.00%); Viracnon→English 149/150 (99.33%); and Viracnon→Viganon 102/150 (68.00%). The prediction CSV currently inspected does not contain populated expected/prediction text for all 900 rows; see Phase 4 for the exact recomputation boundary. These reported metrics do not resolve the checkpoint/token-delta warning or establish a verified final 5,250-step adapter.

## Reproducibility and artifact handling
Large adapter weights and checkpoints are stored outside ordinary Git history in Google Drive. A clean clone cannot perform trained-model inference until the exact adapter and matching tokenizer are supplied. A fully reproducible training release also requires the exact training script, dataset version, dependency environment, and checkpoint provenance.

## Language-code limitation
NLLB-200 does not provide a dedicated Viracnon or Viganon language code. The project uses custom added tokens and/or `bcl_Latn` (Central Bikol) as a proxy in parts of the historical workflow. Document the exact tokenizer and inference convention used by each deployed model; do not describe proxy tags as native NLLB support.