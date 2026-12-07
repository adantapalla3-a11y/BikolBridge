# Repository completeness and provenance

This repository is being organized into phase-specific folders. Existing archives at the root are preserved as supplied. The new Phase 3 source tree is an unpacked, editable copy of the Phase 3 application archive available in the project Library.

## Known gaps
- Phase 2 training notebook and historical scripts remain in the packaged archives / Drive project folder; not every original training script has been unpacked here.
- The raw Phase 4 prediction and error-analysis files are not all present in the accessible package.
- The trained LoRA adapter and backup are large artifacts kept outside ordinary Git history in Google Drive.
- Phase 1 workbook remains in the existing project archives and should be unpacked separately when its exact source version is confirmed.

## Reporting discipline
Do not claim a fully reproducible clean-clone training run until the exact training scripts, dataset, adapter, tokenizer/configuration, and environment have been verified together. Clearly disclose the Central Bikol proxy tag used for Viracnon.
