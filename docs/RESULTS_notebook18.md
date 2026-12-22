# Results of notebook 18 (the decisive analysis), run1

Run once in Colab by the authors on 2026-12-22, after the sign-off commit `5958ce2` ("Analysis plan confirmed").
Notebook-05 run `c8b615da9b73d03a`. The plan is `ANALYSIS_PLAN_decisive.md`; its section 2 lists what had been seen
before the plan was fixed. There were no deviations.

**Outcome under the rule of section 6: "Voice supported", with the claim restricted to the corpora not flagged by
E6 (AVFAD, HUPA, SVD, VOICED).**

**Conventions:**
- Matched AUCs use the exact expectation over age-decade × sex matchings.
- Pooled values are REML with the modified Hartung–Knapp 95% CI. PI = 95% prediction interval.
- Only H1 and H2 are tests. Everything else is descriptive.

**Checks:** 2,488 speakers; the notebook-05 eGeMAPS AUCs are reproduced exactly (largest difference 0); no undefined
bootstrap replicates in E4 or in the retraining bootstrap.

## The two planned tests

| Test | Estimate (95% CI) | p | Holm p | PI | I² |
|---|---|---|---|---|---|
| H1: SOURCE features, matched pooled AUC, five corpora | 0.689 (0.605–0.762) | 0.004 | 0.008 | 0.470–0.847 | 79% |
| H2: eGeMAPS − age+sex, matched, trained and tested on the site-restricted sets only | +0.091 (0.026–0.157) | 0.021 | 0.021 | +0.003 to +0.180 | 0% |

Without PVQD, the one corpus flagged by E6, H1 is 0.686 (0.566–0.785). H2 never used PVQD.

## Sets

| Set | Healthy | Patients | Expected matched pairs |
|---|---|---|---|
| AVFAD | 362 | 219 | 218 |
| HUPA | 234 | 183 | 154 |
| PVQD | 82 | 122 | 42 |
| SVD | 607 | 510 | 181 |
| VOICED | 57 | 112 | 51 |
| AVFAD-HSA | 82 | 203 | 78 |
| SVD same-day | 127 | 114 | 30 |

The SVD same-day subset met the inclusion rule, so the fallback was not used.

## E3. Permuted labels

Mean pooled matched AUC 0.4995 (2.5–97.5 percentiles 0.473–0.532; threshold 0.52), so the pipeline shows no leakage.
On all speakers the mean is 0.547: the age-bin mix alone gives this much, as the plan expected.

## E1. Feature groups

Matched pooled AUC:

| Group | (a) five corpora | (b) site-restricted sets |
|---|---|---|
| SOURCE (20) | 0.689 (0.605–0.762) | 0.631 (0.566–0.691) |
| SPECTRAL/LEVEL (44) | 0.647 (0.572–0.716) | 0.619 (0.556–0.678) |
| FORMANT (18) | 0.595 (0.556–0.633) | 0.557 (0.469–0.642) |
| TEMPORAL (6) | 0.623 (0.585–0.660) | 0.583 (0.487–0.672) |
| All eGeMAPS (88) | 0.664 (0.606–0.717) | 0.622 (0.558–0.681) |
| Age and sex | 0.519 (0.497–0.540) | 0.506 (0.487–0.525) |

| Paired difference | (a) | (b) |
|---|---|---|
| SOURCE − SPECTRAL/LEVEL | +0.040 (−0.021 to +0.102) | +0.013 (−0.043 to +0.070) |
| SOURCE − age+sex | +0.167 (0.078–0.256) | +0.123 (0.059–0.188) |

- SOURCE per corpus: AVFAD 0.77, HUPA 0.64, PVQD 0.70, SVD 0.67, VOICED 0.63. At the single hospital AVFAD-HSA it is
  0.61 (0.53–0.69), against 0.77 in all of AVFAD.
- **The contrast does not favour SOURCE.** The data do not show that source features transfer better than spectral
  ones.
- **TEMPORAL is above chance, which the plan did not expect** ("almost constant on 1-s vowel windows"). Window length
  cannot be the whole reason: all AVFAD and HUPA windows last 1 s and TEMPORAL still reaches 0.64 and 0.63 there. The
  cause was not examined.

## E2. Corpus identification from healthy speakers

| Features | Macro AUC (95% CI) |
|---|---|
| SOURCE | 0.826 (0.807–0.846) |
| SPECTRAL/LEVEL | 0.936 (0.924–0.948) |
| FORMANT | 0.844 (0.825–0.864) |
| TEMPORAL | 0.727 (0.707–0.747) |
| All eGeMAPS | 0.949 (0.937–0.960) |
| Age and sex | 0.688 (0.668–0.710) |

SPECTRAL/LEVEL carries the most corpus information, as expected. SOURCE carries less, but far from none.

## E4. Training and testing on the site-restricted sets only

| Test set | eGeMAPS AUC | Age+sex AUC | Difference (95% CI) |
|---|---|---|---|
| HUPA | 0.575 | 0.510 | +0.065 (0.008–0.126) |
| AVFAD-HSA | 0.605 | 0.497 | +0.108 (0.033–0.183) |
| VOICED | 0.630 | 0.527 | +0.103 (−0.002 to +0.206) |
| SVD same-day | 0.644 | 0.495 | +0.149 (0.016–0.271) |
| **Pooled** | **0.600 (0.535–0.661)** | – | **+0.091 (0.026–0.157)** |

Sensitivity (descriptive):

| Variant | Pooled difference (95% CI) |
|---|---|
| Without AVFAD-HSA | +0.074 (−0.029 to +0.177) |
| Without the SVD subset | +0.097 (−0.030 to +0.225) |
| Without VOICED | +0.087 (−0.009 to +0.183) |
| Full SVD instead of the subset | +0.092 (0.039–0.145) |
| Tier A only, two transfers | +0.120 (−0.497 to +0.736) |

The estimate is stable (+0.07 to +0.10) when one set is dropped, but every three-set interval includes 0.

Secondary, PVQD fully removed (AVFAD, HUPA, SVD, VOICED; a confirmatory re-run): eGeMAPS − age+sex +0.141
(0.096–0.186), WavLM +0.128 (0.006–0.251), HuBERT +0.111 (0.045–0.177).

## E5. Matching schemes

Pooled matched AUC of the primary eGeMAPS model: decade × sex 0.664, overlap weights 0.661, caliper ±3 years 0.661,
caliper ±5 years 0.662. The largest difference is 0.003 (limit 0.03), so no limitation is triggered. The largest
remaining age SMD falls from 0.107 (decade, SVD) to 0.021 (±3 years) and 0.000 (overlap weights).

## E6. Silence-only channel test

- **PVQD: flagged.** AUC 0.702 (0.624–0.776) from silence alone (78 healthy, 96 patients).
- **All other sets: not testable.** Too few speakers have 150 ms of silence around the vowel. HUPA and SVD have
  almost none; AVFAD has 107 healthy but 9 patients; VOICED has 7 and 8.
- The absence of a flag in these corpora is therefore **not** evidence that their classes share a channel.

## Retraining bootstrap (200 replicates)

- E1 SOURCE matched pooled AUC: median 0.685 (0.641–0.718).
- E4 eGeMAPS − age+sex, mean over sets: median +0.083 (0.029–0.147).

These intervals measure training-sample variation only.

## What the paper may and may not say

**May:** a modest signal of voice pathology in a sustained /a/ transfers across corpora beyond age and sex, and it
remains, smaller, when training and testing are limited to sets that reduce site and session differences.

**Must also say:**
- H2 depends on having all four sets; no three of them are enough on their own.
- The channel was tested directly only in PVQD, and there it differed between the classes.
- VOICED does not document where each class was recorded, and "same day" in SVD does not prove "same room".
- For a new corpus the prediction interval of H1 includes chance, and that of H2 starts at almost 0.

**May not:** "independent of the recording channel", "source features transfer better than spectral features", or any
claim of diagnostic use.
