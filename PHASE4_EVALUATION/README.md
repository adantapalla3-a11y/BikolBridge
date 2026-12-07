# Phase 4 — Evaluation and Error Analysis

## Reported evaluation summary
The packaged evidence summary reports 900 direction-level evaluation records, with 798 exact matches (88.67%) overall. The six direction-level exact-match figures in the CSV are:

| Direction | Exact match |
|---|---:|
| English → Viracnon | 99.33% (149/150) |
| English → Viganon | 68.00% (102/150) |
| Viracnon → English | 99.33% (149/150) |
| Viracnon → Viganon | 98.00% (147/150) |
| Viganon → English | 99.33% (149/150) |
| Viganon → Viracnon | 68.00% (102/150) |

These are project-reported figures copied from the packaged evidence summary; raw prediction-level files are not currently included in this folder, so the calculations cannot be independently recomputed from this repository alone.

## Text-generation metrics
BLEU, chrF++, and TER are present only for the English→Viganon and Viracnon→Viganon text-pair subsets in the packaged evidence. Do not describe these metrics as covering all six directions.

## Human review
The project owner reports that 50 representative Phase 4 error-analysis samples were checked by a language speaker. This does not establish that all 115 reported errors were individually reviewed, nor does it mean every CSV validation/category field has been updated. The raw error-analysis file and complete review trail are not currently included here.

## System smoke test and latency
The packaged evidence records HTTP 200 responses for the website, translation API, and feedback API. The recorded translation smoke-test latency was 1,652.31 ms, above the 300 ms target. The recorded confidence value was 0.0 and is not calibrated; it must not be described as a probability of correctness.

## Files and limitations
- `BikolBridge_Evaluation_Evidence_Summary.csv` — summarized reported results and qualifications.
- Original packaged archives in the repository root — additional project materials.
- Raw prediction outputs, complete per-direction metric files, and full error-analysis records are not yet unpacked into this folder.

Treat all figures as reported evidence until the raw evaluation outputs and calculation scripts are added and independently checked. Do not invent missing metrics or imply a complete audit trail.