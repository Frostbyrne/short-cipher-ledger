# Short Cipher Ledger: what is actually ruled out for the Dorabella cipher, Z13 and Z32

[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.24943394.svg)](https://doi.org/10.5281/zenodo.24943394)

**An independent, power-calibrated audit of three famous short unsolved ciphers:** Edward Elgar's Dorabella note (1897, 87 glyphs) and the Zodiac Killer's Z13 (1970, 13 symbols) and Z32 (1970, 32 symbols).

**No decipherment is claimed.** This project asks something narrower that can actually be settled: *which kinds of cipher can the existing text rule out, and how sure can we be?* In 2026 alone, more than a dozen public computational projects attacked these ciphers. Between them they report well over a thousand p-values, using different transcriptions, different null models and no correction across the field. This ledger re-runs the main tests with one codebase, one transcription concordance and one statistical design. Every exclusion carries its measured power.

[**Interactive claim checker**](https://frostbyrne.github.io/short-cipher-ledger/checker.html): paste a proposed decipherment and see whether it beats what the same search finds in meaningless shuffled text. · [Write-up on the web](https://frostbyrne.github.io/short-cipher-ledger/) · [Code and data](https://github.com/Frostbyrne/short-cipher-ledger) · [Methods](#methods) · [Limitations](#limitations)

## Headline results

1. **Dorabella is not a clean simple substitution of English, French, German, Italian, Spanish or Latin.** Under each hypothesis the real cipher's best decrypt scores below every one, or all but one or two, of 200 planted texts that really are that hypothesis (p ≤ 0.015 in the worst of 10 readings and transcriptions; power ≥ 0.98). It confirms Hauer et al. (2021), Wase (2023) and several 2026 projects, now with explicit power.
2. **That exclusion does not survive more than about 5% misspelling.** Elgar's letters are full of puns, phonetic spelling and back-slang, so we planted English with a share of letters corrupted at random and re-ran the test:
    - **5% corrupted:** power 0.83 and the real cipher is not excluded (p = 0.07). A noise-aware solver, which scores against English with the same corruption, raises power to 0.93 and excludes it for the reference reading only (p = 0.03; 0.055 in the worst reading).
    - **10% corrupted:** power 0.48, or 0.76 with the noise-aware solver; the cipher is not excluded either way (p = 0.25 and 0.075). Tripling the search effort barely helps (power 0.55), so the limit is information, not search.
    - **15% and 20% corrupted:** power falls to 0.34 and 0.07.

    The widely repeated "simple substitution is ruled out" is true for clean text. **Simple substitution of misspelt English is still open.**
3. **Periodic keys are excluded only for short periods.**
    - A key that rotates each glyph's orientation with period 2 or 3 is excluded under every reading; period 3 also in French and German. Period 4 is excluded only for the reference reading.
    - From period 5 the test loses power, and at periods 8–10 the solver no longer recovers even planted messages.
    - A Nihilist-style key that shifts both coordinates of each glyph (orientation and arc count), the system Elgar broke in 1896, is excluded only at period 2.
    - Longer keys are open. Before this, only period 3 had been tested with adequate power.
4. **The most natural mechanism for Elgar's half-turn habit is excluded.** If each letter were carried by the *turn* between consecutive glyphs, the commonest letters would produce many half-turns. That hypothesis is excluded in English, German and Latin, both with the arc count and with the arc change carrying the second coordinate (p ≤ 0.015, power ≥ 0.99).
5. **Homophonic substitution cannot be tested this way.** With 20 distinct glyphs, an n-gram solver fits meaningless shuffles as well as real messages (power ≈ 0). Unicity arithmetic says 87 glyphs is in principle enough. Current solvers cannot use that margin, so no "homophonic is ruled out" claim should be accepted.
6. **The non-random "pen habits" are fewer than reported.** The most-replicated structural finding, neighbouring glyphs turned by half a revolution, is real and survives every null we tried. Cipher-Atelier's "axis preservation" is not an independent second habit: once the half-turn count is fixed, it is unremarkable. Restricting half-turns to equal arc counts (the form in Hauer et al. 2021) adds nothing either. christophemarc's "posture blocks" (horizontal versus vertical glyph families) **do** survive conditioning on both (p = 0.002 and 0.001), so there are two separable habits, not four or five.
7. **Z13 and Z32 cannot be solved from their own text.** Both are shorter than their unicity distance under any homophonic model (Z13: 13 symbols vs ≈16; Z32: 32 vs ≈59). About 1 in 3,600 random 32-letter stretches of English fits Z32's repeat pattern exactly. Every candidate published since the October 2026 audit by winchxyz is either a strict fit (cheap) or not a fit at all.

## New: Inca khipus (pre-registered)

[**Inca khipus: do cord colour, attachment or knot direction say anything about the number?**](https://frostbyrne.github.io/short-cipher-ledger/khipu.html) ([source](khipu/README.md)). Open Khipu Repository, 613 de-duplicated khipus.
- **Colour.** With the layout held fixed, colour still co-varies with a cord's number: white cords tend to carry larger numbers than the brown cords beside them. The effect is carried by a subset of khipus (31 across at least eight sites at homologous positions).
- **Knot direction.** Its apparent signal is mostly mechanical: single and long knots were tied differently.
- **v1.5 (pre-registered): the link is real but local.** It is robust to dropping any collection, to the colour-coding scheme and to Holm correction across 13 tests. But it does **not** predict magnitude at unseen sites (accuracy 0.51, p = 0.19), so colour looks like a locally assigned category label, not a shared code.
- **Predictions.** Four of my six pre-registered predictions failed, and the write-up says so.

## New: the Codex Seraphinianus (pre-registered)

[**Codex Seraphinianus: which process could have written the body text?**](https://frostbyrne.github.io/short-cipher-ledger/seraphinianus.html) ([source](seraphinianus/README.md)). The protocol was committed before any Codex statistic was computed.
- **Ruled out:** natural languages, an i.i.d. lexicon, and the copy-and-modify ("self-citation") process I expected to fit. That last prediction was falsified.
- **What fits:** a short-memory stroke-by-stroke Markov process, the only one of the four families that reproduces all six word-level statistics. This is consistent with Serafini's account of automatic writing.

## New: the Phaistos Disc

[**Phaistos Disc: what 241 signs can and cannot decide**](https://frostbyrne.github.io/short-cipher-ledger/phaistos.html) ([source](phaistos/README.md)):
- **Script and inventory.** A plain alphabet is excluded. The full sign inventory is about 57 (90% interval 46–75).
- **Unknown-key decipherment is out of reach.** Even with the right language and its whole corpus, a 241-sign syllabic substitution with unknown values is mostly unrecoverable (power 3% against pair-preserving shuffles), so free-value decipherments are statistically empty.
- **Owens's Minoan key** fails a matched-null test (p = 0.059), with measured power 0.77–0.94 for a mostly correct key.

## New: the Rohonc Codex

[**Rohonc Codex: what the sign statistics alone can and cannot rule out**](https://frostbyrne.github.io/short-cipher-ledger/rohonc.html) ([source](rohonc/README.md)). Using two independent transcriptions, and only statistics that do not depend on which sign means what:
- **Letter-by-letter readings fail.** No such reading can work (Nyíri's Hungarian, Enăchiuc's Romanian/Latin); any alphabetic reading needs at least 150, typically 400–1,200, whole-word signs.
- **Singh's Brahmi-type Hindi reading is excluded** at both sign granularities, under every treatment.
- **The language question is out of reach:** these statistics cannot choose between Hungarian, Romanian and Latin once word-signs are allowed.

## Why another project?

Recent work on these ciphers is not short of effort; it is short of comparability. The [claims ledger](research/dorabella_claims.md) extracted from 11 public Dorabella projects lists 370 quantitative claims (222 exclusions, 65 positive structural findings, 8 candidate solutions). They come from roughly 300–500 test families, and no project corrects across its whole programme, let alone across the field. At that volume a handful of p < 0.001 "passes" are expected by chance alone. The [Zodiac ledger](research/zodiac_claims.md) does the same for 99 claims about Z13 and Z32 and lists the ones no previous audit had examined.

The contribution here is consolidation:

- one **transcription concordance** ([data/dorabella/concordance.json](data/dorabella/concordance.json)) mapping 7 published Dorabella transcriptions into a single geometric code, with all 17 disputed glyphs listed;
- one **experimental design**, used for every hypothesis: real cipher versus planted messages versus two kinds of shuffle, all at identical search effort;
- **independent replication** of the positive structural findings, with conditional nulls that ask whether one finding is just another seen from a different angle;
- **unicity-distance arithmetic** grounded in the measured entropy of the language models actually used;
- a **public claim checker** so that the next proposed solution can be checked in a minute rather than argued about for a month.

## Dorabella: which cipher classes are excluded

Each row is one hypothesis H (a cipher class plus a plaintext language). For each H, 200 held-out passages of 87 letters were enciphered under H with random keys, and the same simulated-annealing search was run on these, on the real Dorabella (10 readings: 5 reading orders × the reference transcription, plus 6 alternative transcriptions), and on 200 plain and 200 doublet-preserving shuffles. **Power** is the share of genuine H-messages whose best score beats the 99th percentile of the doublet-shuffle null. **p (exclusion)** is the share of genuine H-messages scoring *no better* than the real cipher's best run; small values mean the real cipher does not behave like H. 34 hypotheses so far:

| hypothesis (cipher class — plaintext language) | power | p (exclusion), reference reading | worst p over 10 readings/transcriptions | real vs doublet shuffles (p) | verdict |
|---|---|---|---|---|---|
| Homophonic substitution, letter carried by the turn between glyphs (+ arc count) — English | 0.00 | 1.000 | 1.000 | 0.16 | untestable (power too low) |
| Homophonic substitution — English | 0.00 | 1.000 | 1.000 | 0.40 | untestable (power too low) |
| Simple substitution, letter carried by the turn between glyphs (+ arc count) — English | 0.99 | 0.010 | 0.015 | 0.06 | **excluded** (p < 0.05, all variants) |
| Simple substitution, letter carried by the turn between glyphs (+ arc count) — German | 1.00 | 0.005 | 0.005 | 0.50 | **excluded** (p < 0.01, all variants) |
| Simple substitution, letter carried by the turn between glyphs (+ arc count) — Latin | 1.00 | 0.005 | 0.005 | 0.48 | **excluded** (p < 0.01, all variants) |
| Simple substitution, letter carried by the turn and the arc change between glyphs — English | 0.99 | 0.005 | 0.010 | 0.56 | **excluded** (p < 0.01, all variants) |
| Simple substitution, letter carried by the turn and the arc change between glyphs — German | 1.00 | 0.005 | 0.005 | 0.44 | **excluded** (p < 0.01, all variants) |
| Simple substitution, letter carried by the turn and the arc change between glyphs — Latin | 1.00 | 0.005 | 0.005 | 0.69 | **excluded** (p < 0.01, all variants) |
| Simple substitution — English | 0.98 | 0.005 | 0.015 | 0.61 | **excluded** (p < 0.05, all variants) |
| Simple substitution — English, 5% of letters misspelt | 0.83 | 0.070 | 0.164 | 0.61 | not excluded |
| Simple substitution — English, 5% of letters misspelt (noise-aware solver) | 0.93 | 0.030 | 0.055 | 0.90 | excluded for the reference reading only |
| Simple substitution — English, 10% of letters misspelt | 0.48 | 0.249 | 0.448 | 0.61 | untestable (power too low) |
| Simple substitution — English, 10% of letters misspelt (3x search effort) | 0.55 | 0.149 | 0.378 | 0.74 | not excluded |
| Simple substitution — English, 10% of letters misspelt (noise-aware solver) | 0.76 | 0.075 | 0.204 | 0.96 | not excluded |
| Simple substitution — English, 15% of letters misspelt (noise-aware solver) | 0.34 | 0.194 | 0.358 | 0.93 | untestable (power too low) |
| Simple substitution — English, 20% of letters misspelt | 0.07 | 0.682 | 0.910 | 0.61 | untestable (power too low) |
| Simple substitution — German | 1.00 | 0.005 | 0.005 | 0.43 | **excluded** (p < 0.01, all variants) |
| Simple substitution — Spanish | 1.00 | 0.005 | 0.005 | 0.27 | **excluded** (p < 0.01, all variants) |
| Simple substitution — French | 1.00 | 0.005 | 0.005 | 0.29 | **excluded** (p < 0.01, all variants) |
| Simple substitution — Italian | 1.00 | 0.005 | 0.005 | 0.12 | **excluded** (p < 0.01, all variants) |
| Simple substitution — Latin | 0.99 | 0.005 | 0.010 | 0.53 | **excluded** (p < 0.01, all variants) |
| Nihilist-style: substitution + periodic shift of orientation and arc count, period 2 — English | 0.99 | 0.005 | 0.015 | 0.69 | **excluded** (p < 0.05, all variants) |
| Nihilist-style: substitution + periodic shift of orientation and arc count, period 3 — English | 0.90 | 0.055 | 0.104 | 0.58 | not excluded |
| Nihilist-style: substitution + periodic shift of orientation and arc count, period 4 — English | 0.61 | 0.254 | 0.398 | 0.53 | not excluded |
| Nihilist-style: substitution + periodic shift of orientation and arc count, period 6 — English | 0.12 | 0.682 | 0.791 | 0.41 | untestable (power too low) |
| Simple substitution + rotating orientation key, period 2 — English | 0.99 | 0.010 | 0.015 | 0.71 | **excluded** (p < 0.05, all variants) |
| Simple substitution + rotating orientation key, period 3 — English | 0.97 | 0.020 | 0.025 | 0.63 | **excluded** (p < 0.05, all variants) |
| Simple substitution + rotating orientation key, period 3 — German | 1.00 | 0.005 | 0.005 | 0.56 | **excluded** (p < 0.01, all variants) |
| Simple substitution + rotating orientation key, period 3 — French | 1.00 | 0.005 | 0.005 | 0.29 | **excluded** (p < 0.01, all variants) |
| Simple substitution + rotating orientation key, period 4 — English | 0.92 | 0.045 | 0.090 | 0.59 | excluded for the reference reading only |
| Simple substitution + rotating orientation key, period 5 — English | 0.82 | 0.080 | 0.154 | 0.73 | not excluded |
| Simple substitution + rotating orientation key, period 6 — English | 0.72 | 0.194 | 0.274 | 0.55 | not excluded |
| Simple substitution + rotating orientation key, period 8 — English | 0.43 | 0.473 | 0.493 | 0.31 | untestable (power too low) |
| Simple substitution + rotating orientation key, period 10 — English | 0.16 | 0.433 | 0.796 | 0.49 | untestable (power too low) |

Notes. The p-value floor is 1/201 ≈ 0.005, set by the 200 planted texts. "Worst" takes the largest p over all 10 readings and transcriptions, so an exclusion marked "all variants" does not depend on any disputed glyph. The last numeric column is the detection test: is the real cipher better than doublet shuffles? It never is at p < 0.05 (the closest is 0.06, for the turn-encoding reading in English), which agrees with cjager13 (2026) and Cipher-Atelier (2026).

## Dorabella: which "pen habits" are real

Observed counts on the Hauer et al. consensus transcription (86 neighbour pairs). Each null column shows that null's mean, with the one-sided p in brackets (2,000 samples each).

| statistic | observed | plain shuffles: mean (p) | English, random key: mean (p) | English, notebook table: mean (p) | shuffles with the half-turn count fixed: mean (p) | shuffles with the same-axis count fixed: mean (p) |
|---|---|---|---|---|---|---|
| same-axis neighbours (Cipher-Atelier) | 41 | 25.6 (**<0.001**) | 21.0 (**<0.001**) | 25.8 (**<0.001**) | 37.0 (0.105) | 41.0 (1.000) |
| half-turn neighbours, same arc count (Hauer et al. 2021) | 13 | 5.2 (**<0.001**) | 3.6 (**0.002**) | 5.9 (**0.009**) | 11.6 (0.355) | 8.7 (0.065) |
| half-turn neighbours, any arc count | 27 | 12.6 (**<0.001**) | 10.9 (**<0.001**) | 15.4 (**0.003**) | 27.0 (1.000) | 20.2 (0.022) |
| share of same-arc neighbour pairs that are half-turns (christophemarc) | 0.57 | 0.22 (<0.001) | 0.14 (<0.001) | 0.21 (<0.001) | 0.45 (0.068) | 0.40 (0.036) |
| crossings between W={B,C,F,G} and V={A,D,E,H} (christophemarc posture blocks) | 18 | 36.3 (**<0.001**) | 43.2 (**<0.001**) | 39.0 (**<0.001**) | 30.4 (**0.002**) | 28.2 (**<0.001**) |
| fewest crossings over all 35 four-four splits | 18 | 32.3 (**<0.001**) | 32.6 (**0.001**) | 32.5 (**<0.001**) | 28.5 (**0.002**) | 25.7 (**0.001**) |

How to read it. Against plain shuffles and against enciphered English, with random keys or with the conventional notebook table, every statistic is extreme. This replicates Hauer et al. (2021), cjager13, christophemarc and Cipher-Atelier. The two right-hand columns are new: they ask whether a finding is still surprising *given* another one.

- Fix the number of half-turn neighbours, and same-axis neighbours (Cipher-Atelier) and the equal-arc refinement are no longer significant.
- Fix the number of same-axis neighbours, and some half-turn excess remains (p = 0.02–0.07 before any multiplicity correction).
- The W/V "posture block" effect survives both conditionings (p = 0.002 and 0.001).

The W split was chosen after looking at the data. The "fewest crossings over all 35 splits" row builds that choice into the statistic and survives too. **Conclusion:** the evidence supports two habits in the hand that wrote Dorabella, a tendency to turn the next glyph half round and a tendency to stay within one family of orientations. It does not support the four or five separate effects that have been reported.

## Unicity distance

Unicity distance U = H(K)/D is the amount of ciphertext beyond which a unique decipherment is expected. Here H(K) is the key entropy and D the redundancy of the plaintext model. D is measured on held-out text with the same 5-gram letter models the solver uses (English: 2.40 bits per letter, so D = 2.30 bits). True English is more redundant than a 5-gram model, so these are upper bounds on U as seen by the solver.

| cipher class | key entropy (bits) | unicity distance (letters) | text available |
|---|---|---|---|
| simple substitution, 20 used symbols (Dorabella) | 79 | 34 | 87 |
| simple substitution + rotating orientation key, period P=3 | 85 | 37 | 87 |
| simple substitution + rotating key P=6 | 94 | 41 | 87 |
| simple substitution + rotating key P=10 | 106 | 46 | 87 |
| simple substitution + columnar transposition, width 7 | 91 | 40 | 87 |
| homophonic, 20 symbols -> any letter | 94 | 41 | 87 |
| Z13: homophonic, 8 distinct symbols | 38 | 16 | 13 |
| Z32: homophonic, 29 distinct symbols | 136 | 59 | 32 |
| Z13/Z32: simple substitution (8 / 29 symbols, injective) [Z32 impossible: 29>26] | 36 | 16 | 13 / 32 |

Dorabella has 2 to 2.5 times the unicity distance for every class in the grid. So failing to find a solution is informative, provided the test has power, and the table above shows where it does not. Z13 and Z32 are below unicity even for the simplest models. No amount of computing can make either one yield a unique answer without outside information, such as a key, a crib fixed in advance, or a reused alphabet.

## Z13 and Z32: how cheap is a fit?

The rate at which random 13- and 32-letter windows of held-out English fit each cipher's repeat pattern (equal symbols must carry equal letters; homophonic substitution), from 1 million windows (for Z13 the strict-fit rate rests on 5 hits; winchxyz report about 1 in 2.1 million on a corpus of American fiction):

| cipher | strict fit (0 slips) | ≤ 1 slip | ≤ 2 slips |
|---|---|---|---|
| Z13 | 5.0e-06 | 7.8e-05 | 2.4e-03 |
| Z32 | 2.8e-04 | 1.2e-02 | 1.9e-01 |

The definitive negative work on these two ciphers is [winchxyz/zodiac-z13-z32](https://github.com/winchxyz/zodiac-z13-z32) (October 2026), whose numbers these reproduce. That project audited 43 published proposals. Our [Zodiac ledger](research/zodiac_claims.md) lists the proposals published since, or missed. Each one either gives no full plaintext, is a strict fit (which about 1 in 3,600 English windows also is), or needs slips or re-orderings that make fits cheaper still:

- nibzard's Z32 reading "…PLEASE RUSH TO EDITOR" (strict fit, but its language model was trained on Zodiac letters containing that phrase);
- maddiedreese's route reading (already audited by fadihathwa: 728 rival phrases fit the same route);
- dstampher's map-triangle geometry;
- Insphare's NEIL ? G KING;
- Nightlightsea's "A ONE K MANY M" (5 slips under the standard transcription).

## Methods

- **Solver** ([src/sa.c](src/sa.c)): simulated annealing over the key, scored by a letters-only 5-gram model with interpolated absolute-discount smoothing. Effort: 8–10 restarts × 150,000–400,000 moves per ciphertext. On planted 87-letter simple-substitution English it recovers 100% of letters (median).
- **Language models** ([src/build_lm.py](src/build_lm.py), [src/fetch_corpus.sh](src/fetch_corpus.sh)): Project Gutenberg texts, 90% for training and 10% held out. Planted plaintexts are drawn only from the held-out part. I/J and U/V are merged in planted Dorabella texts, as in Elgar's 24-cell table.
- **Nulls** ([src/shuffles.py](src/shuffles.py)): plain shuffles, and uniformly random *doublet-preserving* shuffles (Altschul–Erickson, sampled exactly through Wilson's algorithm), which keep every adjacent glyph pair and so every pen habit.
- **Tests** ([src/exp.py](src/exp.py), [src/analyze.py](src/analyze.py)): p_exc uses the real cipher's *best* run out of 8 seeds. This is conservative: it favours *not* excluding.
- **Compute**: every grid job runs on GitHub Actions ([.github/workflows/grid.yml](.github/workflows/grid.yml)); job specifications are in [jobs/](jobs/), and raw shard outputs are attached to the workflow runs.

## Limitations

- An exclusion holds only for the plaintext model tested: letters-only n-grams of 19th-century prose. A message in heavy dialect, private abbreviations, music or a code book is outside every row.
- "Excluded" means excluded *at this search effort*. More effort can only raise planted scores and the real cipher's score alike; the grid fixes both.
- The homophonic rows show a failure of method, not a property of the cipher.
- Transcription: 17 of 87 glyphs are read differently by at least one published source. Exclusions marked "all variants" survive every reading, but none of these readings may be the right one.
- The structural conditional tests use swap-MCMC samples that hold one statistic exactly fixed. They are not exact permutation tests.
- Two habits in the hand do not identify the mechanism. They are equally compatible with a doodle, a melody or an enciphering procedure.

## Reproduce

```sh
sh src/fetch_corpus.sh                    # corpora + language models (or download release lm-v1)
gcc -O3 -o src/sa src/sa.c -lm
python3 src/exp.py --cls mono --lang en --out results/raw/test/mono-en.s1.json
python3 src/analyze.py results/raw/test
python3 src/structure.py 2000             # structural replication
python3 src/zodiac_fit.py                 # Z13/Z32 fit rates
python3 src/unicity.py
```

## Citation

Please cite as: Frostbyrne (2026). *Short Cipher Ledger: a power-calibrated audit of what is ruled out for the Dorabella cipher, the Zodiac Z13 and Z32 ciphers, the Rohonc Codex, the Phaistos Disc, the Codex Seraphinianus and Inca khipus.* Zenodo. https://doi.org/10.5281/zenodo.24943394 (concept DOI; it always resolves to the latest version). See also [CITATION.cff](CITATION.cff).

## Credits

The Dorabella transcriptions are by Hauer, Choi, Hindle, Smallwood & Kondrak (2021/2025), Hartmeier (2017), Pelling (2012), Schmeh (2018), cjager13 (2026) and bugfishtm (2026). The Zodiac transcriptions use David Oranchak's scheme, via winchxyz/zodiac-z13-z32 (CC BY 4.0). The ledgers summarise the work of every project cited in them. Code is MIT-licensed; data and text are CC BY 4.0.
