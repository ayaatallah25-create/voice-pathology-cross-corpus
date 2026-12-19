# Results of notebooks 16 and 17 on the v3.2 data (revision v3.3), compared with draft 9

Run in Colab on 2026-12-20 by the authors, notebook-05 run `c8b615da9b73d03a`.

**Checks:**
- 2,488 speakers and PVQD 204 (asserted).
- The refitted baseline reproduces notebook 05: max |ΔAUC| is 0 for eGeMAPS, 2.5e-5 for WavLM and 1.6e-4 for HuBERT, with the same C everywhere.
- LEACE residual correlation 3e-11; balanced weights exact.

**Run status:**
- Notebook 16 is complete.
- Notebook 17 sections 1–3 are complete.
- Section 4 stopped on an undefined matched AUC in a small site (fixed in v3.3.1, see `REVISION_v3.md`).
- Section 5 has not run yet.

Draft 9 numbers come from the December run on the pre-v3.2 data: PVQD n = 206, 500 random matchings.
Pooling is REML with Hartung–Knapp in both.

## Mitigation (notebook 16, eGeMAPS)

| Quantity | Draft 9 | v3.3 |
|---|---|---|
| Pooled matched AUC, baseline / norm+weight | 0.66 / 0.67 | 0.66 (0.61–0.71) / 0.67 (0.60–0.73) |
| norm+weight − baseline, matched | +0.007 (−0.006 to +0.019), p = 0.21 | +0.004 (−0.009 to +0.018), p = 0.42; PI −0.020 to +0.029 |
| Other methods − baseline, matched | −0.015 to +0.011; LEACE −0.05 (−0.13 to +0.02) | match +0.007, weight +0.010, norm −0.017, +pc +0.010; LEACE −0.055 (−0.130 to +0.020) |
| norm+weight − baseline, all speakers | −0.04 (SVD 0.70→0.58, PVQD 0.73→0.65) | −0.039 (−0.114 to +0.036); SVD 0.70→0.58, PVQD 0.73→0.65 |
| Adjusted OR per SD, norm+weight | 2.08 | 2.09 (1.50–2.92) |
| Shortcut gap, baseline → norm+weight | +0.028 → −0.019 | +0.028 → −0.019 |
| Mean signed ρ (score, age), healthy | 0.16 → −0.08 | 0.159 → −0.079 |
| Per-corpus ρ, norm+weight | PVQD −0.22, SVD −0.18, HUPA +0.14 | PVQD −0.22, SVD −0.18, HUPA +0.14 |
| Mean \|ρ\|, baseline → norm+weight | 0.16 (0.10–0.23) → 0.13; Δ −0.02 (−0.13 to +0.09) | 0.159 (0.102–0.231) → 0.136; Δ −0.022 (−0.127 to +0.095) |
| Mean \|ρ\|, normative residuals alone | 0.35 | 0.353 |
| Sex dependence, LEACE | 0.09 → 0.20 | 0.092 → 0.196 |
| SSL: Δ mean \|ρ\|, norm+weight | "reliably less age dependent" | WavLM −0.143 (−0.183 to −0.037); HuBERT −0.092 (−0.143 to −0.003) |
| AVFAD-HSA matched, baseline | 0.59 (eGeMAPS), 0.67 (WavLM) | 0.590 (0.519–0.663), 0.671 (0.607–0.737) |

**New in v3.3:** HuBERT norm+weight − baseline on matched speakers is +0.020 (0.000 to 0.039, p = 0.049).
This is one of 32 pooled comparisons made without correction for multiplicity, so it is not a finding.

**Do not report:** "age R2 from features". It is the out-of-corpus R² of a ridge model, and it is strongly
negative (down to −9) because of the shift between corpora. It does not measure how much age the features
carry.

## Voice versus age and sex (notebook 17, sections 2–3)

| Quantity | Draft 9 | v3.3 |
|---|---|---|
| Matched eGeMAPS − age+sex, pooled | +0.15 (+0.08 to +0.21), p = 0.003 | +0.143 (+0.080 to +0.207), p = 0.003; **PI −0.014 to +0.300** |
| Per corpus | AVFAD +0.21, HUPA +0.13, PVQD +0.16, SVD +0.11, VOICED +0.08 | AVFAD +0.212, HUPA +0.128, PVQD +0.158, SVD +0.111, VOICED +0.079 (CI includes 0 only in VOICED) |
| Without PVQD | – | +0.140 (+0.050 to +0.230); PI −0.105 to +0.385 |
| WavLM / HuBERT − age+sex, matched | – | +0.132 (0.066–0.199) / +0.124 (0.052–0.197) |
| Held-out D+V − D, matched, eGeMAPS | +0.12 (+0.06 to +0.18), p = 0.005; significant in 3 corpora | +0.114 (+0.055 to +0.173), p = 0.006; CI > 0 in 4 corpora (PVQD now +0.093, 0.020–0.169) |
| Held-out D+V − D, matched, WavLM / HuBERT | +0.12 / +0.12 | +0.117 / +0.119 |
| Held-out D+V − D, all speakers | +0.05 (−0.06 to +0.16); SVD −0.07 | +0.050 (−0.061 to +0.161); SVD −0.069 |

## Conclusions

- Draft 9's mitigation and held-out conclusions survive the v3.2 data and the exact estimator almost
  unchanged. They can be reported, but as a **re-run**, not as pre-specified tests.
- The one change in substance concerns the held-out D+V − D difference, which is now positive in four corpora
  instead of three. The fourth is PVQD, whose classes come from different sites.
- **The prediction intervals are new information.** For a new corpus, the matched advantage of the voice over
  age and sex may be near zero (PI −0.01 to +0.30; without PVQD −0.11 to +0.39). The paper should say this.
- None of these results separates a voice signal from a recording-channel signal. That is the question of
  `ANALYSIS_PLAN_decisive.md`.
