# Zero-shot baseline regeneration

The previously inspected 900-row baseline export is invalid: 300 source_text values are missing and sample generations include malformed text. Its metric summary must not be used for claims about zero-shot performance or LoRA improvement.

## Reconstructed held-out inputs

The authoritative workbook `Election_Corpus_Cleaned_and_Split.xlsx` contains 150 rows marked Test in the `Cleaned Corpus` sheet. The script in this directory reconstructs six directions from those same held-out triples, producing 900 source/reference rows (150 per direction). It exports and checks the input CSV before loading the model.

## Re-run

1. Place the authoritative workbook and the exact project tokenizer directory in Google Drive.
2. Inspect `language_tokens.example.json` and create your own `language_tokens.json` using the exact tokens recorded by the training run. Do not guess the Viracnon or Viganon token strings.
3. Run `regenerate_zero_shot_baseline.py` in Colab with the workbook, tokenizer, token-map, and output-directory paths.
4. Confirm the input export has 900 rows, six directions of 150 each, and zero missing source/reference text.
5. Inspect generated outputs for malformed strings before accepting the metrics. Keep the baseline outputs separate from the LoRA predictions.

The script loads the base `facebook/nllb-200-distilled-600M` model and does not load a PEFT adapter. It resizes embeddings if the project tokenizer contains added tokens. This is a project-tokenizer control, not proof that the added token embeddings have been linguistically trained in the base model. Interpret the baseline cautiously: if Viracnon/Viganon tokens are custom additions whose embeddings were learned only during LoRA fine-tuning, an unadapted model cannot provide a fully comparable dialect baseline. Document that limitation in any report.

## Required outputs

- `zero_shot_test_inputs_900.csv`
- `PHASE4_ZERO_SHOT_BASELINE_REGENERATED_900.csv`
- `PHASE4_ZERO_SHOT_BASELINE_REGENERATED_METRICS.csv`

No baseline score is published by this repository until these outputs are generated and manually sanity-checked.
