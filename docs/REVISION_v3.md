# Revision v3 of the analysis code

This revision follows the internal review of draft 7 (Codex review rounds 1 and 2, checked by Claude:
`codex_review/round1_codex_review.md`, `codex_review/round2_codex_plan.md`). Finding numbers (#n) refer
to those files. The unchanged draft-7 notebooks are kept in `notebooks_original_draft7/`.

All results are written to new folders with the suffix `_v3`, so the draft-7 results stay on Drive for
comparison: `05_loco_v3`, `06_primary_v3`, `07_robustness_v3`, `08_figures_v3`, `11_checks_v3`,
`12_severity_v3`, `13_final_v3`. Features are cached in new files `*_v6.npz`.

## How to run

Run on Colab in this order: **05 (GPU), 06, 07, 08, 11, 12, 13**. Notebooks 01, 03, 04, 09, 10a and 10b
do not need to be rerun (10a only changed for a clean run; see #14).

Notebook 05 re-extracts all features once (eGeMAPS, WavLM, HuBERT, both bands), because the new cache
only reuses an entry when the window file is byte-identical. Expect roughly the GPU time of the first run.

Notebook 06 now runs 20,000 bootstrap replicates for each matched comparison (about 15 comparisons plus
the HSA section). On CPU this should take minutes, not hours; the time is printed.

## Changes

| Finding | Notebook, cell | Change |
|---|---|---|
| #3 | 05, cell 16 | The age+sex model gets the same inner-LOCO search over C as eGeMAPS (it was fixed at C = 1). |
| #26 | 05, cell 10 | Feature cache keyed by an MD5 hash of the harmonized window file; float32 everywhere; old `_v5` and notebook-04 caches are no longer read. |
| #4 | 05 (cell 12, 18), 06 (cell 3, 5), 07 (cell 3, 5, 10) | Age/sex-matched AUC = expected AUC over random decade-by-sex frequency matchings, computed exactly with inclusion-probability weights k_h / n_yh. CIs from a class-stratified speaker bootstrap that recomputes the weights in every replicate. Notebook 06 checks that the exact value agrees with the mean of 500 random matchings (assert, tolerance 0.01). |
| #5, #24 | 06, cells 7–9 | Matched comparisons: 20,000 paired bootstrap replicates, centred two-sided bootstrap p-value (1 + #\|Δ* − Δ\| ≥ \|Δ\|)/(B + 1); smallest possible p ≈ 5e-5. Unmatched comparisons keep DeLong p-values. Holm within each table of 15 comparisons. Same replicates for both models of a pair. |
| #7 | 06 (cell 3, 5, 7), 07 (cell 3, 5, 10), 08 (cell 20) | Random-effects pooling uses the bootstrap SD of each AUC (delta method to the logit scale) and the bootstrap SD of each paired difference, instead of SEs reconstructed from CI widths. |
| #10 | 06, cell 5 | Matched counts per class and standardized mean differences of age and sex before and after matching are reported for every test corpus. |
| #1 | 06, new section 3b | AVFAD hospital HSA scored on all and on age/sex-matched speakers, paired comparisons against age+sex, WavLM and HuBERT, and a pooled sensitivity analysis that replaces AVFAD by HSA-matched AVFAD and leaves out the PVQD test fold (`T7_*.csv`). |
| #15 | 06, 07, 08, 11 | The analysis formerly labelled "without PVQD" is labelled "excl. PVQD test fold": PVQD is still used for training in the other folds. |
| #8 | 11, cell 7 | Adjusted analysis: the age+sex AUC is now the mean over the 20 CV repetitions (it was the last repetition); scaling of age and score is fitted inside each training fold. The range over repetitions is reported as min/max, not as a confidence interval. |
| #9 | 11, cell 7 | Holm-corrected p-values for the 15 per-corpus OR tests; the pooled AUC gain is labelled as an arithmetic mean. |
| #2 | 11, cell 5 | Duplicate screen over all corpora together: exact hash, zero-lag correlation, and a shift-tolerant log-spectrum similarity screen; cross-corpus candidate pairs are listed. |
| #21 | 11, new section 4 | Table of analysed window durations by corpus and class (number below 1 s and below 0.8 s). |
| #14 | 10a, cell 10 | The listening step no longer needs the round-1 file; every listened window is written to `listening_ledger.csv` (result, listener and date filled in by hand). |
| #36 | 06, cell 0 | "Pre-specified" replaced by "designated before the formal comparisons in this notebook, after the exploratory runs of notebooks 04–05". |

## Not done in this revision (see the plan in round2_codex_plan.md)

- Text changes in the manuscript (title, abstract, Methods, Limitations, Conclusion): to be written
  from the v3 numbers after the rerun, not before.
- "Should fix" analyses: four-corpus LOCO with PVQD removed from training (#15), exact-sex matching with
  3- and 5-year age calipers (#10), REML / Hartung–Knapp pooling (#6), PVQD exclusions by GRBAS grade
  (#13), threshold recalibration on identical evaluation speakers (#27), LTAS pairwise contrast (#22),
  repeated outer CV seeds (#25), shared GRBAS table (#33), diagnosis mapping table S1 (#20).
- The pooled p-value in notebook 08 and all intervals remain conditional on the fitted LOCO models
  (they do not include refitting uncertainty, #6). State this in the Statistics section.

## Checks done before release

- Every code cell parses (Python `ast`).
- The new helpers were tested on synthetic data: the weighted AUC equals scikit-learn's AUC (with and
  without weights, with ties), and the exact matched AUC equals the mean over 4,000 random matchings
  within Monte Carlo error (0.72686 vs 0.72700, MC SE 0.00016).
- Notebooks 06, 07 (sections 1–2, 4) and 11 were run end to end on a synthetic data set with the same
  file layout. Notebook 05 was not run (it needs the real audio, openSMILE and the SSL models).

## Revision v3.1 (after Codex round 3, `codex_review/round3` in the review thread)

Codex reviewed the v3 code before any Colab run and found two blockers. All points below are fixed in the notebooks.

| Round 3 finding | Fix |
|---|---|
| 1 BLOCKER: an undefined matched AUC (no class overlap) gave p = 1/(B+1); Holm passed NaN through | `diff_test`, `auc_summary` and `check_p` raise an error on non-finite values; every `holm` checks its p-values (06, 07, 11) |
| 8 BLOCKER: notebook 10b rewrote every `.npz` and dropped `wavhash` | 10b skips `*_v6.npz`; 05 rebuilds an incompatible cache instead of crashing |
| 3 missing or odd sex codes could merge into another cell | 05 cell 10 stops on invalid age or sex; `cell_codes` accepts only F/M and finite ages |
| 5 pooling at AUC 0 or 1 | `se_logit` is NaN there (`poolable=False`); `dl_pool` refuses invalid inputs; 07 lists such groups as not pooled; 08 cell 20 checks its SEs |
| 6 fixed 0.01 tolerance | the exact matched AUC must lie within 5 Monte Carlo SE of the random matchings, per corpus |
| 7 balance | zero-SD policy; matched n per class, total, retention per class (shown in Table 1) |
| 9 stale prediction parts | 05 writes parts to `parts/<RUN_ID>/`, a hash of uid, label, age, sex, window hash and settings; 07 parts are tied to the hash of `loco_predictions.csv` |
| 10 UID checks | `validate_predictions` in 06 and 07 (unique rows, same speakers and labels as the master table, finite scores, 126 configurations); 05 checks the 14 expected part files and that age+sex has a selected C |
| 12 cache writing | `FEATDIR` created; shape and finiteness checked; write to a temporary file, verify, then replace |
| 13 HSA | balance saved to `T7_hsa_balance.csv`; DeLong for unmatched, bootstrap for matched; one Holm family over the 6 HSA comparisons |
| 4 Monte Carlo precision | `p_boot_mc_se` saved; 06 prints comparisons whose p lies within 2 MC SE of their Holm threshold (rerun those with larger `N_TEST`) |
| 14 notebook 11 | convergence, finite parameters, SD > 0 and table consistency are asserted |
| 15 listening ledger | an existing ledger is never overwritten; new rows are appended; listener and date columns added |
| 16, 17 duplicates and durations | exact-hash pairs are always listed; absolute waveform correlation; durations from actual sample counts |
| 18, 19 legacy outputs | `loco_v3_results.csv`; the old within-corpus figure is saved as `diagnostic_legacy_within_vs_cross`; figures 6 and 7 skip a missing result with a message instead of crashing |
| 21 speed | the file lookup in 05 is built once; 05 keeps only matching seed 0 (the only one it uses) |

Not adopted now: the 4-model joint bootstrap in 06 (optional speed-up), SSL batching, the null simulation at the observed cell sizes (worth doing before strong matched significance claims).

Checks: helper guards tested (no-overlap case raises, NaN p raises, invalid sex or age raises, perfect separation is not poolable, decade boundaries correct); exact matched AUC still 0.72686 vs 0.72700 for 4000 random matchings; smoke run of 06 (all cells), 07 (sections 1, 2, 4 up to the non-linear part, which the stub cannot feed) and 11 (all cells) on synthetic data passed. Notebook 05 still could not be executed locally.

## Revision v3.2 (after notebook 14)

- Two PVQD speakers were stored twice under different IDs (PT006 = PT078: F, 54, MTD; PT007 = PT070: F, 36/37, granuloma). The global spectral screen of notebook 11 flagged them (cosine 0.999 and 1.000; waveforms not identical, r 0.03 and 0.09, so different takes) and listening confirmed the same speaker. Notebook 05 cell 8 now leaves out PT078 and PT070 (`DUP_SPEAKERS`). PVQD: 204 speakers (82 healthy, 122 pathological); total 2,488.
- Rerun needed: 05, 06, 07, 08, 11, 12, 13. Features are reused from the content-hashed cache (no extraction, CPU is enough); prediction parts get a new RUN_ID automatically. Notebook 14 is not rerun (its PVQD pair check refers to the removed speakers).

## Revision v3.3 (code unification, 2026-12-20)

Drafts 8 and 9 of the paper were built from notebooks `16_mitigation_v2` and `17_evidence_checks`. Those
notebooks were run in December 2026 on the pre-v3.2 data: PVQD n = 206 (the two duplicate speakers still in),
notebook-05 v2 predictions (age+sex with C fixed at 1), and the `*_v5` float16 features. They were never in
this repository. Their numbers cannot be combined with the v3.2 numbers of V8 and must not be cited.

- `notebooks/16_mitigation.ipynb` and `notebooks/17_evidence_checks.ipynb` are ports of those notebooks to v3.2:
  - the 2,488-speaker table (asserted, with PVQD = 204 and PT070/PT078 excluded);
  - the notebook-05 run signature (asserted: `c8b615da9b73d03a`);
  - `*_nb_v6.npz` features, with speaker order and window hashes checked against `master_a5.csv`;
  - the v3.2 predictions, including the age+sex model with the inner choice of C.
  - Outputs go to `results/16_mitigation_v3` and `results/17_evidence_v3`. Prediction parts are keyed by the
    run id.
- **Matched AUC:** exact expected matched AUC with the class-stratified bootstrap of notebook 05, instead of 500
  random matchings. This also applies inside each retraining replicate of notebook 17, section 5. All scores of
  one test corpus share the same replicates, so every difference is paired.
- **Pooling:** REML with Hartung–Knapp intervals is now primary, with 95% prediction intervals. The SE used is the
  larger of the REML and HK SEs, so the prediction interval is never narrower than the CI. DerSimonian–Laird is
  printed alongside; its implementation is checked against `statsmodels` in every run.
- **Notebook 16:** the refitted baseline must reproduce notebook 05 (ΔAUC < 0.005). The matched training set
  must have the same size as in notebook 05 for every fold.
- **Notebook 16 wording:** it no longer calls the `norm+weight` comparison "pre-specified". Its results on the
  older data were already known, so the v3.3 run is a re-run.
- **Notebook 17:** the mitigation − baseline differences are no longer duplicated; they are table T3 of
  notebook 16. Section 4 (single sites) covers every multi-site corpus.
- **`docs/ANALYSIS_PLAN_decisive.md`:** a DRAFT plan for the next experiment (source vs spectral/level features,
  healthy-only corpus identification, permutation negative control, retraining on single-site corpora, caliper
  and overlap matching), with a decision rule. The authors must confirm it in a commit before notebook 18 is
  written.

Checks before release:
- Every code cell parses (`ast`).
- Both notebooks ran end to end on a synthetic layout that mimics notebook 05's outputs (328 speakers, real LOCO
  predictions made with the notebook-05 procedure):
  - the refitted baseline reproduced the predictions (max |Δp| 2e-7 for eGeMAPS, ΔAUC 0);
  - LEACE left no correlation with age/sex (9e-16);
  - the balanced weights were exact;
  - a wrong run id and a wrong speaker count both stopped the notebooks.
- **Not checked:** neither notebook has run on the real data. That run, in Colab, is the next step: 16, then 17.

### v3.3.1 (after the first Colab run of notebook 17, 2026-12-20)

**Problem.** Section 4 of notebook 17 stopped with `ValueError: undefined AUC`. In a small site, some
bootstrap resamples leave no decade × sex cell with both classes, so the matched AUC of that resample is
undefined. The site concerned was most likely PVQD_LA (20 healthy, 23 pathological).

**Fix.**
- A site gets a matched analysis only if it has at least 15 speakers per class and at least 10 expected
  matched pairs.
- Undefined replicates are dropped and counted (`undefined_boot`). A site is flagged `unstable` if more than 1%
  of its replicates are dropped.
- The expected number of matched pairs is printed and saved for every site.
- Only this site-level analysis drops undefined replicates. Everywhere else an undefined AUC still stops the
  run.

**Testing.** Smoke-tested on the synthetic layout, plus a unit case with little age overlap: 32 of 500
replicates were undefined, dropped and counted.

**Rerun.** Sections 1–3 reuse their saved parts. Section 5 starts fresh.

**Results.** Results of the first run, compared with draft 9: `docs/RESULTS_v3.3_notebooks16_17.md`.
