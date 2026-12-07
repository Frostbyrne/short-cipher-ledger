# Pre-registration 2: out-of-sample prediction and robustness of the khipu colour–value link

Written 2026-12-07, after the v1.4 results (PREREG.md) and **before any of the analyses below was run**. Committed to the public repository; its SHA-256 is recorded in the commit message. Any deviation will be reported as a deviation.

## Claim under test
Within a cord group (same khipu, same `CLUSTER_ID`), a cord's colour predicts whether its number is larger or smaller than its group-mates'. v1.4 found white cords larger and moderate or strong yellowish-brown cords smaller.

## Data
- **Cords:** as in PREREG.md: OKR `khipu.db`, the same duplicate exclusions, knotted cords, value as the sum of `knot_value_type`.
- **Restriction:** intact ends only (termination K, U, D, TT) and level-1 pendants only (`PENDANT_FROM` is the khipu id or a primary-cord id).
- **Value score:** v = log10(value + 1).

## A. Out-of-sample prediction (primary)
- **Folds.** Khipus are grouped by provenance, with empty or "unknown" provenance treated as one group per recorder (`CREATED_BY`), so that no site or recorder spans folds. The groups are assigned to 5 folds by a seeded shuffle (seed 2026) that balances cord counts greedily.
- **Training fit.** For each fold, on the training khipus only, each colour code's *magnitude score* m(c) is the mean of (v − mean v of the cord's group) over training cords of colour c. Colours with fewer than 20 training cords get m = 0.
- **Test pairs.** These are drawn from held-out khipus: two cords in the same cord group, with different colours, values differing by at least 1 (so ties are excluded), and m(c1) ≠ m(c2).
  - *Prediction:* the cord whose colour has the larger m holds the larger value.
  - *Accuracy:* the share of test pairs predicted correctly, pooled over folds. Chance is exactly 0.5 by symmetry.
- **Null.** Colours are permuted within each held-out cord group (keeping the m-values learned on training data) and accuracy is recomputed. 2,000 permutations; p = (1 + #{null ≥ observed}) / 2,001.
- **Calibration.** A logistic model P(correct) = σ(β·|m(c1) − m(c2)|) is fitted on *training-fold* pairs and evaluated on test pairs. Report the Brier score against the 0.25 coin baseline, plus a 5-bin reliability table.
- **Decision.**
  - *Out-of-sample prediction succeeds:* pooled accuracy > 0.5 with p < 0.01.
  - *Not general:* prediction fails if the accuracy's 95% bootstrap interval (resampling khipus) includes 0.5.

## B. Robustness of the in-sample colour test (scheme C, from PREREG.md, on intact level-1 pendants)
- **B1. Leave one collection out.** Drop each provenance group with at least 10 khipus in turn and recompute the excess and p (2,000 permutations). *Robust* if p < 0.01 in every case.
- **B2. Coarse colour scheme.** Replace Ascher codes with 5 lightness classes from the ISCC–NBS RGB values in `ascher_color_dc`: L = 0.299R + 0.587G + 0.114B, binned by quantiles of L over cords. Recompute.
- **B3. Multiple comparisons.** Holm correction across **all** colour tests run so far: the 2 registered, 4 exploratory (E4 and E5 colour) and the B1/B2 tests here. Report how many survive at family-wise 0.05.

## C. Mechanism (descriptive, with permutation bands)
- **C1. Magnitude profile per colour.** For each colour with at least 100 cords: the within-group residual of v, and the within-group residual of the indicator "has a digit in place p" for p = units, tens, hundreds, thousands. 99% bands come from 2,000 within-group permutations.
- **C2. Consistency across khipus.** For khipus with at least 5 white and at least 5 brown-family cords sharing a cord group: the sign of the mean within-group v difference (white − brown), with a sign test across khipus. A category-label account predicts a consistent sign.

## Predictions (stated in advance)
1. A: accuracy is modestly above 0.5 (about 0.55) and p < 0.01.
2. B1: the effect survives leaving out any single collection.
3. B2: it survives the coarse scheme with a smaller excess.
4. C2: the white > brown sign is consistent in a clear majority of khipus.
