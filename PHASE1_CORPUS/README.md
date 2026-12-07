# Phase 1 — Corpus Preparation

## Corpus inventory
- 1,000 aligned English–Viracnon–Viganon triples.
- Recorded split: 700 train, 150 validation, and 150 test triples (70/15/15).
- Six-direction expansion yields 6,000 direction pairs: 4,200 train, 900 validation, and 900 test pairs.
- The original workbook is preserved in the packaged archives at the repository root; it is not duplicated as a standalone workbook in this folder.

## Speaker verification and limitations
**Phase 1 corpus verification is reported complete by the project owner (December 7, 2026).** The project owner confirms that all 1,000 aligned English–Viracnon–Viganon entries were checked by a Viga speaker. This is user-reported speaker verification; it does not establish that the workbook's verification-log cells or every dialect-specific review field were updated. Retain the original workbook and its verification records as the primary evidence.

The current 1,000-triple corpus is below the project instruction target of 1,500–3,000 aligned pairs. Report this limitation rather than inflating the corpus count.

## Cleaning utility
Run from the directory containing `corpus.csv`:

```bash
python scripts/clean_and_split_corpus.py
```

The script:
- expects `Sentence_ID`, `English`, `Viracnon`, and `Viganon` columns;
- normalizes whitespace and removes duplicate sentence IDs;
- excludes rows with an empty translation in any of the three languages;
- preserves an existing `Split` column; if none exists, creates a deterministic 70/15/15 split (seed 42);
- writes cleaned corpus and per-split CSV files under `cleaned/`.

Do not use the utility to overwrite the original workbook or invent missing translations. Check the generated row counts and split distribution against the source workbook before using its outputs.

## Source materials
See `BIKOLBRIDGE_GITHUB_UPLOAD.zip` and `BIKOLBRIDGE_SOURCE_CODE.zip` in the repository root for the packaged workbook and original materials.