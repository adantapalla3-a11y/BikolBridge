# Repository Completeness and Provenance Audit

Last reviewed: December 7, 2026.

This repository preserves original ZIP archives and phase-specific source files and documentation. The project owner reports all four phases complete in the project workflow as of December 7, 2026. The owner also confirms speaker verification of all 1,000 corpus entries and the 50 representative Phase 4 error-analysis samples. These are user-reported confirmations; repository presence alone does not establish that every source workbook log, CSV validation field, raw prediction, model artifact, or application source snapshot has been synchronized or independently re-audited.

## Phase-by-phase status

### Phase 1 — Corpus
- Reported corpus: 1,000 aligned English–Viracnon–Viganon triples; split 700/150/150.
- Reported expansion: 4,200/900/900 direction pairs across six directions.
- Project owner reports all 1,000 aligned entries were checked by a Viga speaker. The workbook and its verification-log fields remain in packaged archives and are not independently re-audited by this repository.
- Gap: standalone source workbook, provenance, permissions, and verification evidence should be unpacked from the authoritative archive.

### Phase 2 — Model training
- Base model: `facebook/nllb-200-distilled-600M`; later recorded configuration uses PEFT LoRA on `q_proj` and `v_proj` (r=16, alpha=32, dropout=0.05).
- Confirmed artifact: checkpoint-1500 adapter was copied to a recovery folder with matching checksum.
- Load test: embedding resize resolved the tokenizer/base embedding-size mismatch. PEFT loading succeeded, but emitted an unexpected LM-head trainable-token adapter-key warning. Correct restoration of that specific weight is not verified.
- A continuation run was reported to reach a nominal cumulative 5,250 steps, but its inspected output inventory contained checkpoint state/config files without adapter weights. Do not claim a verified 5,250-step final adapter.
- Gap: exact authoritative continuation script, matching tokenizer, final adapter, and complete training logs must be added or linked from controlled storage before claiming reproducibility.

### Phase 3 — Application
- The project owner reports Phase 3 implementation complete. The December 7 live Colab check returned HTTP 200 for the site, docs/OpenAPI/health routes, six translation API smoke tests, and feedback submission; feedback ID 3 was confirmed in SQLite.
- A browser test showed the three language selectors and produced an English→Viracnon translation, but a Viganon-target request returned Viracnon wording. CPU latency was about 38.2 seconds; Copy/Submit Feedback browser interactions remain unverified.
- Present: FastAPI app and supporting interface/source files.
- The extracted app snapshot supports English and Viracnon tags only; it does not establish a complete six-direction application.
- Previously recorded smoke tests returned HTTP 200 for website/API/feedback routes. Recorded translation latency was 1,652.31 ms, above the 300 ms target; confidence 0.0 is not calibrated.
- Gap: fresh clean-environment test using the intended, fully verified adapter and tokenizer remains outstanding.

### Phase 4 — Evaluation
- Corrected direction-level summary reports 798/900 exact matches (88.67%), with 150 records per direction.
- The inspected 900-row prediction CSV has only 300 populated expected/prediction pairs; those are English→Viganon and Viracnon→Viganon. English→Viganon was recomputed at 102/150 (68.00%) with no correctness-flag mismatches. Other direction-level counts are reported in the corrected summary but were not independently recomputed from populated text pairs in that CSV.
- BLEU/chrF++/TER coverage is incomplete; do not claim complete six-direction text-generation metrics.
- Previous zero-shot baseline export is invalid: 300 missing `source_text` values and malformed generations. Its old metric summary is excluded from comparative claims. A new script, token-map template, and regeneration instructions have been committed under `PHASE4_EVALUATION/`; the baseline predictions and metrics remain pending until the script is run with the verified project token mapping and outputs are sanity-checked.
- Project owner reports 50 representative errors were speaker-checked. The inspected error CSV contains 48 English→Viganon and 2 Viracnon→Viganon rows and lacks verification/category fields. This is not a complete review of all errors.
- Gap: add raw prediction records, regenerated baseline outputs, reproducible metric scripts, and structured human-review records.

## Root-level archives
Original packages are preserved in the repository root. Treat them as source packages, not proof that every contained artifact is current or reproducible.

## Required before declaring fully reproducible
1. Extract and verify the exact corpus workbook and speaker-verification evidence.
2. Add the authoritative six-direction training script, run metadata, exact dataset/tokenizer version, and final adapter if recoverable.
3. Resolve or explicitly document the LM-head trainable-token adapter warning.
4. Run the committed baseline regeneration script, verify token mapping and outputs, and add its raw outputs and metrics.
5. Add all raw Phase 4 predictions and calculation scripts; complete structured human-review/category records for the selected error sample.
6. Run a clean-environment Phase 3 test with the intended adapter and tokenizer.
7. Reconcile the repository with the institution's project instructions and required deliverables.

## Reporting discipline
Do not claim fully reproducible training, a verified 5,250-step final adapter, valid zero-shot baseline superiority, six-direction deployed inference, or complete raw evaluation evidence unless the corresponding artifacts and tests are present and verified. Disclose Central Bikol proxy tags wherever used.
