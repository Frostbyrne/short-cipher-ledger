# Rohonc Codex: what the sign statistics alone can and cannot rule out

Part of the [Short Cipher Ledger](https://frostbyrne.github.io/short-cipher-ledger/). **No decipherment is claimed.**

The Rohonc Codex (Budapest, MTA KIK MS K 114; 448 pages, paper of about 1530–40, script known otherwise only from four pages attached to a 1571 letter) has drawn three famous "readings": **Attila Nyíri (1996)**, Old Hungarian with the pages upside down; **Viorica Enăchiuc (2002)**, Vulgar Latin / proto-Romanian read right to left and bottom to top; and **Mahesh Kumar Singh with Bárdi (2004–05)**, Hindi in a Brahmi-type script read left to right. All three have been criticised on *internal consistency*: their own sign values contradict each other (Varga 2005; Láng 2010, 2019). Enăchiuc published no sign table at all. The current scholarly reading is Király & Tokai's (Cryptologia 2018, 2026): a code system with a word-level dictionary and Christian content.

This study asks a different and stronger question: **could *any* key, under each claimant's script model, turn the Rohonc sign stream into the claimed language?** It uses only statistics that do not depend on which sign stands for which value, so the claimants' different reading directions make no difference. Each hypothesis is a *family* with free parameters: homophones, ligatures and up to 2,000 whole-word signs. A family is excluded only if *no* member matches Rohonc. The test is run on two independent transcriptions and repeated with numerals neutralised. It is calibrated, so that a fresh text from the same family must pass.

## Results

| hypothesis (script model, language) | 2014 open transcription | Király & Tokai transcription | verdict |
|---|---|---|---|
| **Singh**: Brahmi-type abugida, one sign per akshara (Hindi) | fails frequency concentration under every treatment | fails concentration and hapax share under every treatment | **excluded** |
| **Singh, generous variant**: vowel signs drawn as separate glyphs | fails concentration under every treatment | fails concentration under every treatment | **excluded** |
| **Nyíri / Enăchiuc as letter-by-letter readings**: one sign per letter, with or without homophones and ligatures (Hungarian, Romanian, Latin) | sign inventory 24–85 against 976 | same, against 1,380 | **excluded** |
| Alphabet **plus whole-word signs** (Hungarian, Romanian, Latin) | compatible with 150–1,600 word signs | compatible with 400–1,200 word signs (Hungarian fails conditional entropy) | **not excluded** |

Key numbers (first 60,000 signs; "collapse" merges runs of the same sign, which neutralises stroke numerals such as I I I):

| corpus | sign types | share seen once | top-10 share | H1 (bits) | H(next \| previous) | immediate repeats |
|---|---|---|---|---|---|---|
| Rohonc, 2014 transcription, raw | 976 | 0.47 | **0.56** | 5.87 | 4.11 | 0.067 |
| Rohonc, 2014, collapsed | 982 | 0.48 | **0.54** | 5.96 | 4.14 | 0 |
| Rohonc, Király & Tokai, raw | 1,380 | 0.40 | **0.55** | 6.16 | 4.05 | 0.080 |
| Rohonc, K&T, numeral words removed + collapsed | 1,507 | 0.40 | **0.53** | 6.34 | 4.15 | 0 |
| Hindi, one sign per akshara | 667 | 0.14 | 0.30 | 7.09 | 4.25 | 0.002 |
| Hindi, Devanagari components | 59 | 0 | 0.53 | 5.08 | 3.90 | 0.005 |
| Hungarian, one sign per letter | 35 | 0.03 | 0.64 | 4.47 | 3.81 | 0.036 |

What is robust:

1. **No letter-by-letter reading can work.** Rohonc pairs an alphabet-like core (the 10 commonest signs cover 53–56% of the text in both transcriptions) with a tail of roughly 1,000–1,500 sign types, about 40–48% of them seen once. An alphabet reproduces the core but not the tail. Every alphabetic model compatible with Rohonc needs at least 150, and more typically 400–1,200, signs that stand for whole words. This independently supports Király & Tokai's code-system interpretation. It rules out readings, like Nyíri's and Enăchiuc's, that treat each sign as a letter.
2. **A Brahmi-type abugida cannot produce Rohonc's frequency profile.** One sign per akshara spreads frequency far too evenly (top-10 share 0.30 against 0.53–0.56). Splitting vowel signs into separate glyphs fixes concentration but collapses the inventory, and adding word-signs to rebuild the inventory dilutes concentration again. No member of either family fits, in either transcription, under any treatment, and calibration passes in every case.
3. **These statistics cannot tell languages apart** once a few hundred word-signs are allowed: Hungarian, Romanian and Latin all have compatible members in at least one transcription. Deciding the language needs a key-level test, such as Király & Tokai's dictionary checked against held-out passages.

## An instructive near-miss

On raw counts, every alphabetic family first appeared excluded. The single statistic it failed was the immediate-repeat rate: 6.7% of neighbouring Rohonc signs are identical, against at most 3.6% for any language rendering. But 46% of those repeats are the stroke sign `I` and another 18% are `H`, consistent with Király & Tokai's Roman-like numerals (`I I I`). Once runs are collapsed in Rohonc *and* in every planted text, the alphabetic families fit. That exclusion would have rested on numerals, so it is withdrawn. The Singh exclusion does not depend on repeats.

## Methods

- **Transcriptions.** (1) The anonymous 2014 "free and open" transcription, rev. 2.5, recovered from the Internet Archive: 422 page sides, 4,206 lines, 60,381 readable signs, 982 types, no word division. (2) Király & Tokai's transcription, fetched politely (2 s per request) from the public API of rechnitzer-kodex.hu: 441 folios, 4,372 lines, 29,984 words, 71,221 signs, 1,562 types. Editorial mark-up is stripped. Numeral words are identified from their dictionary's "numeral" tags. **Neither transcription is redistributed here**, since neither carries a licence. [`src/fetch_data.sh`](src/fetch_data.sh) re-fetches both.
- **Reference texts.** Bibles from eBible.org: Clementine Vulgate (Latin), Biblia Liberă (Romanian NT), Indian Revised Version (Hindi), Biblica NT (Hungarian), plus two Gutenberg Hungarian prose books. Bible text is a deliberate choice, given the Christian content found by Király & Tokai and Enăchiuc's "Vulgate paraphrase" claim.
- **Families** ([`src/family_sweep.py`](src/family_sweep.py), [`src/robust_sweep.py`](src/robust_sweep.py)):
  - homophones per unit: 1–16;
  - bigram ligature signs: 0–300;
  - whole-word signs for the commonest words: 0–2,000.
  These give 400 members per alphabetic family and 15–60 per Hindi family.
- **Statistics.** Sign types V, hapax share, top-10 share, conditional entropy H(Xₜ|Xₜ₋₁) and immediate-repeat rate, each over 20 random windows of 5,000 signs.
- **Match.** A member matches a statistic if Rohonc's window mean lies within 3 standard deviations of the member's. A family is excluded if no member matches every statistic.
- **Treatments.** raw; collapse (runs merged, applied equally to every text); numerals removed (strokes in the 2014 file, dictionary-tagged numeral words in K&T) and then collapsed.
- **Calibration.** For each family's closest member, a rendering of a *disjoint* stretch of the same language must pass the same criterion. It did in every reported case except the Hungarian family on the 2014 transcription under raw and collapse, where the criterion proved too strict. No exclusion is claimed from those cells.
- **Word-sign bound** ([`src/wordsign_bound.py`](src/wordsign_bound.py)). A fine grid of word-sign counts, 5 seeds each. A count is "compatible" if at least 3 of 5 seeds match on V, hapax and top-10.

## Limitations

- The reference languages are modern or early-modern Bible texts, not the 16th-century registers the claimants propose (and not Singh's "undocumented Brahmi variant"). The Singh exclusion depends on the *shape* of akshara statistics, which is stable across Hindi registers, but this has not been tested on early-modern Hindi.
- "Whole-word signs" in the families are assigned to the commonest words. A system that abbreviated rare words instead would have different statistics; that is a further family, not tested.
- The ±3 sd window criterion is a pragmatic consistency test, not a likelihood. It is calibrated, but it is not exact.
- Transcription granularity matters, which is why two independent transcriptions are used. Both agree on every robust conclusion above.

## Reproduce

```sh
sh src/fetch_data.sh                   # transcriptions (local use only) + Bible texts
python3 src/robust_sweep.py            # 2014 transcription
python3 src/robust_sweep_kt.py         # Király & Tokai transcription
python3 src/singh_components.py        # Singh split-matra variant
python3 src/wordsign_bound.py          # minimum number of whole-word signs
```

Credits: the 2014 transcriber ("sektu"); Király & Tokai, whose public API exists so their claims can be checked; styopr613's `DATA_PROVENANCE.md`, which mapped the sources and their terms. Code MIT; text and derived results CC BY 4.0.
