# Confound-controlled cross-corpus voice pathology detection

Code for the study:

> A. Atallah and A. N. Nasret, "Age, Recording Site, or Voice? A Confound-Controlled Leave-One-Corpus-Out Evaluation of Voice Pathology Detection Across Five Public Corpora," submitted to *IEEE Journal of Biomedical and Health Informatics*, 2026.

The study asks how much of the performance of a voice pathology detector remains when the model is applied to a corpus it has not seen, and when age, sex and recording site are controlled. Five public corpora (AVFAD, HUPA, PVQD, SVD, VOICED; 2,490 adult speakers) are reduced to one 1-s sustained /a/ per speaker and evaluated with leave-one-corpus-out (LOCO) training, using eGeMAPS features and two self-supervised speech models (WavLM, HuBERT).

## Repository contents

```
notebooks/   Google Colab notebooks, one per analysis step (run in the order below)
docs/        Data access instructions and a summary of the main results
```

No audio, no speaker-level metadata and no derived features are included. All corpora must be obtained from their providers (see `docs/DATA_ACCESS.md`).

## Pipeline

| Notebook | Step | Runtime |
|---|---|---|
| `01_download_open_datasets` | Download VOICED (PhysioNet) and PVQD (Mendeley Data); SVD metadata via `sbvoicedb` | CPU |
| `03_harmonize_audit` | Diagnosis mapping, inclusion rules (adults, one session per speaker), one 1-s /a/ window per speaker, audit tables | CPU |
| `04_features_loco` | Loudness normalisation, 16-kHz and 4-kHz versions, eGeMAPS / WavLM / HuBERT features, first LOCO run | GPU (T4) |
| `05_add_hupa_loco` | Adds HUPA (duplicate recordings removed); LOCO with hyper-parameters chosen on the training corpora only; age/sex-matched evaluation | GPU (T4) |
| `06_primary_comparisons` | Pre-specified primary analysis, DeLong tests, random-effects pooling | CPU |
| `07_groups_metrics_robustness` | Pathology groups, thresholds and calibration, other classifiers | CPU |
| `08_paper_figures` | Paper figures | CPU |
| `09_window_qc` | Acoustic quality control of every window and listening list | CPU |
| `10a_pvqd_find_a` | Corrected detection of the sustained /a/ in PVQD recordings (no change to the data) | CPU |
| `10b_pvqd_apply_fix` | Applies the corrected PVQD windows after listening, with backups | CPU |
| `11_checks_before_writing` | Within-corpus baselines with nested CV, duplicate scan in all corpora, age/sex-adjusted analysis | CPU |
| `12_severity_and_svd_check` | Detection by GRBAS grade (HUPA, PVQD); SVD speaker check | CPU |
| `13_severity_adjusted_and_figures` | Age-adjusted severity correlation; final within-corpus and severity figures | CPU |
| `14_checks_before_rewrite` | Three checks before the rewrite: PVQD Holm p-value with 200,000 replicates, windows longer than 1 s, PVQD duplicate pairs by listening | CPU |
| `16_mitigation` | Mitigation of the age/sex shortcut: matched training, balanced weights, normative residuals, LEACE (v3.3) | CPU |
| `17_evidence_checks` | Age dependence per corpus, held-out added value of the voice, single sites, bootstrap with retraining (v3.3) | CPU |
| `18_decisive` | Voice or recording channel: feature groups, permutation control, site-restricted retraining, silence test. Plan fixed in advance: `docs/ANALYSIS_PLAN_decisive.md`; results: `docs/RESULTS_notebook18.md` | CPU |

Order used for the published results: 01, 03, 04, 05, 09, 10a, 10b, then 05, 06, 07, 08, 09, 11, 12, 13. Notebook 09 revealed that the first PVQD windows often contained speech instead of the vowel; 10a/10b correct this, and 05–09 are then run again on the corrected data.

**Revision v3.** After an internal review, notebooks 05–08 and 10a–13 were revised (matched-AUC estimation and inference, age+sex model selection, content-hashed feature caches, AVFAD-HSA matched analysis, adjusted analysis, global duplicate screen). For the v3 results run 05, 06, 07, 08, 11, 12, 13 in that order; results go to folders ending in `_v3`. Then, from revision v3.3, run 16 and then 17. Both refuse to run unless the speaker table and the notebook-05 predictions are those of the v3.2 run. Details: `docs/REVISION_v3.md`. Notebook 18 follows `docs/ANALYSIS_PLAN_decisive.md`, which the authors confirmed before it was run (commit `5958ce2`).

The notebooks expect the folder layout `MyDrive/AI_Voice_Research/data/` in Google Drive. AVFAD (zip files) and HUPA (`HUPA_db.zip`) must be placed there by the user after access has been granted.

## Main settings

- One 1-s window of sustained /a/ per speaker, mono, 16 kHz, −25 dBFS RMS; primary analysis on a 4-kHz low-passed copy (8th-order zero-phase Butterworth) so that all corpora share the same bandwidth.
- Features: eGeMAPS v02 (88 functionals, openSMILE); WavLM Base+ and HuBERT Base, mean-pooled hidden states of each of 13 layers (no fine-tuning).
- Classifier: logistic regression (standardised features, balanced class weights); C ∈ {0.001, 0.01, 0.1, 1} and the SSL layer chosen by an inner LOCO loop on the training corpora.
- Controls: age-and-sex, recording-site and recording-level baselines; age- and sex-matched test speakers (500 matchings); regression adjustment for age, age² and sex.
- Statistics: stratified bootstrap (2,000), DeLong tests with Holm correction, DerSimonian–Laird random-effects pooling with I².

A summary of the main results is in `docs/RESULTS.md`.

## Requirements

Python 3 (Google Colab). Packages: see `requirements.txt`. A GPU is needed only for the WavLM and HuBERT feature extraction (notebooks 04 and 05).

## Licence

Code: MIT licence (see `LICENSE`). The corpora keep their own licences and terms of use; this repository does not redistribute any of them.

## Contact

Ali N. Nasret (corresponding author), Northern Technical University, Kirkuk, Iraq — alinajdet@ntu.edu.iq
Aya Atallah, Northern Technical University, Kirkuk, Iraq — aya.atallah25@ntu.edu.iq
