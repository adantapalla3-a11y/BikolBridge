# BikolBridge

Low-resource machine-translation research prototype for English, Viracnon, and Viganon.

## Project phase status (December 7, 2026)
The project owner reports all four phases complete in the project workflow. The phase folders below document the completed work, available evidence, and remaining technical/reproducibility qualifications. Completion status does not mean every raw artifact is already present in GitHub or every limitation has been resolved.

## Project phases
- [Phase 1 — Corpus preparation](PHASE1_CORPUS/README.md): 1,000 aligned triples, split 700/150/150, cleaning utility, and corpus provenance.
- [Phase 2 — Model training](PHASE2_MODEL_TRAINING/README.md): NLLB-200 + PEFT/LoRA training history, six-direction data expansion, checkpoint recovery status, and reproducibility limits.
- [Phase 3 — Translation prototype](PHASE3_SYSTEM/README.md): FastAPI application, browser interface, API routes, and adapter-loading notes.
- [Phase 4 — Evaluation](PHASE4_EVALUATION/README.md): direction-level exact-match summary, metric coverage, baseline validity, human-review scope, and evidence gaps.
- [Repository completeness audit](docs/REPOSITORY_COMPLETENESS.md): what is present, what is verified, and what remains outstanding.

## Latest live-system verification (December 7, 2026)
The Colab-hosted application passed health, route, six-direction HTTP smoke tests, feedback persistence, and initial browser-render checks. These are runtime/API checks, not proof that every translation is linguistically correct. The live Viganon-target test exposed a known output mismatch, CPU inference was slow (~38.2 seconds for the tested request), and Copy/Submit Feedback browser interactions remain pending. See [the live verification report](docs/LIVE_SYSTEM_VERIFICATION_2026-12-07.md) for exact scope and limitations. The deployed Colab source has not yet been synchronized byte-for-byte with the archived `PHASE3_SYSTEM/` source snapshot.

## Reported corpus and evaluation
- Original corpus: 1,000 aligned English–Viracnon–Viganon triples.
- Recorded split: 700 train, 150 validation, 150 test.
- Six-direction expansion: 4,200 train, 900 validation, 900 test direction pairs.
- Corrected project summary: 798/900 direction-level exact matches (88.67%). The inspected prediction-level export has 900 rows but only 300 populated expected/prediction pairs; see the Phase 4 README for the recomputation boundary and limitations.

## Model and language-code limitations
- Base model: `facebook/nllb-200-distilled-600M`.
- Fine-tuning: PEFT LoRA, with recorded later-run configuration documented in Phase 2.
- NLLB-200 does not provide dedicated native Viracnon or Viganon language codes. The project uses custom tokens and/or a Central Bikol proxy in parts of the workflow; these conventions must not be described as native NLLB support.
- A checkpoint-1500 adapter was recovered and checksum-matched to its backup. A nominal 5,250-step continuation was reported, but final continuation adapter weights were not verified.
- The app snapshot and recovered model have limitations documented in their phase READMEs.

## Important evaluation qualification
The inspected zero-shot baseline contains missing source text and malformed generations; its metrics are not valid evidence of baseline performance or LoRA improvement. A reproducible regeneration script and token-map template are now included under `PHASE4_EVALUATION/`. The regenerated baseline itself remains pending until it is run with the exact project tokenizer tokens and sanity-checked. BLEU/chrF++/TER coverage is incomplete. See [Phase 4 evaluation notes](PHASE4_EVALUATION/README.md).

## Repository contents
See the phase READMEs and [repository completeness audit](docs/REPOSITORY_COMPLETENESS.md) for verified files, provenance qualifications, and outstanding artifacts.
