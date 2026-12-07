# Pre-registration: do khipu cord channels carry information about the number beyond layout?

Written 2026-12-07, before any statistic below was computed. Committed to the public repository; its SHA-256 is recorded in the commit message. Any deviation will be reported as a deviation.

## Question
Khipus record decimal numbers in knots. Earlier work, including recent null-tested work, shows that colour and recto/verso attachment follow the *layout*: cords in a group share colours, and colours change at group boundaries. No one has asked whether a channel tells us anything about a cord's **number** once the layout is known. If colour, attachment or knot direction were a second semantic layer marking *what* is counted (category, unit, status), it should co-vary with the numbers *within* cord groups, and *within* homologous positions across groups. If these channels are layout markers only, they should not.

## Data
- **Source:** Open Khipu Repository `khipu.db` (MIT), shallow clone of `khipulab/open-khipu-repository` HEAD on 2026-12-07 (v2.1.0 lineage).
- **Excluded khipus:**
  - empty khipus;
  - the second member of each reported duplicate pair (KH0483, KH0473, KH0456, KH0586, KH0362, KH0470);
  - the Basel fragments KH0682–KH0691.
- **Excluded rows:**
  - orphan knots;
  - level-1 cords whose `PENDANT_FROM` holds the khipu id but which belong to another khipu.
- **Unit:** a pendant or subsidiary cord with at least one knot.
- **Cord value:** the sum of `knot.knot_value_type`.
- **Value class Y:** 0–9, 10–99, 100–999, ≥1000.

## Channels X (one test each)
- **X1 colour:** the cord's primary Ascher colour (`COLOR_CD_1` of its first colour row).
- **X2 attachment:** R or V. Cords coded U or blank are dropped for this test.
- **X3 knot direction:** the cord's majority knot direction, S or Z, over knots with a known direction. Ties are dropped.

## Strata (two conditioning schemes per channel)
- **C (cord group):** stratum = (khipu, `CLUSTER_ID`). The question is whether X tracks value *within* a cord group.
- **P (homologous position):** stratum = (khipu, position of the cord within its group). The question is whether X tracks value *across groups at the same slot*. Position is the 1-based order within the group, by `CORD_ORDINAL`.

Only strata with at least 2 cords and at least 2 distinct values of both X and Y contribute to the statistic.

## Statistic and null
- **Statistic:** T = Σ over strata of n_s · Î(X; Y)_s, where Î is the plug-in mutual information in bits.
- **Null:** X is permuted among the cords *within each stratum*. This keeps every stratum's X composition (the layout) and its Y values, so only the pairing of X with Y is tested.
- **Effect size:** T − mean(T_null), i.e. bias-corrected conditional information.
- **Significance:** 2,000 permutations, p = (1 + #{T_null ≥ T}) / 2,001.
- **Primary family:** 6 tests (3 channels × 2 schemes), Bonferroni α = 0.05 / 6 = 0.0083.
- **Secondary, reported but not used for the headline claim:** per-khipu p-values (the same statistic restricted to one khipu) with a Benjamini–Hochberg count at q = 0.05.

## Power (planted dependence)
For each channel and scheme, a dependence of strength ε ∈ {0.02, 0.05, 0.1, 0.2} is planted in the real data. For each cord, with probability ε, X is replaced by a value determined by Y: the stratum's X levels are sorted by frequency and assigned to value classes in a fixed random order. The rest of the procedure is identical (500 permutations per planted run, 50 planted runs per ε). Power(ε) is the share of runs with p < 0.0083. **The minimum detectable effect** is the smallest ε with power ≥ 0.8.

## Interpretation rules (fixed in advance)
- A significant test means the channel carries information about the number *beyond* layout at that conditioning level.
- A non-significant test with power ≥ 0.8 at ε = 0.05 means any such information is weaker than "5% of cords have their channel set by their value class".
- A non-significant test without that power is **inconclusive** and is reported as such.

## Predictions (stated in advance)
- X1 colour, scheme C: weak or no excess.
- X1 colour, scheme P: significant. Homologous slots across groups carry both a colour and a typical magnitude, so even within-slot pairing may show an effect.
- X2 attachment: non-significant, and inconclusive where power is low.
- X3 knot direction: non-significant.
