# Analysis plan: is the residual cross-corpus signal voice or recording channel?

**Status: decisions fixed on 2026-12-20, SVD and VOICED evidence, statistics and decision rule revised on 2026-12-22; awaiting the authors' sign-off. No experiment of section 4 has been run on the study data.** Notebook 18 has been tested on synthetic data only.

**Who decided:**
- At the authors' request, Claude (acting as methods supervisor) checked the corpus documentation and fixed the
  open items. The reason for each decision is given where it appears.
- To sign off, the authors change the status line to "CONFIRMED on <date> by A. Atallah and A. N. Nasret" and
  commit with the message `Analysis plan confirmed`.

**Order of work:**
- Notebook 18, which carries out the plan, is run only after that commit is on GitHub. The GitHub date is the
  public record that the plan came before the results.
- Any later change goes to "Deviations" at the end, with its date and reason. Silent edits are not allowed.

**Data and model:**
- Revision v3.2: 2,488 speakers, PVQD 204.
- Notebook-05 run `c8b615da9b73d03a`.
- Features `*_nb_v6.npz`: 4-kHz band, −25 dBFS.
- Logistic regression with C chosen by inner leave-one-corpus-out (LOCO), exactly as notebook 05.

## 1. Why this plan

The v3.2 data, analysed with notebooks 05, 16 and 17 (revision v3.3.1), show that the voice model keeps a
cross-corpus signal after age/sex matching (REML, Hartung–Knapp 95% CI; PI = 95% prediction interval):
- eGeMAPS matched pooled AUC: 0.66 (0.61–0.71).
- Matched eGeMAPS − age+sex: +0.143 (0.080–0.207); PI −0.014 to +0.300.
- Held-out added value of the voice over age and sex, matched: +0.114 (0.055–0.173).

The paper cannot yet say what this signal is. Two readings fit the numbers equally well:

- **Voice:** a phonatory abnormality that transfers across corpora.
- **Channel:** a recording difference between how patients and controls were recorded inside each corpus
  (room, microphone, protocol, session).

Matching on age and sex does not separate these two readings. This plan is the experiment that can.

## 2. What the authors have already seen (so it cannot be called pre-specified)

All of the following were seen before this plan was fixed. Full numbers are in
`docs/RESULTS_v3.3_notebooks16_17.md`.

- **Pooled LOCO results** (notebook 05/06): all and matched AUCs, per corpus and pooled, for eGeMAPS, WavLM and
  HuBERT; the age+sex, site and level baselines.
- **Without PVQD:**
  - The PVQD test fold omitted from pooling (notebook 17): matched eGeMAPS − age+sex +0.140 (0.050–0.230).
  - LOCO retrained without PVQD: run in December 2026 on the pre-v3.2 data (notebook `14_review_checks`,
    scenario d, not in this repository).
- **Single sites** (notebook 17, section 4):
  - AVFAD-HSA matched, eGeMAPS 0.590; eGeMAPS − age alone +0.095 (0.020–0.169).
  - AVFAD-HSA matched, WavLM 0.671; WavLM − age+sex +0.175.
  - PVQD-LA (10 matched pairs) is descriptive only.
- **SVD recording dates** (section 3): seen on 2026-12-22 and used to choose the SVD subset. No model score was
  looked at for that subset.
- **Other single-site and within-corpus results:**
  - Site-controlled pooled estimate: 0.63 (0.60–0.66).
  - Within-corpus PVQD eGeMAPS AUC: 0.774.
- **Mitigation** (notebook 16): seven training-side methods. None changed the matched AUC (norm+weight − base
  +0.004, −0.009 to +0.018).
- **Age dependence and held-out added value** (notebook 17, sections 1–3), and the retraining bootstrap (section
  5).

Not seen:
- the feature-group models (E1);
- corpus identification (E2);
- the permutation control (E3);
- any model trained only on the site-restricted sets (E4-primary);
- caliper and overlap-weight matching (E5);
- the silence-only channel test (E6).

Results that only repeat the analyses above are reported as **confirmatory re-runs**, not as tests planned in
advance.

## 3. Which corpora recorded both classes at one site (checked 2026-12-20 and 2026-12-22)

| Corpus | Tier | What the documentation says |
|---|---|---|
| HUPA | **A** | **Site:** all participants were recorded at Hospital Universitario Príncipe de Asturias, in one acoustically treated room, "following identical conditions for all participants". **Chain:** Kay CSL 4300B, Shure SM48 at 15 cm and 45°, fixed gain. **Source:** Puerta-Acevedo et al., *Data in Brief* 2026, section 4.3; Zenodo 17704572. |
| AVFAD-HSA | **A** | **Chain:** one recording chain for the whole database: Behringer ECM 8000 on a tripod at 30 cm, Presonus AudioBox, 48 kHz. **Site:** controls were recruited partly at the hospitals. HSA is one "Visit place" in the metadata, holding both classes. **Source:** Jesus et al., IntechOpen 2017, section 2. |
| VOICED | **B** | **Chain:** one device and protocol for all speakers: Samsung Galaxy S4 with Vox4Health, 20 cm, 45°, quiet room, the same noise filter. **Site:** recordings were made at the Federico II hospital ambulatories **or** at the ICAR-CNR medical room. Neither paper on the study says which group was recorded where, and the two per-speaker info files checked have no place or date field. **Source:** Cesari et al., *Comput. Electr. Eng.* 2018, section 3; Cesari et al., *BioMed Res. Int.* 2018, section 5.1; PhysioNet. |
| SVD | **C** | **Chain:** Kay CSL 4300B, beyerdynamic NEM 192.15 condenser neckband microphone, 50 kHz. **Site:** at least two places. For the 534 healthy speakers and 534 patients analysed by the database author, recordings were made in the examination room of the "Klinische Phonetik" unit at the Caritas clinic St. Theresia **and** in a sound-treated van ("Audiomobil") used mainly for hearing tests of Deutsche Steinkohle AG staff. The clinic room was used for both classes. The author states that acoustic conditions were comparable. Which speakers were recorded in the van is not stated. **Source:** Pützer, *PHONUS* 13, 2008, chapter with sections 2.1–2.2.2 (pp. 63–65). **Dates:** see below. |

- **Tier A:** one place and one recording chain for both classes, documented.
- **Tier B:** one recording chain, but where each class was recorded is not documented.
- **Tier C:** one recording chain, more than one place, and the classes mostly recorded on different days.
- PVQD and the other AVFAD sites are excluded: their classes come mostly from different sites.

**SVD recording dates** (`scripts/svd_recording_dates.py`; metadata only, the 2,043 sessions with released audio):
- 78% of healthy sessions fall on days without any patient session. About 2% would be expected by chance.
- 79% of patient sessions fall on days without any healthy session. About 9% would be expected by chance.
- The two classes were therefore recorded largely in separate batches. The dates do not show the place, so a link
  between the healthy batches and the van is likely but not proven.
- The metadata file lists 182 more healthy sessions (ids above 2611). The public Zenodo archive holds no audio for
  them, so they are left out here and were never part of the study.

**SVD same-day subset:** speakers whose study session took place on a day with at least one healthy and at least one
patient session with released audio. Same day does not prove same room, but it removes the batch difference.
- Applying the speaker selection of notebook 03 to the metadata gives 132 healthy speakers and 133 patients, and 32
  expected age/sex-matched pairs. Files that are too short lower these numbers slightly.
- `master_a5.csv` does not store the session id. Notebook 18 recovers it from speaker, type, age and diagnosis. On
  the metadata this returns the session chosen by notebook 03 for all 1,232 selected speakers.

**What this means for the design:**
- Tier A alone gives only two corpora, which is too few to pool.
- The site-restricted analyses therefore use four sets: HUPA, AVFAD-HSA, VOICED and the SVD same-day subset. Full
  SVD is not treated as a single-site corpus. Every pooled result is repeated on Tier A alone
  (descriptive).
- E6 adds a direct test of the channel that does not rely on documentation.

## 4. Experiments

### E1. Source versus spectral/level features (primary)

The eGeMAPS v02 functionals are split into four groups by name, as in the table below:
- The rules are applied in the order TEMPORAL, FORMANT, SOURCE, SPECTRAL/LEVEL.
- Notebook 18 asserts that every one of the 88 features falls in exactly one group, and that each group has the
  size given in the table.

| Group | Name rule | n | Reasoning |
|---|---|---|---|
| TEMPORAL | `loudnessPeaksPerSec`, `VoicedSegmentsPerSec`, `MeanVoicedSegmentLengthSec`, `StddevVoicedSegmentLengthSec`, `MeanUnvoicedSegmentLength`, `StddevUnvoicedSegmentLength` | 6 | Almost constant on 1-s vowel windows. Reported only. |
| FORMANT | starts with `F1`, `F2`, `F3` | 18 | Vocal tract. Reported only. |
| SOURCE | starts with `F0semitoneFrom27.5Hz`, `jitterLocal`, `shimmerLocaldB`, `HNRdBACF`, `logRelF0-H1-H2`, `logRelF0-H1-A3` | 20 | Phonation: periodicity, perturbation, glottal source. Less sensitive to the channel. |
| SPECTRAL/LEVEL | starts with `loudness_sma3`, `equivalentSoundLevel`, `spectralFlux`, `mfcc`, `alphaRatio`, `hammarbergIndex`, `slope` | 44 | Spectral envelope and level. Most sensitive to the channel. |

For each group, a LOCO model is trained with the notebook-05 design: all training speakers, inner choice of C.

**Evaluation sets:**
- **(a)** Age/sex-matched test speakers of all five corpora, scored with the exact expected matched AUC.
- **(b)** The four site-restricted sets of section 3. All four are pooled, and Tier A is reported alone.

**Endpoints:**
- **E1-primary:** pooled matched AUC of SOURCE on set (a). Test H1: AUC ≠ 0.5, two-sided. The claim needs
  AUC > 0.5.
- **E1-contrast:** paired difference SOURCE − SPECTRAL/LEVEL on the same matched speakers, per corpus and
  pooled.

**Limitations stated in advance:**
- **Pathology also changes spectral tilt.** For example, a breathy voice raises H1–H2 and lowers the alpha ratio.
  A SPECTRAL/LEVEL signal is therefore not proof of a channel effect.
- **SOURCE is not free of the channel.** Background noise lowers HNR and shimmer.
- **The groups differ in size:** 20 against 44 features.

For these reasons the decision rule (section 6) uses the groups together with E2 and E6, never one group alone.

### E2. Corpus identification from healthy speakers only

**Model:**
- Healthy speakers only. A multinomial logistic regression with balanced class weights predicts the corpus.
- Stratified 5-fold CV. C is chosen by an inner 5-fold CV over {0.001, 0.01, 0.1, 1}.
- Run once per feature group of E1, once on all eGeMAPS, and once on age and sex alone (reference).

**Endpoint and purpose:**
- Endpoint: macro one-vs-rest AUC for corpus identity.
- Purpose: to measure how much corpus information each group carries when pathology plays no part.
- Expected pattern under the channel reading: high corpus identity for SPECTRAL/LEVEL, low for SOURCE.

**Decision on C:** C is chosen by inner CV, not fixed at 0.1. A fixed C would favour whichever group it happens
to suit (20 against 44 features), and inner CV costs little.

**Limitation:** corpus is confounded with language, because the vowel /a/ differs between languages, mostly in
its formants. Corpus identity is therefore not pure channel.

### E3. Negative control: labels permuted within cells

**Procedure:**
- Labels are permuted within cells of corpus × 10-year age bin × sex.
- The full eGeMAPS LOCO pipeline then runs on the permuted labels, including the inner choice of C and matched
  scoring.
- This is repeated 100 times.

**Expected result:**
- The pooled matched AUC should be about 0.5. The 2.5–97.5 percentiles give the pipeline's empirical null.
- The all-speaker AUC under permutation is also reported. It is expected to be above 0.5, because the cells keep
  each age bin's class mix, so it shows how much the age bin alone can give.

**Leakage rule:** a mean permuted matched AUC above **0.52** means leakage. If that happens, no other result of
this plan is interpreted until the cause is found.

**Why 0.52:**
- The standard error of the mean over 100 permutations is about 0.003, so 0.52 is far outside chance.
- A leak of 0.02 would already matter: it is about one seventh of the matched voice − age+sex difference (0.14).
- The earlier draft's threshold of 0.53 was looser than needed.

### E4. Retraining on the site-restricted sets

**E4-primary**
- **Design:** LOCO among HUPA, the SVD same-day subset, VOICED and AVFAD-HSA only. PVQD, the other AVFAD sites and
  the rest of SVD are out of both training and testing.
- **Fallback, fixed now:** if the SVD subset misses the inclusion rule of section 5, E4 runs without SVD.
- **Endpoint:** pooled matched paired difference, eGeMAPS − age+sex.
- **Test H2:** difference ≠ 0, two-sided. The claim needs a difference > 0.
- **Decision: AVFAD-HSA is included.**
  - Without it only three corpora remain, and a Hartung–Knapp interval with 2 degrees of freedom is too wide to
    answer the question.
  - AVFAD-HSA has been seen as a test set (section 2). The analysis is still new, because E4 changes the
    training data of every fold.

**E4-sensitivity** (descriptive)
- The same analysis without AVFAD-HSA, without SVD, without VOICED, and with full SVD in place of the subset.
- Tier A only, as two transfers: train on HUPA and test on AVFAD-HSA, then the reverse.

**E4-secondary**
- LOCO on AVFAD, HUPA, SVD and VOICED (PVQD fully removed), for all three feature sets.
- This repeats an analysis already seen on older data (section 2), so it is a confirmatory re-run.

### E5. Matching sensitivity

Two alternatives to the decade matching of v3.2 are compared:
- **Age calipers.** Exact sex, with age calipers of ±3 and ±5 years: 1:1 greedy nearest-neighbour matching
  without replacement, averaged over 200 random patient orders.
- **Overlap weights.** Weights from a logistic propensity model (age, age², sex), fitted inside each test
  corpus.

**Endpoint:** pooled matched AUC of the primary eGeMAPS model under each scheme, next to the decade matching of
v3.2.

**Also reported:** standardized mean differences for age and sex after each scheme.

### E6. Silence-only channel test (new; does not rely on documentation)

If patients and controls were recorded in different rooms or with different chains, this shows in the recording
itself, even where nobody speaks.

**Silence segments:**
- From each original file, before the 1-s vowel window is cut, the non-voiced segments are taken: frames more
  than 30 dB below the file's peak frame energy, at the start and at the end.
- A speaker enters only with at least 150 ms of such segments. Exclusions are counted per corpus and class.

**Features:**
- noise-floor level (dBFS), mean and SD;
- the long-term average spectrum of the silence, in 8 bands up to 4 kHz;
- spectral flatness.

**Model and endpoint:**
- Model: logistic regression with balanced weights, stratified 5-fold CV inside each corpus.
- Endpoint: AUC for the class label from silence alone, per corpus, with a bootstrap CI.

**Interpretation, fixed now:**
- A silence-only AUC whose CI lies above 0.60 in a corpus is evidence of a channel difference between the
  classes in that corpus. That corpus's single-site status is then reported as doubtful.
- Set (b) and the primary E4 analysis are **not** changed because of E6. The decision rule uses E6 only as stated in
  section 6.
- A corpus with too little silence (for example, files trimmed to the vowel) is reported as "not testable",
  with the reason.

## 5. Statistics (all experiments)

**Code and inclusion:**
- Estimators and code are those of notebooks 05, 16 and 17 v3.3.1. They are shared, not rewritten. The one addition
  is the modified Hartung–Knapp interval below.
- A site or corpus enters a matched analysis only with at least 15 speakers per class and at least 10 expected
  matched pairs.

**Estimation:**
- **Per-corpus AUCs:** class-stratified speaker bootstrap. Matched AUCs use exact inclusion weights (notebook 05
  helpers).
- **Paired differences:** centred bootstrap test with 20,000 replicates. Each p-value is reported with its Monte
  Carlo SE.
- **Pooling across corpora:** REML with the **modified** Hartung–Knapp 95% CI (t with k − 1 df, and the larger of the
  Hartung–Knapp and REML standard errors). H1, H2, the contrast and the decision rule use it.
  - Reason: with two to five similar corpora the unmodified interval can become far too narrow. In the synthetic test
    it gave 0.806 (0.806–0.806) for two corpora.
  - The unmodified interval, a 95% prediction interval and DerSimonian–Laird are reported next to it.
  - The published v3.3.1 result hardly changes: +0.143 ± 0.068 instead of ± 0.064.
- Every pooled result is reported with and without PVQD, apart from sets that already exclude PVQD.

**Multiplicity:** H1 and H2 form one Holm family of two. Everything else is descriptive, with no significance
claims.

**Uncertainty from training:** computed as in notebook 17 section 5, for the E1-primary and E4-primary models
only.
- **Decision: 200 retraining replicates**, the same number as notebook 17.
- That run took 14 minutes, so 200 is affordable, and the intervals stay comparable.

**Power of H2** (simulation before running; standard errors from notebook 17, scaled to 32 pairs for the SVD subset):

| True matched difference | No heterogeneity | Heterogeneity as observed (tau 0.04) |
|---|---|---|
| 0.05 | 18% | 16% |
| 0.08 | 64% | 44% |
| 0.10 | 84% | 61% |
| 0.14 | 97% | 86% |

E4 can therefore confirm an advantage close to the one seen so far (0.14), but may miss a smaller one. This is why a
non-rejected H2 counts as "inconclusive" and not as evidence for a channel effect.

## 5a. Details fixed in the code of notebook 18 (before running)

- **Order:** E3 runs first. If it fails, the notebook stops and computes nothing else.
- **Lock:** the notebook refuses to run until the sign-off commit is entered. A finished run is never overwritten; a
  rerun needs a new label and a stated reason.
- **Check on the code:** the LOCO function must reproduce the per-corpus AUCs of the notebook-05 eGeMAPS model within
  0.005.
- **E1, E4:** all 20,000 bootstrap replicates are shared by the models compared. Replicates in which no age/sex cell
  holds both classes are dropped and counted, and the set is flagged if they exceed 1%.
- **E2:** macro AUC with 95% CI from 1,000 bootstrap resamples of the held-out scores.
- **E3:** the pooled AUC of each permutation uses REML with Hanley–McNeil variances, as notebook 17 section 5.
- **E4, Tier A transfers:** with a single training corpus an inner LOCO is impossible, so C is chosen by stratified
  5-fold CV inside that corpus.
- **E5:** all schemes are pooled in the same way (REML, Hanley–McNeil variances with the effective number of speakers).
  Ties between equally close controls are broken at random.
- **E6:** frames of 25 ms every 10 ms; 11 features (level mean and SD, spectral flatness, eight 500-Hz bands relative
  to the total); C = 1. A set is testable with at least 15 speakers per class with enough silence. AVFAD-HSA and the
  SVD same-day subset are tested in addition to the five corpora.
- **Synthetic tests passed:** a planted voice signal gave "Voice supported", a planted channel signal "Channel
  dominant", a planted leak "Stop"; a too small SVD subset triggered the fallback; a channel difference planted in one
  corpus was flagged by E6 in that corpus only. On pure noise the mean permuted matched AUC was 0.501 (SE 0.002, 240
  permutations).

## 6. Decision rule (fixed before running)

The outcomes are checked in this order: Stop, Channel dominant, Voice supported, Inconclusive. If a result met the
conditions of both "channel dominant" and "voice supported", the more cautious reading would therefore apply.

| Outcome | Condition | What the paper may claim |
|---|---|---|
| **Stop** | The E3 mean permuted matched AUC is above 0.52. | Nothing, until the leak is found and fixed. The fix and the rerun go to Deviations. |
| **Voice supported** | All four hold, H1 and H2 after Holm:<br>1. E3 passes.<br>2. H1 is rejected, with SOURCE AUC > 0.5.<br>3. H2 is rejected, with difference > 0.<br>4. The SOURCE − SPECTRAL/LEVEL contrast is not significantly negative. | A modest phonatory signal transfers across corpora beyond age, sex and recording site.<br>If E6 flags a channel difference in **any** corpus or set, H1 and H2 are repeated without it. The outcome stands only if both lower 95% bounds stay above 0.5 and 0, with at least three corpora or sets each, and the claim is then restricted to those. Otherwise the outcome is "inconclusive". |
| **Channel dominant** | E3 passes, and either:<br>(i) the E4-primary difference has an upper 95% bound below 0.05; or<br>(ii) H1 is not rejected, and SPECTRAL/LEVEL − SOURCE > 0 with a paired 95% CI that excludes 0. | The residual signal cannot be separated from the recording channel. The paper becomes an audit with a negative result. |
| **Inconclusive** | Anything else, including H2 not rejected with an upper bound of 0.05 or more. | Report bounds only, and do not claim a voice signal.<br>Before submitting, seek a corpus that recorded both classes at one site with one protocol, for example Bridge2AI-Voice if its suitability is confirmed. |

**Why "channel dominant" needs positive evidence:**
- With four corpora, H2 can fail to be rejected simply because of low power. A non-significant H2 is therefore
  not evidence of a channel.
- An upper bound below 0.05 is evidence: it shows that the advantage has largely gone in the site-restricted sets,
  against 0.14 overall.

**E5 does not change the decision.** If the caliper or overlap estimates differ from decade matching by more
than 0.03 AUC, the paper reports this as a limitation of the matching.

## 7. Outputs

- Notebook `18_decisive.ipynb` writes to `results/18_decisive_v3`, with parts keyed by the notebook-05 run id.
- Each run has its own folder (`run1`, `run2`, …).
- It runs once. If it is run again after a code fix, both runs are kept and listed under Deviations.
- E6 needs the original audio files on Google Drive, as in notebooks 03 and 04.

## Deviations

(none yet)
