# Results of revision v3.1 against draft 7

Source: the Colab run of notebooks 05, 06, 07, 08, 11, 12, 13 (v3.1 code), outputs read from the executed notebooks.
All notebooks ran without errors; every built-in check passed (prediction validation, 126 configurations,
exact matched AUC within 5 Monte Carlo SE of 500 random matchings, max difference 0.0016).

## 1. Unchanged (text can stay)

| Quantity | Draft 7 | v3.1 |
|---|---|---|
| eGeMAPS LOCO AUC, all speakers, per corpus | 0.72, 0.64, 0.73, 0.70, 0.65 | same |
| Pooled eGeMAPS, all speakers | 0.69 (0.66-0.72) | 0.69 (0.66-0.72), I2 48% |
| Pooled eGeMAPS, no PVQD test fold, all / matched | 0.68 / 0.66 | 0.68 (0.65-0.72) / 0.66 (0.61-0.70) |
| Age+sex, matched, pooled | 0.52 (0.49-0.55) | 0.52 (0.50-0.53) |
| Within-corpus table (nested CV) | Table within | same values (notebook 11 section 1 unchanged) |
| Adjusted OR per SD, per corpus and pooled | 2.45, 1.70, 2.89, 2.03, 1.74; pooled 2.05 (1.73-2.44) | same; all 15 OR tests Holm < 0.05 (largest 0.031, VOICED) |
| Severity AUCs and partial correlations | HUPA 0.60 -> 0.74, PVQD 0.58 -> 0.85, partial 0.34 / 0.43 | same |
| eGeMAPS vs WavLM / HuBERT, matched, pooled | +0.01 (p 0.40) / +0.02 (p 0.10) | +0.011 (-0.017, +0.039), p 0.43 / +0.022 (-0.002, +0.046), p 0.075 |
| Thresholds (matched, eGeMAPS) | sens 0.46-0.89, spec 0.36-0.75, recal. k=50 bal. acc. 0.57-0.65 | same |
| LTAS spread | 9.1 dB vs 0.9 dB | same |
| AVFAD-HSA, all speakers | 0.59 (0.52-0.66), n = 285 | 0.595 (0.523-0.665) |

## 2. Changed (text must change)

| Where | Draft 7 | v3.1 | Cause |
|---|---|---|---|
| Pooled eGeMAPS, matched (abstract, results, discussion, conclusion) | 0.67 (0.62-0.70), I2 28% | **0.66 (0.62-0.70), I2 53%** | exact matched AUC; bootstrap SEs (#4, #7) |
| Per-corpus matched CIs (Table primary) | AVFAD 0.66-0.76, PVQD 0.56-0.82, SVD 0.58-0.71, VOICED 0.49-0.73 | 0.68-0.76, 0.60-0.79, 0.60-0.69, 0.50-0.70 | matching randomness no longer in the CI |
| Pooled age+sex, all speakers (abstract) | 0.73 (0.53-0.86) | **0.72 (0.52-0.86)** | C grid for age+sex (#3) |
| Age+sex per corpus, all speakers | HUPA 0.65, VOICED 0.69 | 0.64, 0.68 | #3 |
| Pooled matched eGeMAPS minus age+sex | +0.15 (+0.10, +0.20), I2 29% | **+0.14 (+0.09, +0.19), I2 70%** | #4, #7 |
| Per-corpus significance of that difference (Holm) | "only in AVFAD" | **AVFAD, HUPA, SVD (Holm p 0.0007); PVQD at the Holm boundary (p 0.0041, Holm 0.0498, flagged borderline); VOICED not significant** | 20,000 replicates (#5) |
| Pathology groups, pooled matched | neurogenic 0.71 (0.64-0.77) I2 0%; organic 0.64 (0.60-0.68) I2 0%; functional 0.68 (0.55-0.79) I2 63%; malignant 0.57 (0.32-0.79) | **0.73 (0.66-0.78) I2 38%; 0.64 (0.59-0.68) I2 38%; 0.70 (0.57-0.81) I2 79%; 0.55 (0.30-0.78)** | #4, #7 |
| Table adjusted, column "age+sex AUC" | 0.51, 0.63, 0.80, 0.90, 0.65 | **0.52, 0.64, 0.80, 0.90, 0.66** (mean of 20 repetitions) | #8 |
| Gradient boosting vs LR, eGeMAPS HUPA | +0.08, Holm p 0.005 | +0.08, Holm p 0.003 | |

## 3. New results (to add)

- **Recording site (#1).** Inside AVFAD-HSA with age/sex matching (78 matched speakers per class; 95% of healthy and 38% of pathological speakers retained): eGeMAPS 0.59 (0.52-0.66), WavLM 0.67 (0.61-0.74), HuBERT 0.62 (0.54-0.69), age+sex 0.50. eGeMAPS minus age+sex +0.09 (0.02, 0.17), p 0.011, Holm 0.055 over the 6 HSA comparisons.
- **Site-controlled sensitivity pool** (HSA-matched AVFAD + HUPA, SVD, VOICED, no PVQD test fold): **eGeMAPS 0.63 (0.60-0.66), I2 0%**; WavLM 0.63 (0.60-0.66); HuBERT 0.61 (0.58-0.64); age+sex 0.52 (0.50-0.53).
- **Matching balance (#10).** Matched speakers per class: AVFAD 218, HUPA 154, PVQD 42, SVD 181, VOICED 51; retention healthy / pathological: 60/100%, 66/84%, 51/34%, 30/35%, 89/46%. Age SMD after matching at most +0.11 (SVD; +1.81 before); sex SMD 0.00 in every corpus.
- **Pooled model differences without PVQD:** eGeMAPS minus HuBERT +0.029 (+0.004, +0.055), p 0.026 (not adjusted); minus WavLM +0.020 (-0.007, +0.046), p 0.14.
- **Non-linear classifiers (S4)**, Holm-significant besides the HUPA result: SVM on WavLM in AVFAD +0.07 over LR (Holm p 0.0001); boosting on age+sex in SVD -0.07. Check whether draft 7 reported these.
- **Window durations (#21).** All AVFAD, HUPA, PVQD and VOICED windows are 1 s. In SVD, 409 of 1,117 windows are shorter than 1 s (234 healthy, 175 pathological; minimum 0.50 s; 246 below 0.8 s). 74 windows have more than 16,000 samples (corpus not printed: check). The paper's "one 1-s /a/ per speaker" must be qualified.
- **Global duplicate screen (#2).** No identical windows and no cross-corpus candidate pair. Two within-PVQD spectral candidates, not identical: PT006/PT078 (cosine 0.9988, both F 54) and **PT007/PT070 (cosine 1.0000, F 36/37)**. These need listening: possibly the same speaker recorded twice.

## 4. Open before rewriting the paper

1. PVQD matched eGeMAPS minus age+sex sits on its Holm threshold (p 0.00415 vs cut-off 0.00417, MC SE 0.0005): rerun this one comparison with 200,000 replicates, or report PVQD as not significant.
2. Listen to PVQD PT007/PT070 and PT006/PT078.
3. Identify the 74 windows above 16,000 samples (corpus, length).
4. Draft 7 line 188 ("fixed before the results were examined") still needs the round-2 wording (#36).

## 5. Notebook 14 (checks), and what follows

1. **PVQD, matched eGeMAPS minus age+sex:** with 200,000 new replicates p = 0.00352 (MC SE 0.00013), below its Holm threshold 0.00417; Holm-adjusted p = 0.042. The difference is therefore significant after Holm in **four** corpora (AVFAD, HUPA, PVQD, SVD), not in VOICED.
2. **74 windows over 16,000 samples:** all have exactly 16,001 samples (one extra sample, 0.06 ms; HUPA 5, SVD 69). Negligible; the paper can say windows of 1 s (16,000 or 16,001 samples) or leave it out.
3. **PVQD candidate pairs:** listening confirmed the same speaker in both pairs (PT006/PT078, PT007/PT070). Excluded in v3.2; all numbers above must be refreshed after the rerun (changes expected to be small and limited mainly to PVQD).

## 6. Final numbers after v3.2 (PT078, PT070 removed; rerun 05–13, checked 2026-12-18)

Checks: no errors in any notebook; 2,488 speakers (PVQD 204 = 82 H / 122 P); features reused from the hashed cache (no recomputation); new RUN_ID c8b615da9b73d03a; 126 configurations, 67,298 prediction rows (= 67,354 − 2 × 28 PVQD configurations); exact matched AUC check passed (max diff 0.0016); no borderline Holm flag; global duplicate screen now finds no pair; 06 and 07 pooled values identical (0.664 / 0.519 / 0.723).

| Quantity | v3.1 | v3.2 (final) |
|---|---|---|
| PVQD eGeMAPS AUC all / matched | 0.728 / 0.697 | 0.731 / 0.698 |
| Pooled eGeMAPS all speakers | 0.69 (0.66–0.72), I² 48% | 0.69 (0.66–0.72), I² 49% |
| Pooled eGeMAPS matched | 0.66 (0.62–0.70), I² 53% | 0.66 (0.62–0.70), I² 52% |
| Pooled age+sex all / matched | 0.72 (0.52–0.86) / 0.52 | 0.72 (0.52–0.86) / 0.52 |
| Matched eGeMAPS − age+sex, PVQD | +0.156, p 0.0041, Holm 0.0498 (borderline) | +0.158, p 0.0032, Holm 0.039 (not borderline) |
| Holm-significant matched eGeMAPS − age+sex | AVFAD, HUPA, SVD (+PVQD borderline) | AVFAD, HUPA, PVQD, SVD; not VOICED (p 0.13) |
| Pooled matched Δ eGeMAPS − age+sex | +0.142 (+0.091, +0.194), I² 70% | +0.143 (+0.092, +0.194), I² 69% |
| Pooled matched Δ eGeMAPS − WavLM / HuBERT | +0.011 (p 0.43) / +0.022 (p 0.075) | +0.012 (p 0.39) / +0.022 (p 0.078) |
| Δ eGeMAPS − HuBERT without PVQD | +0.029, p 0.026 | +0.029, p 0.027 |
| HSA matched eGeMAPS / WavLM / HuBERT / age+sex | 0.59 / 0.67 / 0.62 / 0.50 | 0.59 / 0.67 / 0.61 / 0.50 |
| HSA eGeMAPS − age+sex (matched) | +0.09, Holm 0.055 | +0.095, Holm 0.055 |
| Site-controlled pooled eGeMAPS | 0.63 (0.60–0.66), I² 0% | 0.63 (0.60–0.66), I² 0% |
| Groups (matched, pooled) | neuro 0.73, org 0.64, func 0.70, malig 0.55 | unchanged (0.726, 0.639, 0.700, 0.553) |
| Pooled adjusted OR eGeMAPS | 2.05 | 2.05 (1.73–2.44); PVQD 2.91 |
| Within-corpus PVQD eGeMAPS nb (nested CV) | 0.790 | 0.774 (duplicates had inflated it) |
| LTAS spread between corpora / inside | 9.1 / 0.9 dB | 9.1 / 1.0 dB |
| Severity partial rho, eGeMAPS HUPA / PVQD | 0.335 / 0.426 | 0.335 / 0.427 |
| S4 Holm-significant | SVM-WavLM AVFAD, HGB-eGeMAPS HUPA, HGB-age+sex SVD | same (+0.069, +0.074, −0.067) |

Notebook 14's refined PVQD p (0.00352) refers to the v3.1 data and is superseded by the v3.2 value above.
