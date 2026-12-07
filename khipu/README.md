# Inca khipus: do cord colour, attachment or knot direction say anything about the number?

Part of the [Short Cipher Ledger](https://frostbyrne.github.io/short-cipher-ledger/). **Pre-registered:** [PREREG.md](PREREG.md) (sha256 `d78829ad…`) was committed in `dadccdc` before any statistic was computed. Data: the Open Khipu Repository, `khipu.db` (MIT). After removing duplicates there are 613 khipus and 20,723 knotted cords.

**Data citation:** Open Khipu Repository, https://doi.org/10.5281/zenodo.18025748 (khipulab/open-khipu-repository, MIT). We thank the OKR team and every recorder listed in its contributors file.

Khipus record decimal numbers in knots. Whether they record anything *else* is the central open question. Recent null-tested work shows that colour and recto/verso attachment follow the *layout*: cords in a group share colours, and colours change at group boundaries. That is formatting. This study asks the next question: **once the layout is held fixed, does a cord's colour, attachment or knot direction carry information about its number?** If those channels marked *what* is counted (category, unit, status), they should. If they were layout markers only, they should not.

**Design.** For each channel X and value class Y (0–9, 10–99, 100–999, ≥ 1000), the statistic is the summed mutual information between X and Y inside layout strata:
- **C:** the same cord group;
- **P:** the same position across a khipu's cord groups.

The null permutes X *within* each stratum, which keeps every stratum's colour, attachment and direction composition (the layout) and its numbers, and breaks only their pairing. Power comes from planting a dependence of known strength in the real data.

## Pre-registered results

Bonferroni threshold: 0.05 / 6 = 0.0083. Power is the share of 50 planted runs reaching that threshold. ε is the share of cords whose channel is set by their value class.

| channel | stratum | cords (khipus) | excess information (bits per cord) | p | power at ε = 0.02 / 0.05 / 0.1 / 0.2 | verdict | prediction |
|---|---|---|---|---|---|---|---|
| colour | cord group | 7,371 (198) | 0.039 | 0.0005 | 1.0 / 1.0 / 1.0 / 1.0 | **significant** | ✗ predicted weak or none |
| colour | position across groups | 14,800 (274) | 0.081 | 0.0005 | 1.0 / 1.0 / 1.0 / 1.0 | **significant** | ✓ |
| attachment (R/V) | cord group | 853 (39) | 0.019 | 0.09 | 0 / 0 / 0.02 / 0.18 | **inconclusive** (underpowered) | ✓ |
| attachment (R/V) | position across groups | 1,742 (48) | 0.052 | 0.0005 | 1.0 / 1.0 / 1.0 / 1.0 | **significant** | ✗ predicted n.s. |
| knot direction (cord majority) | cord group | 1,903 (81) | 0.158 | 0.0005 | 1.0 / 1.0 / 1.0 / 1.0 | significant, **but see the knot-type control** | ✗ predicted n.s. |
| knot direction (cord majority) | position across groups | 6,806 (129) | 0.124 | 0.0005 | 1.0 / 1.0 / 1.0 / 1.0 | significant, **but see the knot-type control** | ✗ predicted n.s. |

Four of my six predictions failed. Each test is well powered except attachment within cord groups, where only 39 khipus have both recto and verso cords in the same group.

## Exploratory controls (not pre-registered)

Each control below was prompted by a specific confound and is labelled exploratory.

**Knot direction is mostly mechanics.** Single knots (tens, hundreds…) are tied S 26% of the time; long knots (units) 52%. A cord's majority direction therefore depends on its mix of knot types, and that mix depends on its value: a mechanical link the pre-registration did not anticipate. Measuring direction within one knot type at a time:

| control | stratum | cords (khipus) | excess (bits per cord) | p |
|---|---|---|---|---|
| E1 single-knot direction vs value class (cords ≥ 10) | cord group | 114 (14) | 0.047 | 0.079 |
| E1 single-knot direction vs value class (cords ≥ 10) | position | 467 (26) | 0.021 | 0.058 |
| E2 long-knot direction vs value class | cord group | 207 (20) | 0.055 | 0.030 |
| E2 long-knot direction vs value class | position | 1,664 (40) | 0.020 | **0.0035** |
| E3 single-knot direction vs number of decimal places | cord group | 107 (12) | 0.033 | 0.14 |
| E3 single-knot direction vs number of decimal places | position | 347 (20) | 0.009 | 0.26 |

Within one knot type, the effect falls from 0.12–0.16 to 0.01–0.06 bits per cord, and five of the six controls miss the registered threshold. **Most of the knot-direction signal is the mix of knot types, not a code.** One weak lead remains: long-knot direction at homologous positions (p = 0.0035, or 0.021 after correcting for these 6 exploratory tests). The single-knot controls are small (12–26 khipus), so they cannot rule out a modest effect.

**Colour survives two controls:**
- *Damage:* dyed cords may break more often, losing knots, so the test was repeated on intact cord ends only.
- *Cord level:* subsidiaries differ in colour and carry smaller numbers, so the test was repeated on level-1 pendants only.

| control | channel | stratum | cords (khipus) | excess (bits per cord) | p |
|---|---|---|---|---|---|
| E4 intact ends | colour | cord group | 5,512 (180) | 0.039 | 0.0005 |
| E4 intact ends | colour | position | 11,804 (251) | 0.080 | 0.0005 |
| E4 intact ends | attachment | cord group | 770 (37) | 0.010 | 0.25 |
| E4 intact ends | attachment | position | 1,527 (44) | 0.046 | 0.0005 |
| E5 intact level-1 pendants | colour | cord group | 3,514 (127) | 0.052 | 0.0005 |
| E5 intact level-1 pendants | colour | position | 3,926 (115) | 0.044 | 0.0005 |
| E5 intact level-1 pendants | attachment | cord group | 675 (33) | −0.006 | 0.63 |
| E5 intact level-1 pendants | attachment | position | 1,289 (39) | 0.060 | 0.0005 |

Neither damage nor cord level explains the colour signal or the attachment-at-position signal.

**What the colour signal is.** Within the same cord group, on intact level-1 pendants, each colour's mean value class was compared with its group-mates', against 2,000 within-group permutations (99% bands):

| colour (Ascher code) | cords | mean value class relative to group-mates | 99% permutation band | |
|---|---|---|---|---|
| strong yellowish brown (NB) | 121 | -0.251 | [-0.135, +0.138] | **outside** |
| moderate brown (MB) | 365 | -0.134 | [-0.060, +0.060] | **outside** |
| moderate yellowish brown (B) | 129 | -0.099 | [-0.099, +0.102] |  |
| deep brown (DB) | 114 | -0.006 | [-0.077, +0.081] |  |
| light brown (AB) | 712 | -0.004 | [-0.042, +0.039] |  |
| dark brown (KB) | 121 | +0.049 | [-0.117, +0.115] |  |
| white (W) | 1127 | +0.078 | [-0.031, +0.029] | **outside** |

**White cords carry larger numbers than their group-mates; moderate and strong yellowish-brown cords carry smaller ones.** The other browns are within chance.

## Per-khipu breakdown (pre-registered secondary analysis)

Each khipu was tested on its own with 1,000 permutations, then corrected with Benjamini–Hochberg at q = 0.05.

| test | khipus tested | individually significant | khipus with positive excess | share of positive excess held by top 5 khipus |
|---|---|---|---|---|
| colour, cord group | 198 | 6 | 42% | 41% |
| colour, position across groups | 274 | **31** | 65% | 24% |
| attachment, position across groups | 48 | 3 | 58% | 59% |

- **Colour within cord groups** is a convention of a *minority* of khipus: KH0128, KH0134, KH0143, KH0282, KH0498 and KH0507, from Incahuasi, Ica, Nazca and between Ica and Pisco. It is not a general rule.
- **Colour at homologous positions** is broader. Its 31 significant khipus come from at least eight sites: Incahuasi 9, unknown 7, Pachacamac 3, Playa Miller (Arica) 3, Leymebamba 2, Santa 2, Nazca 1 and the Lluta Valley 1.
- **Attachment at homologous positions** rests mainly on three khipus: KH0247 and KH0258 from Leymebamba, and KH0358 from Paracas.

## Reading

**Colour carries information about the number that the layout does not, in some khipus.** The pooled effect is real:
- inside cord groups and across homologous positions;
- on intact cords and on level-1 pendants only;
- with power 1.0 at a planted effect of 2%.

It is carried by a subset of khipus. Within cord groups that subset is small (6 significant khipus); across homologous positions it is wider (31 khipus from at least eight sites). Concretely, white cords tend to hold larger numbers than the brown cords beside them. To our knowledge, this is the first layout-controlled evidence that a channel other than the knots co-varies with the numbers. It fits colour marking a category of what was counted in those khipus (a class of goods or people that comes in larger quantities), or a role such as totals. It does **not** by itself show narrative or phonetic content.

Attachment (recto/verso) shows the same kind of link across homologous positions, but mostly in three khipus. Within cord groups it is untestable at current recording density.

Knot direction looked strongly informative but is mostly mechanical: single and long knots were tied in different directions, and a cord's mix of knot types follows its value. This is a cautionary example for any "binary feature" reading of khipus (Urton 2003). Each feature must be tested within knot type and against layout-preserving nulls.

**Effect size.** 0.04–0.08 bits per cord is small next to the up to 2 bits of value-class entropy. Colour is a weak predictor of magnitude, not a second number system.

**Limits.**
- OKR is a historical database with recorder-dependent coverage.
- Value classes are coarse.
- The obvious next step is replication on the cleaned Khipu Field Guide build. A reading of the six and thirty-one khipus named above by khipu specialists would be the most informative check.

## v1.5: does the colour–value link generalise? (pre-registered, [PREREG2.md](PREREG2.md), sha256 `bd50e47c…`, commit `5e23a40`)

All analyses below use intact level-1 pendants (7,898 knotted cords).

### A. Out-of-sample prediction: **fails** (prediction ✗)
- **Set-up.** Khipus were split into 5 folds by provenance (or by recorder when provenance is unknown), so no site spans training and test. Each colour's magnitude score was learned on training sites only.
- **Task.** On *unseen sites*, for pairs of cords in the same cord group with different colours and different values: which cord holds the larger number?

| held-out pairs | held-out khipus | accuracy | 95% CI (bootstrap over khipus) | permutation null mean | p |
|---|---|---|---|---|---|
| 14,826 | 153 | **0.512** | 0.467–0.569 | 0.500 | 0.19 |

Calibration is poor. The Brier score is 0.257, worse than the 0.25 of a coin, and the reliability bins below show predicted confidence carries no information about actual accuracy:

| predicted P(correct) | observed accuracy | pairs |
|---|---|---|
| 0.508 | 0.386 | 2,973 |
| 0.536 | 0.632 | 3,041 |
| 0.557 | 0.571 | 3,037 |
| 0.596 | 0.463 | 3,100 |
| 0.667 | 0.500 | 3,004 |

**By the pre-registered rule, colour does not predict magnitude at sites the model has not seen.**

### B. Robustness of the in-sample link: **holds** (predictions ✓)

| collection left out (B1) | khipus | excess (bits per cord) | p |
|---|---|---|---|
| Leymebamba | 19 | 0.048 | 0.0005 |
| unknown | 52 | 0.060 | 0.0005 |
| Ica | 21 | 0.051 | 0.0005 |
| Pachacamac | 17 | 0.056 | 0.0005 |
| Incahuasi | 51 | 0.058 | 0.0005 |
| Armatambo, Huaca San Pedro | 11 | 0.056 | 0.0005 |

- **B2, coarse colour scheme:** five lightness classes from the ISCC–NBS RGB values replace the Ascher codes. Excess 0.033 bits per cord, p = 0.0005.
- **B3, multiple comparisons:** with Holm correction across every colour test run in this project, **13 of 13 survive** at family-wise 0.05.

### C. Mechanism
**C1.** For each colour, its cords' residual relative to the other cords of the same group (cord groups with at least 2 cords; colours with at least 100 cords). Columns: log₁₀(value + 1), and the share of cords with a digit in each decimal place. † marks values outside the 99% within-group permutation band.

| colour | cords | log₁₀ value | has units | has tens | has hundreds | has thousands |
|---|---|---|---|---|---|---|
| dark grayish brown (CB) | 116 | -0.104 **†** | -0.001 | +0.013 | -0.060 **†** | -0.018 |
| strong yellowish brown (NB) | 276 | -0.100 **†** | +0.019 | -0.020 | -0.052 **†** | -0.034 **†** |
| moderate brown (MB) | 705 | -0.062 **†** | +0.001 | -0.017 | -0.025 **†** | -0.019 **†** |
| moderate yellowish brown (B) | 322 | -0.048 **†** | +0.028 **†** | -0.024 | -0.014 | +0.009 |
| light yellowish brown (YB) | 167 | -0.028 | +0.011 | -0.003 | -0.012 | -0.027 **†** |
| deep brown (DB) | 251 | -0.014 | +0.020 | -0.068 **†** | +0.023 | -0.000 |
| light brown (AB) | 1,420 | -0.004 | -0.003 | -0.003 | +0.006 | -0.002 |
| grayish green (GG) | 120 | +0.001 | -0.002 | -0.071 | +0.028 | -0.021 |
| deep yellowish brown (LB) | 278 | +0.014 | -0.007 | +0.024 **†** | +0.008 | -0.005 |
| dark brown (KB) | 283 | +0.020 | -0.007 | +0.007 | +0.005 | +0.009 |
| white (W) | 2,557 | +0.034 **†** | +0.002 | +0.009 **†** | +0.010 **†** | +0.014 **†** |

White cords carry larger numbers and more often occupy the tens, hundreds and thousands places. Several browns (dark greyish, strong yellowish, moderate and moderate yellowish brown) carry smaller numbers and rarely reach hundreds or thousands. The units place hardly differs. The link is about **magnitude, the number of decimal places used**, which fits a category label that constrains how large a count can be.

**C2, consistency across khipus (prediction ✗).** In khipus with at least 5 white and at least 5 brown cords sharing cord groups, white cords average larger values in **37 of 59** khipus (63%). The sign test gives p = 0.067: a majority, but not a clear or significant one.

### What v1.5 changes
The colour–value link is **real but local**.
- **Real.** Inside khipus it is robust to dropping any collection, to the colour-coding scheme, to cord level and damage, and to correction across all 13 colour tests.
- **Local.** It does not transfer. A colour's meaning for magnitude learned at some sites predicts nothing at others, and even white > brown holds in only about 63% of khipus.

The most economical reading is that **colour worked as a category label whose assignment was set khipu by khipu, or site by site, rather than as a shared Andean code**: different record-keepers used different colours for the categories that came in larger or smaller quantities. That limits what colour alone can decode. It also points to where the next evidence must come from: within-site comparisons (Incahuasi, Puruchuco, Santa Valley) where colour conventions may be stable, and khipus with colonial transcriptions.

## Not tested, and why
- **Hyland's Collata khipus (phonetic and logosyllabic claims).** They are not in OKR, and no cord-level dataset is public.
- **Urton's ply (S/Z spin) feature.** Cord-level ply is essentially unrecorded in OKR (`TWIST_ANGLE` is almost always 0 or missing). Only 7 khipus have 10 or more cords of each ply.
- **Fibre.** Only 20 khipus mix fibre types.

## Reproduce
```sh
git clone --depth 1 https://github.com/khipulab/open-khipu-repository data/okr
python3 src/cmi.py            # pre-registered tests + power
python3 src/cmi_explore.py    # knot-type control
python3 src/cmi_intact.py     # damage control
python3 src/cmi_pendants.py   # cord-level control
python3 src/colour_direction.py
python3 src/per_khipu.py      # pre-registered secondary analysis
python3 src/prereg2.py       # v1.5: out-of-sample prediction, robustness, mechanism
```
