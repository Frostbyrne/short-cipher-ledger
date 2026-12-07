# Phaistos Disc: what 241 signs can and cannot decide

Part of the [Short Cipher Ledger](https://frostbyrne.github.io/short-cipher-ledger/). **No decipherment is claimed.**

The Phaistos Disc carries 241 legible stamped signs (one more is illegible) of 45 types, in 61 groups (31 on side A, 30 on side B), with 18 oblique strokes under group-final signs. Its shortness is the whole problem. This study measures, with planted controls, **which kinds of decipherment the text can discriminate at all**, and tests the one prominent decipherment whose complete key is available (Owens) against a matched null with known power.

Text: Evans numbering, outside-in, from [hp4k1h5/phaistos-disc](https://github.com/hp4k1h5/phaistos-disc) (MIT). It agrees with Wikipedia's transcription in all 61 groups; Ridderstad's transcription differs only in the disputed A24 stroke. Reference corpora are used for analysis only and are not redistributed: Linear B from DĀMOS (CC BY-NC-SA 4.0), 30,609 syllables, 73 sign types; Linear A from lineara.xyz, 3,176 syllables, 61 types; Cypriot syllabary from IG XV 1 (CC BY 4.0), 1,104 syllables, 53 types. All three were obtained as data files only.

## Key results

1. **The Disc is not a plain alphabet.** 241 letters of an alphabet never show 45 sign types (P = 0 in 4,000 windows), while syllabaries do so 53–85% of the time.
2. **The full sign inventory is about 57 (90% interval 46–75).** This is the first calibrated estimate, and it matches Mackay's 1965 figure.
3. **The Disc is too short for an unknown-key decipherment.** Even with the right language and its full corpus (Mycenaean Greek, 24,500 syllables), an annealing solver recovers a median 10% of a planted 241-syllable text, and genuine messages beat pair-preserving shuffles only 3% of the time. Every free-value decipherment is therefore statistically empty.
4. **Owens's Minoan key is not supported** by a matched-null test (p = 0.059). A mostly correct key would usually reach significance (power 0.77–0.94 for 80–100% correct values on planted Linear A), so the result leans against it, but the tiny and genre-mismatched Linear A corpus keeps this inconclusive.

## 1. Script class and sign inventory (E1)

**Question:** 2,000 windows of consecutive words, each totalling 241 signs, were drawn from each reference corpus. What do such windows look like?

| reference | true inventory | types in 241-sign windows: median (5–95%) | P(types ≥ 45) | P(types = 45 ± 3) | Chao1 median | Chao1 / true inventory, median (5–95%) |
|---|---|---|---|---|---|---|
| Linear B (syllabary, 73 signs in corpus) | 73 | 49 (36–56) | 0.711 | 0.288 | 58.0 | 0.79 (0.60–1.06) |
| Linear A (syllabary, 61 signs in corpus) | 61 | 47 (43–51) | 0.850 | 0.623 | 53.3 | 0.87 (0.78–1.11) |
| Cypriot (syllabary, 53 signs in corpus) | 53 | 45 (40–48) | 0.533 | 0.911 | 49.1 | 0.93 (0.81–1.09) |
| English letters (alphabet, 26) | 26 | 22 (21–24) | 0.000 | 0.000 | 23.0 | 0.88 (0.81–1.10) |
| Latin letters (alphabet, 26) | 26 | 21 (19–23) | 0.000 | 0.000 | 21.2 | 0.82 (0.73–1.02) |

Disc: 45 types, Chao1 = 50.1. Calibrated on syllabary windows, total inventory ≈ 57 (90% interval 46–75).

- **A plain alphabet cannot produce the Disc.** In 4,000 windows of 241 letters, no alphabet ever shows 45 types; the maximum is 24. An alphabetic reading (Ohlenroth's Greek, for example) needs roughly two signs per letter on average, a free parameter that also removes any unicity argument.
- **Syllabaries produce it routinely:** 53–85% of syllabic windows show at least 45 types.
- **First calibrated estimate of the full inventory.** Chao1, a lower-bound estimator, recovers 79–93% (median) of a syllabary's known inventory at this length. Correcting the Disc's Chao1 of 50.1 by that calibration gives about **57 signs (90% interval 46–75)**. This independently matches Mackay's 1965 point estimate of 56–57 and now comes with an interval: about 12 signs of the system probably never appear on the Disc.

## 2. Could anyone recover a syllabic substitution from 241 signs? (E2)

**Question:** suppose we knew the Disc's language and had a corpus of it. Could a solver find an unknown sign-to-syllable key from 241 signs?

- **Set-up.** Planted passages of 241 syllables, made of consecutive whole words from held-out documents, are enciphered with random one-to-one keys. They are attacked with a simulated-annealing solver scoring against a 3-gram syllable model trained on the other 80% of the corpus, at high effort (10 restarts × 400,000 moves). The same search is run on shuffled copies of each planted text and on the Disc.
- **Languages.** Linear B, i.e. Mycenaean Greek, gives the best-case corpus we have: 24,500 training syllables. Linear A is the language Owens and Davis propose for the Disc, with only 2,500 training syllables.

| corpus for the language model | median share of syllables recovered | passages with ≥ 50% recovered | power vs doublet shuffles (99%) | power vs plain shuffles (99%) | Disc vs its doublet shuffles (p) | Disc excluded? (p_exc) |
|---|---|---|---|---|---|---|
| Linear B (Mycenaean Greek) | 0.10 | 15% | **0.03** | 0.35 | 0.43 | no (0.72) |
| Linear A ("Minoan") | 0.08 | 0% | **0.03** | not run | 0.16 | no (1.00) |

**Reading:** this is the central limit of the Disc.
- **Even with the right language and its full corpus, an unknown-key substitution of 241 syllables is mostly unrecoverable.** Recovery succeeds only for unusually formulaic passages (15% of Linear B windows).
- **A genuine message is almost never distinguishable from a pair-preserving shuffle of itself** (power 3%). Even against plain shuffles, which keep only sign counts, power is 35%.
- **The Disc beats its plain shuffles (p = 0.016) but not its pair-preserving shuffles (p = 0.43).** Its detectable order is at the level of adjacent sign pairs, which its repeated groups and the fixed opening pair 02–12 already explain. Nothing beyond that is visible at this length.
- **The Disc therefore cannot be excluded or confirmed** as Mycenaean Greek or as the language of Linear A under *any* unknown syllabic key; neither test result means anything at this power.
- **Any decipherment that assigns values freely and then reports a fluent reading is, at this length, indistinguishable from the same procedure applied to nonsense.** A claim can carry weight only with values fixed in advance from outside the Disc (for example by sign-shape correspondence with Linear A or B) and tested as in E3, or with new text.

This turns the long-standing remark that the Disc is "too short to be deciphered" into a measured statement. The unicity distance for a 45-sign syllabic substitution, about 100 signs according to lessthanzero (2026), suggests 241 signs should be enough in principle. In practice, with real corpora and solvers, it is not.

## 3. Owens' Minoan key against a matched null (E3)

Owens (2007–2022; with Coleman, 2014) reads the Disc as Minoan, using sign values transferred from Linear A and Linear B. His published transliterations give a clean one-to-one key: each of 43 signs gets one syllable, for example 02 = *i*, 12 = *qe*, 31 = *ku*, 26 = *rja*, so A16 reads *i-qe-ku-rja*. The key was derived in [research/prior_art.md](research/prior_art.md).

- **Test.** The Disc is decoded with the key and scored by mean log-probability under a 3-gram syllable model of Linear A. The null permutes Owens' own values among the same signs 10,000 times, which keeps his value inventory and tests only the *assignment*.
- **Power.** Held-out Linear A passages of 241 syllables are decoded with the true key, with a growing share of sign values scrambled. Twelve of Owens' 43 values (*jo, no, pe, so, qi, ze, zo, dwa, swi, twe, rai, rju*) never occur in the Linear A corpus, so the planted runs hide the same share of values from the model.

| share of sign values correct | power (p < 0.05), 200 planted passages |
|---|---|
| 100% | 0.94 |
| 80% | 0.77 |
| 60% | 0.55 |
| 40% | 0.23 |
| 20% | 0.09 |

**Result:** Owens' key on the Disc gives **p = 0.059**, or 0.062 when the model is trained on all of Linear A. That is not significant.

**Reading:** if the Disc were written in the language of the Linear A tablets and the key were at least 80% right, this test would usually reach significance (77–94% of the time). It doesn't, though it comes close. The outcome is **inconclusive, leaning against a largely correct key.** Two caveats limit it:
- The Linear A corpus is about 3,000 administrative syllables, while the Disc is not an administrative list, so true power on the Disc is lower than on planted tablets.
- The key was built partly by comparing Disc words with Linear A vocabulary. That inflates any apparent fit, so a significant result would have needed further discounting; a non-significant one does not.

Earlier work: shandrokha (2026) tested Owens-derived values by lexical overlap against nine languages and found Minoan best (p = 0.032 uncorrected; p = 0.29 after Holm correction; 0.71 under a frequency-weighted null). The permutation-null and power analysis here is, to our knowledge, new.

## Methods and limitations

- **Planted windows** are runs of consecutive whole words drawn across documents until 241 signs, mimicking the Disc's word groups. Corpora are split 80/20 by document. Language models are trained on the 80% (3-gram, interpolated absolute discounting, [src/build_lm_gen.py](src/build_lm_gen.py)), and planted text always comes from the held-out 20%.
- **Solver**: simulated annealing over injective keys, with the alphabet size read from the model ([src/sa_gen.c](src/sa_gen.c)), 10 restarts × 400,000 moves per text. The same effort is used for planted texts, nulls and the Disc.
- **Nulls**: doublet-preserving shuffles keep every adjacent sign pair; plain shuffles keep only sign counts.
- **Not tested, because their complete keys are published only in print books:** Fischer (Greek), Faucounau (proto-Ionic), Aartun (Semitic) and Ohlenroth (alphabetic Greek). Achterberg et al. (Luwian) has a partial table online, but there is no open Luwian corpus to score against. The script-class result (E1) and the power result (E2) apply to all of them.
- **Limitations:**
  - The reference corpora are short and administrative.
  - The Disc's 61 groups are treated as words, but sign order within the spiral and the oblique strokes are not modelled.
  - All three transcriptions descend from the same editions (Evans, Godart, Duhoux); none was checked against photographs.
- **Reproduce:**
  - `python3 src/corpora.py` (after fetching the data files listed in [src/fetch_data.sh](src/fetch_data.sh))
  - `python3 src/e1_inventory.py`
  - `python3 src/e2_power.py linearb 60 10 400000 3` (with `E2_NULL=plain` for the plain-shuffle null)
  - `python3 src/e3_owens.py`
