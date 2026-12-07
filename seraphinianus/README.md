# Codex Seraphinianus: which process could have written the body text?

Part of the [Short Cipher Ledger](https://frostbyrne.github.io/short-cipher-ledger/). **Pre-registered**: the protocol ([PREREG.md](PREREG.md), sha256 `a06fdb84…`) was committed in `cdd6d06` before any statistic was computed on the Codex text.

Luigi Serafini's *Codex Seraphinianus* (1981) is written in an invented script. Serafini has said the script means nothing and felt like automatic writing. Wagner (2026) showed the body text behaves unlike natural language. This study asks the follow-up question with controls that are structured but not linguistic: **which generative process reproduces all of the body text's word-level statistics at once?**

## Results (primary, as pre-registered)

The Codex body text, as measured by Ponzi's OCR (303 pages, 42,393 word tokens after removing uncertain tokens), averaged over 20 windows of 10,000 tokens or 60 pages:

| statistic | Codex | natural language (best: Latin) | character Markov, order 4 | i.i.d. Zipf lexicon (best: V=50,000, a=1.0) | self-citation (best: W=200, m=0.9, r=0.3) |
|---|---|---|---|---|---|
| S1 types per 10k tokens | 5,144 | 4,807 | 5,514 | 3,915 | 6,791 ✗ |
| S2 hapax share | 0.825 | 0.725 ✗ | 0.842 | 0.779 | 0.828 |
| S3 reduplication / chance | 2.02 | 0.23 ✗ | 1.48 | 1.09 | 1.72 |
| S4 page locality (see note) | 0.82 | 1.14 | 0.75 | 0.85 | 1.43 ✗ |
| S5 Zipf slope | −0.83 | −0.71 | −0.82 | −0.90 | −0.59 ✗ |
| S6 near-repeats within 50 tokens | 0.219 | n/a | 0.182 | 0.003 ✗ | 0.297 |
| **family verdict** | | **incompatible** (best of 6 languages matches 3/5) | **compatible** (orders 3 and 4 match 6/6) | **incompatible** (best of 9 matches 5/6) | **incompatible** (best of 27 matches 3/6) |

✗ marks a statistic outside the 3-standard-deviation band. Calibration (an independent regeneration of each family's best member must pass against it) succeeded for all four families, so none of the verdicts is unreliable by the pre-registered rule.

**Scored against the pre-registered predictions:**
1. **F1 (natural language) incompatible: confirmed.** No language comes close on reduplication (0.06–0.78 across the six, against 2.02) or hapax share (0.60–0.73 against 0.83). This agrees with Wagner (2026).
2. **F3 (i.i.d. lexicon) incompatible on S6: confirmed.** A bag of words has almost no near-repeats (0.003 against 0.219).
3. **F4 (self-citation) compatible, the main hypothesis: FALSIFIED.** Copying from recent words with modification produces the near-repeats but also strong page locality, a flat Zipf curve and too many types. Across all 27 parameter settings, no member matches more than 3 of 6 statistics.
4. **F2 (character Markov chain) incompatible: FALSIFIED.** A chain of order 3 or 4 over the Codex's own pen strokes, with no lexicon and no memory beyond four strokes, reproduces all six statistics, including the reduplication excess and the near-repeat rate.

**What this means.** The body text's word-level statistics are what a *short-memory* stroke-by-stroke process produces: the next stroke depends on the last few, with no stored vocabulary and no copying from earlier text. That fits Serafini's description of automatic writing better than either a language or the copy-and-modify mechanism proposed for other asemic texts. It does **not** prove the text is meaningless. A language written in an unusual stroke encoding could in principle look like this, but no natural language tested does.

**Caveats.**
- The character chain was trained on the Codex itself, so it has an in-sample advantage. An order-4 chain over strokes can partly reproduce frequent word fragments. "No lexicon" here means no word list and no memory of earlier words, not zero knowledge of the hand's habits.
- S4 note: the implementation of "random page pairs" sometimes pairs a page with itself, which inflates the baseline. Memoryless processes therefore score about 0.75–0.85 rather than 1. Every text was measured the same way, so the comparison holds. The Codex's 0.82 therefore does not mean anti-locality. The sensitivity rerun below, with distinct pairs, measures it properly.

## Sensitivity analysis: corrected page-locality statistic

All four families were rerun with S4 computed on random pairs of *distinct* pages. **Every family verdict is unchanged:** F1, F3 and F4 incompatible, F2 compatible, and calibration passes for all four.

| | Codex | character Markov (orders 1–4) | i.i.d. lexicon (best) | natural languages | self-citation (best) |
|---|---|---|---|---|---|
| S4, distinct pairs | **1.27** (window sd 0.22) | 0.97–1.01 | 1.00 | 1.12–1.56 | up to 8.1 |

With the corrected statistic, memoryless processes score 1.0, as they should. The Codex shows weak page locality (1.27), within noise of both the memoryless processes and the natural languages. That fits Wagner's finding of no vocabulary shift at section boundaries. Copying from a long memory (self-citation with W = 200) produces far stronger locality than the Codex has, which is a further reason that family fails.


## Deviations from the pre-registration

1. **Generator bug fixed before use.** In the first run, the fresh-word routine shared by F3 and F4 started from a context that never occurs in the Codex, so every "fresh" word was the same fallback string. The run was stopped and fixed (each word now starts from a real word-boundary context), and F1–F4 were rerun. No F3 or F4 result from the buggy run is used. F1 and F2 do not use that routine; their first-run verdicts were the same.
2. **S6 is computed with an exact, faster algorithm** (substitution wildcards plus deletion keys over a sliding 50-token window). It returned the same count as the pre-registered pairwise definition on 200 random test sequences.
3. **Each family runs as a separate process**, because the shared machine limits job length. This has no effect on the results.

4. **Sensitivity analysis added after the primary run:** S4 recomputed with distinct page pairs, prompted by the bias found in the S4 implementation. It is reported separately and does not replace the primary result.

## Data and licence

The analysis uses Ponzi's 2023 neural-network OCR transliteration (pinned commit `6bc7c93`, sha256 `a0df6dc7…52c5a6`). The book is in copyright (Serafini is alive) and the transliteration carries no licence, so **neither is redistributed**. Only code and derived statistics are published. The transliteration encodes pen strokes rather than glyphs, which is why every statistic is defined at word level. Ponzi's own training labels show an 18% character disagreement (Furini 2026). OCR noise of that kind *lowers* exact-repeat statistics, so it cannot create the reduplication excess.
