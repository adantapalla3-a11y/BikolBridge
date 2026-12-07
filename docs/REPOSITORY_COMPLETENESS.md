# Repository Completeness and Provenance Audit

Last reviewed: December 7, 2026.

This repository preserves three original ZIP archives and provides phase-specific source files and documentation. The files below describe what is present and what remains unverified; repository presence alone does not establish experimental validity.

## Phase-by-phase status

### Phase 1 — Corpus
- Present: corpus cleaning/splitting utility and README.
- Reported corpus: 1,000 aligned English–Viracnon–Viganon triples; split 700/150/150.
- Reported expansion: 4,200/900/900 direction pairs across six directions.
- Project owner reports all 1,000 aligned entries were checked by a Viga speaker. The workbook and its verification-log fields remain in the packaged archives and are not independently re-audited by this repository.
- Gap: standalone source workbook and verification evidence should be unpacked from the exact authoritative archive.

### Phase 2 — Model training
- Present: historical Viracnon→English LoRA notebook and training documentation.
- The notebook is an earlier workflow with different hyperparameters and verification assumptions; it is not the authoritative script for the later six-direction run.
- Confirmed artifact: checkpoint-1500 adapter was copied to a recovery folder with matching checksum.
- Load test: embedding resize resolved the tokenizer/base embedding-size mismatch. PEFT loading succeeded, but emitted an unexpected LM-head trainable-token adapter-key warning. Correct restoration of that specific weight is not verified.
- Gap: continuation run reported 3,750 additional steps, but final adapter weights were not found in its output directory. Do not claim a verified 5,250-step adapter.
- Gaps: exact continuation training script, matching tokenizer, final adapter, and full training logs must be added or linked from controlled storage before claiming reproducibility.

### Phase 3 — Application
- Present: FastAPI app, HTML template, requirements, and environment example.
- The extracted app resizes embeddings to the tokenizer vocabulary before PEFT adapter loading.
- Scope: this source snapshot supports English and Viracnon tags only; it does not establish a complete six-direction application.
- Gap: no fresh clean-environment API test against a fully verified final adapter is recorded here. The recovered adapter's LM-head key warning remains unresolved.

### Phase 4 — Evaluation
- Present: summary CSV and README.
- Reported evidence: 900 direction-level records; 798 exact matches (88.67%).
- BLEU/chrF++/TER are reported for only two direction subsets.
- Project owner reports 50 representative error-analysis samples were speaker-checked; this is not evidence that all errors or CSV category fields were fully reviewed.
- Gaps: raw predictions, complete metric outputs, error-analysis table, and reproducible evaluation script are not included in this folder.

## Root-level archives
The following original packages are preserved:
- `BIKOLBRIDGE_SOURCE_CODE.zip`
- `BIKOLBRIDGE_GITHUB_UPLOAD.zip`
- `BIKOLBRIDGE_FINAL_SUBMISSION-20261206T111413Z-1-001.zip`

These archives should be treated as source packages, not as proof that every contained artifact is current or reproducible.

## Required before declaring submission-ready
1. Extract and verify the exact corpus workbook and speaker-verification evidence.
2. Add the actual six-direction training script, run metadata, and exact dataset/tokenizer version.
3. Resolve or explicitly document the LM-head trainable-token adapter warning; do not claim the recovered adapter is fully verified until this is done.
4. Add raw Phase 4 predictions, metrics, and error-analysis records with the review status accurately represented.
5. Run a clean-environment Phase 3 smoke test using the intended adapter and tokenizer.
6. Reconcile the repository with the institution's project instructions and required deliverables.

## Reporting discipline
Do not claim fully reproducible training, a verified 5,250-step final adapter, six-direction deployed inference, or complete raw evaluation evidence unless the corresponding files and tests are present and verified. Disclose the Central Bikol proxy language tag wherever it is used.