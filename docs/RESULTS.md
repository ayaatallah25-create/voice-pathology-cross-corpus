# Main results (aggregate values only)

Primary analysis: 4-kHz band, eGeMAPS, logistic regression, leave-one-corpus-out (LOCO). AUC with 95% CI.

| Test corpus | Healthy / pathological | eGeMAPS, all speakers | eGeMAPS, age/sex-matched | Age + sex only, all | Age + sex only, matched |
|---|---|---|---|---|---|
| AVFAD | 362 / 219 | 0.72 (0.68–0.76) | 0.71 (0.66–0.76) | 0.50 (0.46–0.55) | 0.50 (0.45–0.56) |
| HUPA | 234 / 183 | 0.64 (0.59–0.69) | 0.64 (0.58–0.70) | 0.65 (0.59–0.70) | 0.51 (0.45–0.58) |
| PVQD | 82 / 124 | 0.73 (0.66–0.79) | 0.70 (0.56–0.82) | 0.79 (0.72–0.85) | 0.54 (0.40–0.66) |
| SVD | 607 / 510 | 0.70 (0.67–0.73) | 0.65 (0.58–0.71) | 0.89 (0.87–0.91) | 0.54 (0.48–0.60) |
| VOICED | 57 / 112 | 0.65 (0.56–0.73) | 0.60 (0.49–0.73) | 0.69 (0.60–0.77) | 0.52 (0.41–0.64) |
| Pooled (random effects) | 1,342 / 1,148 | 0.69 (0.66–0.72) | 0.67 (0.62–0.70) | 0.73 (0.53–0.86) | 0.52 (0.49–0.55) |

- Inside the corpora (nested CV), a confound alone (age and sex, recording site or recording level) exceeded the voice features in three of five corpora.
- Age/sex-adjusted odds ratio per SD of the eGeMAPS LOCO score, pooled: 2.05 (1.73–2.44).
- WavLM and HuBERT did not differ significantly from eGeMAPS on matched speakers.
- Detection rose with GRBAS grade (HUPA: 0.60 for G = 1, 0.74 for G ≥ 2; PVQD: 0.58 for G = 0, 0.85 for G ≥ 2); mild dysphonia was not detected better than by age alone.
- Decision thresholds did not transfer between corpora; local recalibration on 50 speakers gave balanced accuracy 0.57–0.65.
