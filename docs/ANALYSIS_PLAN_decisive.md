# Analysis plan: is the residual cross-corpus signal voice or recording channel?

**Status: DRAFT, not confirmed by the authors. Nothing in sections 3–6 has been run.**
The authors confirm the plan by editing the items marked **[CONFIRM]** and committing the file with the
message `Analysis plan confirmed`. The commit date is the record that the plan came before the results.
Notebook 18, which carries out the plan, is written only after that commit. Any later change goes to
"Deviations" at the end, with its date and reason. Silent edits are not allowed.

Data: revision v3.2 (2,488 speakers; PVQD 204), notebook-05 run `c8b615da9b73d03a`, features `*_nb_v6.npz`
(4-kHz band, −25 dBFS), logistic regression with C chosen by inner leave-one-corpus-out (LOCO), exactly as
notebook 05.

## 1. Why this plan

The v3.2 results show that the voice model keeps a cross-corpus signal after age/sex matching.
- eGeMAPS matched pooled AUC: 0.66 (0.62–0.70).
- Matched eGeMAPS − age+sex: +0.143 (0.092–0.194).

The paper cannot yet say what this signal is. Two readings fit the numbers equally well:

- **Voice:** a phonatory abnormality that transfers across corpora.
- **Channel:** a recording difference between how patients and controls were recorded inside each corpus
  (room, microphone, protocol, session).

Matching on age and sex does not separate these two readings. This plan is the experiment that can.

## 2. What the authors have already seen (so it cannot be called pre-specified)

- AVFAD-HSA matched: eGeMAPS 0.59, WavLM 0.67 (Holm p = 0.055).
- Site-controlled pooled estimate: 0.63 (0.60–0.66).
- Within-corpus PVQD eGeMAPS AUC: 0.774.
- LOCO without PVQD: run in December 2026 on the pre-v3.2 data (notebook `14_review_checks`, scenario d, not in
  this repository).
- Mitigation results: draft 9, and notebook 16 v3.3 once it is run.

Results that only repeat these analyses are reported as **confirmatory re-runs**, not as tests planned in advance.
Everything in sections 3–5 is new.

## 3. Experiments

### E1. Source versus spectral/level features (primary)

eGeMAPS v02 functionals are split by name into four groups. Every feature is in exactly one group, and
notebook 18 asserts that the four groups cover all 88 features.

| Group | Features (name prefix) | Reasoning |
|---|---|---|
| SOURCE | `F0semitoneFrom27.5Hz`, `jitterLocal`, `shimmerLocaldB`, `HNRdBACF`, `logRelF0-H1-H2`, `logRelF0-H1-A3` | Phonation: periodicity, perturbation, glottal source. Least sensitive to the microphone and the room. |
| SPECTRAL/LEVEL | `loudness`, `equivalentSoundLevel`, `spectralFlux`, `mfcc`, `alphaRatio`, `hammarbergIndex`, `slope` | Spectral envelope and level. Most sensitive to the channel. |
| FORMANT | `F1…`, `F2…`, `F3…` (frequency, bandwidth, amplitude) | Vocal tract. Reported only. |
| TEMPORAL | `loudnessPeaksPerSec`, `VoicedSegments…`, `MeanVoicedSegment…`, `StddevVoicedSegment…`, `MeanUnvoicedSegment…`, `StddevUnvoicedSegment…` | Almost constant on 1-s vowel windows. Reported only. |

For each group, a LOCO model is trained with the notebook-05 design (all training speakers, inner choice of C).

Evaluation sets:
- **(a)** Age/sex-matched test speakers of all five corpora, using the exact expected matched AUC.
- **(b)** Sets where one site recorded both classes: AVFAD-HSA, HUPA, SVD and VOICED.
  **[CONFIRM]** from the documentation of each corpus that its two classes were recorded at one site.
  PVQD is excluded from set (b).

Endpoints:
- **E1-primary:** pooled matched AUC of SOURCE on set (a). Test H1: AUC > 0.5.
- **E1-contrast:** paired difference SOURCE − SPECTRAL/LEVEL on the same matched speakers, per corpus and pooled.

Limitation, stated in advance: pathology also changes spectral tilt (for example, a breathy voice raises
H1–H2 and lowers the alpha ratio). A SPECTRAL/LEVEL signal is therefore not proof of a channel effect. The
decision rule in section 5 uses the two groups together and does not treat either one alone as proof.

### E2. Corpus identification from healthy speakers only

Using healthy speakers only, a multinomial logistic regression predicts the corpus. It uses stratified
5-fold CV with C fixed at 0.1 **[CONFIRM]**. It is run once per feature group of E1 and once on all eGeMAPS.

- Endpoint: macro one-vs-rest AUC for corpus identity, per group.
- Purpose: to measure how much channel/corpus information each group carries when pathology plays no part.

The expected pattern under the channel reading: high corpus identity for SPECTRAL/LEVEL, low for SOURCE.

### E3. Negative control: labels permuted within cells

Labels are permuted within corpus × 10-year age bin × sex cells. The full eGeMAPS LOCO pipeline then runs on
the permuted labels, including the inner choice of C and matched scoring. This is repeated 100 times.

- Expected result: pooled matched AUC ≈ 0.5.
- The 2.5–97.5 percentiles give the pipeline's empirical null.
- A mean above 0.53 **[CONFIRM threshold]** means leakage. If that happens, no other result of this plan is
  interpreted until the cause is found.

### E4. Retraining without the confounded sites

- **E4-primary:** LOCO among the single-site sets only: HUPA, SVD and VOICED, with AVFAD-HSA as a fourth
  corpus. **[CONFIRM: with or without AVFAD-HSA]** PVQD and the other AVFAD sites are out of both training and
  testing. Endpoint: pooled matched paired difference, eGeMAPS − age+sex. Test H2: difference > 0.
- **E4-secondary:** LOCO on AVFAD, HUPA, SVD and VOICED (PVQD fully removed), for all four feature sets.
  This repeats an analysis already seen on older data (section 2), so it is a confirmatory re-run.

### E5. Matching sensitivity

Matching uses exact sex and age calipers of ±3 and ±5 years: 1:1 greedy nearest-neighbour matching without
replacement, averaged over 200 random patient orders. As a third option, overlap weights from a logistic
propensity model (age, age², sex) are fitted inside each test corpus.

- Endpoint: pooled matched AUC of the primary eGeMAPS model under each scheme, next to the decade matching of
  v3.2.
- Also reported: standardized mean differences for age and sex after each scheme.

## 4. Statistics (all experiments)

- **Per-corpus AUCs:** class-stratified speaker bootstrap. Matched AUCs use exact inclusion weights
  (notebook 05 helpers).
- **Paired differences:** centred bootstrap test with 20,000 replicates; each p-value is reported with its
  Monte Carlo SE.
- **Pooling across corpora:** REML with Hartung–Knapp 95% CI (primary), a 95% prediction interval, and
  DerSimonian–Laird for comparison.
- Every pooled result is reported with and without PVQD, apart from sets that already exclude PVQD.
- **Multiplicity:** H1 and H2 form one Holm family of two. Everything else is descriptive, with no
  significance claims.
- **Uncertainty from training:** as notebook 17 section 5, for the E1-primary and E4-primary models only
  (100 retraining replicates **[CONFIRM]**).

## 5. Decision rule (fixed before running)

| Outcome | Condition | What the paper may claim |
|---|---|---|
| **Voice supported** | E3 null mean ≤ 0.53; H1 rejected (SOURCE matched AUC > 0.5 after Holm); H2 rejected (E4-primary difference > 0 after Holm); and the SOURCE − SPECTRAL/LEVEL contrast is not significantly negative | A modest phonatory signal transfers across corpora beyond age, sex and recording site |
| **Channel dominant** | E3 passes, and either H1 is not rejected while SPECTRAL/LEVEL > SOURCE (paired 95% CI excludes 0), or H2 is not rejected | The residual signal cannot be separated from the recording channel; the paper becomes an audit and a negative result |
| **Inconclusive** | Anything else | Report bounds only. Do not submit until a corpus with both classes from one site and protocol (for example Bridge2AI-Voice, if its suitability is confirmed) gives an independent test |

E5 does not change the decision. If the caliper or overlap estimates differ from decade matching by more than
0.03 AUC, the paper reports this as a limitation of the matching.

## 6. Outputs

- Notebook `18_decisive.ipynb` writes to `results/18_decisive_v3`, with parts keyed by the notebook-05
  run id.
- It runs once. If it is run again after a code fix, both runs are kept and listed under Deviations.

## Deviations

(none yet)
