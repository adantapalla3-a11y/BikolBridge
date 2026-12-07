# Phase 4 — Evaluation and Error Analysis

## Direction-level exact-match results

The corrected project metrics report 900 held-out direction-pairs (150 per direction), with 798 exact matches overall (88.67%). Direction-level counts:

| Direction | Exact matches | Accuracy |
|---|---:|---:|
| English → Viganon | 102/150 | 68.00% |
| English → Viracnon | 149/150 | 99.33% |
| Viganon → English | 149/150 | 99.33% |
| Viganon → Viracnon | 147/150 | 98.00% |
| Viracnon → English | 149/150 | 99.33% |
| Viracnon → Viganon | 102/150 | 68.00% |
| **Overall** | **798/900** | **88.67%** |

The exact-match counts sum to 798. The Phase 2 prediction-level CSV currently inspected contains 900 rows but only 300 rows with both `expected` and `prediction` populated. Those 300 rows are English→Viganon (150) and Viracnon→Viganon (150); on the English→Viganon subset, 102/150 exact matches (68.00%) were independently recomputed and the `correct` flags matched. The other direction-level counts are reported in the corrected metrics summary, but their raw text pairs were not present in that CSV snapshot. Therefore, do not imply all 900 prediction strings were independently rechecked from that file.

## BLEU, chrF++, and TER coverage

Text-generation metrics are incomplete. The corrected metrics file has BLEU/chrF++/TER values only for English→Viganon (BLEU 93.07, chrF++ 96.39, TER 3.95); other directions have no text-pair coverage in that file. A separate compact metric export contains only selected direction subsets. Do not present the available BLEU/chrF++/TER values as complete six-direction metrics.

## Zero-shot baseline — regeneration script committed; output pending

The previous 900-row baseline export is invalid for comparison: 300 `source_text` values are missing, and inspected generations include malformed strings such as `to 腹: nan` and `To   : the nanny`. Its metrics must not be used to claim a valid zero-shot-versus-LoRA improvement.

A regeneration script is now committed at [regenerate_zero_shot_baseline.py](regenerate_zero_shot_baseline.py), with a token-map template at [language_tokens.example.json](language_tokens.example.json) and detailed [run instructions](ZERO_SHOT_BASELINE_REGENERATION.md). It reconstructs all 900 held-out source/reference rows directly from the authoritative workbook's 150 Test triples, then runs the unadapted base model without a PEFT adapter. The script checks for 900 complete rows and writes predictions and direction-level exact-match metrics.

**Important methodological qualification:** Viracnon/Viganon token strings must be copied from the exact training tokenizer; do not guess them. If these are custom-added tokens whose embeddings were learned only during LoRA fine-tuning, an unadapted base-model control cannot fully interpret them. The baseline is therefore not considered valid until the token mapping is verified, outputs are sanity-checked, and this limitation is explicitly addressed.

## Human review and error analysis

**Phase 4 evaluation and error-analysis workflow is reported complete by the project owner.** The project owner confirms that the 50 representative error-analysis samples were checked by a language speaker. The inspected 50-row CSV contains only English→Viganon (48 rows) and Viracnon→Viganon (2 rows), and its speaker-verification and error-category columns have not been shown to reflect that later confirmation. This does not establish that all 102 errors in the two 68% directions, or all 102 errors overall, were individually reviewed. Do not invent error categories; preserve unassigned categories as pending until a qualified reviewer assigns them.

## System smoke test and latency

The previously packaged evidence records HTTP 200 responses for the website, translation API, and feedback API. The recorded translation smoke-test latency was 1,652.31 ms, above the 300 ms target. The recorded confidence value was 0.0 and is not calibrated; it must not be described as a probability of correctness. A fresh clean-environment test against a fully verified final adapter remains outstanding.

## Model artifact qualification

The recovered checkpoint-1500 adapter was checksum-matched to its backup. The later continuation was reported to reach a nominal cumulative 5,250 steps, but no final adapter weights were found in the continuation output inventory. The 5,250-step adapter is therefore not verified and must not be described as the model used for these results unless its exact weights are recovered and evaluated.

## Reproducibility and limitations

The project reports 1,000 aligned English–Viracnon–Viganon triples, split 700/150/150, expanded into six directions. Direction expansion does not create additional independent source sentences. NLLB-200 has no dedicated native Viracnon or Viganon language codes; document the project's custom-token/proxy convention accurately.

Treat summary figures as reported project evidence with the qualifications above. Add raw predictions, exact evaluation scripts, tokenizer/model artifacts, and review records to the repository before claiming full independent reproducibility.
