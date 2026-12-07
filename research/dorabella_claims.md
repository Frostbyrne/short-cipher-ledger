# Dorabella computational claims ledger: summary

Compiled 2026-12-06. Machine-readable ledger: `dorabella_claims.jsonl` (370 claims, one JSON object per line). Each entry records location, claim_type, hypothesis tags, transcription, null model and sample count, statistic and value, multiplicity handling, planted-text power, the reproducing script, and flaws. Claim ids below (e.g. `cmarc-04`) refer to that file.

## Projects covered

| short id | repo | dates | entries (pos/excl/cand/desc) | transcription | test count / multiplicity |
|---|---|---|---|---|---|
| cjager | cjager13/Dorabella-cipher-tests | 2026-09..11 | 71 (16/50/0/5) | Jager CSV; consensus values at 23,32,34,85,86 from round 3 (round 2 misread pos 32 as 18) | ~100-135 families; per-script Bonferroni from round 2; no global correction |
| atelier | Cipher-Atelier/dorabella-cipher | 2026-10 | 55 (11/36/1/7) | Hauer 2021 Fig.2 + Hartmeier 2006 (differ at 34, 78) | ~40 families, >70 tails; called descriptive, no global correction |
| bourdeau | dbourdeau/cyphersolver (targets/dorabella) | 2026-09..12 | 82 (9/65/0/8) | Hauer 2025 consensus; own 1937-plate reading (17 changes); Schmeh/Jager/48-position union variants | ~103 numbered tests, 227 ledger rows; informal "reach control range" rule; no correction |
| cmarc | christophemarc/Dorabella_Cipher | 2026-11 | 36 (11/20/0/5) | Hauer 2025 (also Hartmeier 2017, Pelling 2012) | ~45 statistics, ~110 p/z; corrected only for the 35 W/V splits and lag look-elsewhere |
| 0xins | 0xInsiderhq/dorabella-cipher | 2026-09 | 38 (4/15/2/17) | own A-H x 1-3 (= Jager except 23,32,34,85,86) | ~12 families, >200 comparisons; Bonferroni only in run-3 arm B |
| bugfish | bugfishtm/cipher-dorabella | 2026-09 | 35 (2/13/1/19) | own; 9 ambiguous glyphs partly resolved toward the Cipher Foundation plaintext (circular) | ~15 families, 100+ p; uncorrected; `lab/*.py` scripts missing |
| mruck | mruckman1/dorabella1 | 2026-05 | 17 (4/6/2/5) | Hauer 2021 (Zenodo) | ~85 "moves" (not shipped); uncorrected |
| ltz | lessthanzero/cipher-lab | 2026-09..10 | 15 (4/8/1/2) | two incompatible strings in corpus.py: a real consensus string and a fabricated 23-type `DORABELLA_TOKENS` | claims 40,752 trials with Bonferroni; ledger not shipped |
| mhart | mhartwig123/dorabella_cryptanalysis | 2026-10 | 16 (4/9/0/3) | two internal strings that disagree at 10, 85 | >11,000 configs; no correction; no saved outputs |
| emil | emilianorlando-collab/dorabella_quantum_decoder | 2026-06 | 4 (0/0/1/3) | own, Hauer-like | no statistics; plaintexts private |
| noauto | NoAutopilot/cipher-lab | 2026-09 | 1 (desc) | Schmeh 2017 | test blocked (covering-letter text not found); cites Wase 2025 only |

Other GitHub hits were either empty or unrelated, or predate 2024: antonioiarrob-debug/Dorabella (empty), isadorxrs/mundinho-dorabella (zip only), ShadowWolf387 (2019), colinchoix (2021), and lessthanzero/awesome-historical-ciphers (a list).

---

## (a) Positive structural findings and independent replications

Unless stated otherwise, the counts are for the Hauer/consensus reading. "Independent" means a separate codebase. Every project ultimately reads the same few transcriptions, so the findings are not independent of transcription.

| # | Finding | Projects (ids) | Null(s) and strength | Caveats |
|---|---|---|---|---|
| P1 | **Half-turn (180 deg) adjacency.** 27/86 adjacent pairs vs about 12.6 expected | cjager-01/03, cmarc-04, atelier-04, bourdeau-10; bugfish-07 (same-ring variant); original: Hauer et al. 2021 | Plain shuffle: z=+4.58, 0/50k (cmarc); 0/5000 (bourdeau); p=2e-5 (cjager). English via notebook key: mean 15.3, p=0.0028 (cjager). Random-key English: mean 10.85, p=1.6e-4 | **Polarity shuffle that keeps the axis sequence gives only p=0.015 (atelier-04).** Most of the effect is axis preservation (P3), not reversal as such. Ranges 24-30 across readings (Hartmeier 29, Pelling 26) |
| P2 | **Same-arc mirror pairs ("Massey's 13").** 13 half-turns where the arc count repeats | cjager-02, cmarc-05, atelier-05, bugfish-07 (10 under its own reading); Hauer 2021 (13 vs 3.64) | Random-key English: 3.62, p=0.001 (cjager). Within-W/V-block permutation: p=0.00124 (cmarc). Polarity-within-axis shuffle: p=0.024 (atelier) | 7/500 Marco-key controls reach ≥13 (cmarc, unreported in their text). Counted after the feature was known |
| P3 | **Axis preservation.** 41/86 adjacent pairs share an axis (direction mod 4) | atelier-01/02/03; related: cmarc-09 (opposite directions have matching arc profiles, rank 1/105) | Fixed axes: p=8e-5. Best-of-105 pairings: p=0.0026 (Hartmeier 0.0005). Shuffle within arc groups: p=4.5e-5 | Only one project tests it as such. It is the cleanest general form of P1/P2 |
| P4 | **Quarter-turn deficit / larger mean turn.** 11 quarter-turns vs 18-20 expected; mean step 2.33 vs 2.01 | cjager-01/05, bourdeau-10/11 | 90 deg: P=0.02 (bourdeau). Mean step: P=0.010 | Largely implied by P1/P3. "No ±45 deg sweeps" (bourdeau NOTES) is not supported by its own doodle.txt |
| P5 | **Posture blocks W={B,C,F,G} vs V={A,D,E,H}.** 18/86 crossings vs 36.5 expected; F almost never touches V (1/46) | cmarc-01/02/03 only | Shuffle: Z=-4.76. Best of 35 splits: 0/1000 English MASC controls. F-V conditional: p=0.0014 | Single project. Split chosen post hoc but corrected for the 35 splits. English controls are slices of one ~3.4k-character text |
| P6 | **Adjacent-pair (bigram) structure.** Order beats plain shuffles but not pair-preserving shuffles. Repeated bigrams 19 vs 11.15 | bourdeau-09 (P=0.004, recomputed 0.0038), cjager-06/15 (p≈0.002), atelier-08/09, 0xins-11/23 (z +3.5..+5.5) | Plain shuffle: strong. Pair-preserving shuffle: gone (cjager-24 p=0.085; atelier-09 Hartmeier 36/99) | 0xins z is inflated (real best-of-3 variants at 4096 restarts vs nulls at 1 variant and 2048; 10 nulls). Doubles are not in excess (4 vs 5.0) |
| P7 | **Orientation x arc-count dependence** | cmarc-08 (chi2 40.2, p=6e-5), atelier-06 (MI 0.322 bits), cmarc-09 | Fixed-margin permutation | atelier: random glyph relabelings reach MI≥0.322 in 1.2% of cases, so this is weak alone. cmarc concedes that random MASC can produce a comparable chi2 |
| P8 | **Line-1 repeat cluster.** Symbols 15-23 have the pattern a b a a c d d a e | cjager-08 (1/1000 pair-preserving copies; post hoc); atelier-11 (fits FORLIMALVERN with 1 mismatch: analytic 0.25%, but **50% under trigram-preserving conditioning**) | as stated | Found by looking. Collapses under trigram conditioning. Related: cmarc-11 lag-31 line-ending repeat, look-elsewhere p=0.092 (NS) |
| P9 | **Notebook key / plain English cannot produce P1-P3** | cjager-01/02, atelier-07 (0/238 English windows reach 41 axis), bourdeau-12 (notebook mean 15.4 flips, P≥27 = 0.0005), cmarc-18 (0/500) | English through Elgar's notebook alphabet | bourdeau-15: English under a flip-maximising layout fits (P 0.71), but that layout was optimised to produce flips, so the fit is partly circular |
| P10 | **Row closure.** Glyph vectors in rows 1+2 nearly sum to zero | atelier-12 only | Trigram ensemble: 0.15% (Hartmeier 0.38%) | Collapses under stronger conditioning (26/29). Post hoc |
| — | **Single-test "passes", each dismissed as unreadable by its own project** | cjager-09 (symbol 38 = word gap, p=0.005), cjager-11 (notebook key with alternate symbols turned, p=0.0018), cjager-12 (WELLS crib, p=0.009), cjager-13 (crib check in Elgar's voice, p=0.002), cjager-14 (DEAR DORA, exploratory) | pair-preserving | About 5 chance passes are expected across cjager's ~100+ families |

**Claims that did not replicate, are refuted or are unsupported. Do not replicate these as structure:**
- ltz-01/02: lag-6 autocorrelation +5.08 sigma / "Nihilist period 6". There is no code. A check on the consensus string gives z=-0.27 at lag 6 and coset IoC z=-0.04.
- ltz-05: Dies Irae counterpoint 8/9, Z=2.79. It was computed on the fabricated token list, selected as the best of about 300 theme/offset combinations, and has no permutation code.
- mhart-01/03/05: period-7 "C-E-B-C" motif. The repo's own corrected `monte_carlo_sim.py` finds 0 occurrences (z=-0.10).
- mhart-04: "period-31" split. The actual line lengths are 29/31/27.
- mruck-06/07: Italian Δ=+0.62 and locked-alphabet z=+7.83. Both are retracted in the same paper.
- mruck-14: header orientation chi2, p=0.06, uncorrected (NS).
- cmarc-15: Liszt-fragment orientation profile r=0.75, p=0.03. The Liszt reading is the author's own; N=18.
- 0xins-27: orientation-channel MI z=+4.5 is cited as "the user's own measurement". Nothing in the repo computes it.
- 0xins-36: pitch disjunctness |z|≈2.6. It does not clear the project's own Bonferroni threshold of 2.7.

---

## (b) Coverage: cipher class x project

Codes:
- **A** = tested with a stated planted-text recovery or detection power of at least 80% at 87 characters, plus a null comparison.
- **w** = tested, but power is under 80%, unreported, or the test rests only on a runtime print or hard-coded value.
- **c** = cited or argued only.
- blank = not tested.

The ids give the main entries. "Power" is the project's own figure.

| Class | cjager | atelier | bourdeau | cmarc | 0xins | bugfish | mruck | ltz | mhart |
|---|---|---|---|---|---|---|---|---|---|
| MASC English | **A** 102/102 controls, ~99% letters (24,25) | **A** 12/12 Elgar letters (36); 16/16 news (20) | **A** 11/12 Elgar windows at 60 restarts (72) | w 1-5 controls, unreported (25,29) | w (uncorrupted not the focus) | **A** 40/40 (13), but LM built from Python docstrings | c (16) | c Wase (09) | w (07,08) |
| MASC German/French/Italian/Latin | **A** 95-100% (53-57) | | **A** en/it 10/10, la/es 9/10, fr 5/5 (20,76) | w 1 control each (25,26) | w (specificity only) | | w Italian, no power (04) | | w Italian solfege (14) |
| MASC Spanish | | | **A** 9/10 (20); Padgett reading rejected P=0.47 (43) | | | | | | |
| Other languages (nl, pt, sv, da, cy, pl, Irish) | | | w nl/pt/sv 0.94-1.0, da/cy/pl no power (56) | w Irish, unreported (26) | | | | | |
| Homophonic (≤2 signs/letter) | w 62-78% detect, 10-38% letters (62,71) | **A?** 7/8 ≥90%, n=8 only (27); CH3 0/4 (42) | w 3/4 (74); es 3/10 (20) | w (27) | | | w (15) | | w (07) |
| Noisy channel: ≤6 orientation/arc misreads | **A** 3-misread controls 90% (24) | **A** 2-4 errors 95-98% (33) | **A** 0.86-0.95 (73,79) | w (28) | | | | | |
| Noisy channel: ≥8 misreads, ins/del, misspelling rules | | | w 8: 0.56-0.79; 10: 1/4 (80) | | w 0-9/20, 4/12 (18,22,31,33) | | | | |
| Rotating/progressive key on orientation, fixed known alphabet | **A** period-3 shifts/turns 100% (34,35); dates/numbers 88-100% (47-52) | **A** autokey/progressive 26/32 and 24/24 (23,43); polarity automata 16/16, 12/12 (20-22) | **A** progressive 0.94-1.0 (53); w dial (25) | w (24,30) | w (28) | w chi2 argument, no power (06) | | w (03) | w (11) |
| Rotating key on orientation with unknown arbitrary base alphabet, period >3 | **A** only for period 3 (36: 85%) | w affine mod 24 (24) | c flip argument (71) | | | w periods 2-22, no power (12) | | | |
| Periodic Vigenère/Beaufort on letters, unknown key | w three alphabets 10% (37) | w 6/6 reused (31) | w context keywords only (45) | w 23,808 keys, unreported (31) | | w (12) | | w (04) | w (10) |
| Nihilist / Polybius coordinate | w (18) | w (30) | w keyword list (45); Pall Mall/Roe 4/4 (30) | w 1 control (32) | | | | w (03,11) | w (12; buggy) |
| Transposition (routes, reading orders) + MASC | **A** 98% (33) | **A** 11/12, 10/12 (25,26,45) | **A** 0.94-1.0 misaligned streams (60); w columnar/rail (55), reading-order (51) | w (25) | | **A** 7 reading orders (13); w composite hunt 8% (26) | w (13) | w (04) | w 7-col (07,08) |
| Keyed columnar transposition (arbitrary width/key) + MASC | | partial within 1,665 routes (26) | w (21,55) | | | w (26) | | | w (07,08) |
| Notebook (1920s) key and variants | **A** 100% (35,48,67,68,70) | **A** 12/12, 1218/1218, 24/24 (36-39,43) | **A** (47,64,65) | w 72,960 keys, unreported (30) | | | | | |
| Keyword-mixed alphabets | w unreported (29) | **A** via notebook-triplet families (36-39) | **A**-ish, controls recovered, n unclear (65,30) | | | w (16) | w (13) | w (08) | w (12) |
| Music: note-per-glyph melody vs corpus | **A** 95-100% (64-66) | **A**-ish QA 80 planted detected (48) | w Lullaby crib, no power (36,37) | w no planted check (21) | w (35) | | | w fabricated tokens (05) | w (02) |
| Phonetic spelling / private argot / styles | **A** 92-100% (45,46) | | **A** 6/6 for 25 classes (42); w 39 classes | w (28) | | | | w (10) | |
| Pitman/Taylor shorthand | | | c (41) | w (28) | | | w (02) | w (10) | w (13; 4-value table) |
| Consonant skeleton / heavy abbreviation | **A** vowels dropped / first letters 92-98% (45) | | w 2/4 (54) | | | | | | |
| Reversed / back-slang | **A** (45) | | **A** 0.86-1.0 (54) | w (29) | | **A** (13) | | | |
| Word-divider symbol / single null | **A** 85-100% (57,60) | | **A** 4/4 flips=spaces (40) | w (35) | | | | | w (09) |
| Multiple nulls / null classes | | w (29) | w not quantified (32) | | w ins/del (33) | | | | w (09) |
| Cribs / quotations / openings | **A** detection 95-100%, but the planted phrase itself was found only 6-14/60 (39-44) | w (35) | w mostly no controls (24,57,63,68) | w (31,33) | | w (17) | c (01) | | |
| Dates / numbers keys | **A** (30,47-52) | | w (45) | | | | | | |
| Fractionation: Trifid / lag | | **A** 12/12 survive top-8, 8/12 exact (44); lag 1218/1218 (40) | w Bacon/ternary 0.0-1.0 (48) | w Bifid, unreported (34) | | c (33) | | | |
| Morse | | **A**-ish 11/12, conditioned on representability (47) | w (49) | | | | | | |
| Differential / turn encoding | | **A** (43) | **A**-ish 5/6 (39) | w (36) | | | | | |
| Running key / book or index cipher | | | w running key on selected texts (50) | w depth 3x31, unreported (33) | | c book (33) | | | |
| Playfair / digraphic / nomenclator / polygraphic | | | w no power (35,58,61) | | | c (33) | | w (15) | |
| Grille | | | | | | w survey 8%, deepened 95% on few (26) | | w (04) | w (09) |
| Key change mid-message / separate header | | w no realistic power (14) | w no power (62) | | | | w header (13) | | |
| Homophonic + misreads; shape homophones from flips | w 39% letters (62) | | w 0.06-0.61 (81) | w (36) | | | | | |
| Syllabic / abugida | | | w 0.0-1.0 (66) | | | | | | |

Highlights:
- **Well covered by three or more projects at ≥80% power:** MASC English, MASC in the major European languages, ≤6 misreads, rotating keys over a known alphabet, the notebook key, and route transpositions + MASC.
  - The strongest single negatives are cjager-24, bourdeau-72 and atelier-36..39.
  - The bourdeau and cjager negatives are against Elgar-letter or English controls with matched restarts.
- **Shuffle nulls:** under plain shuffles, nearly every language score is above null (P6). Exclusions therefore depend on pair-preserving nulls (cjager, atelier) or on "controls far above" (bourdeau). Plain-shuffle "beats" are not evidence of language.
- **Same feature, different nulls:** for the half-turn habit, cmarc and bourdeau use a plain shuffle and cjager uses English through notebook or random keys. Only atelier controls for the axis sequence, and that drops p to 0.015.

---

## (c) Hypothesis classes no project tested with adequate power (>80% on planted text)

1. **Homophonic substitution with more than 2 signs per letter, or unconstrained homophony.**
   - Best results: atelier-27 (n=8, ≤ a few signs), bourdeau-74 at 3/4, and cjager at 10-38% letters recovered.
   - Homophony combined with misreads is also unpowered (bourdeau-81).
2. **Polyalphabetic keys over orientation with an unknown base alphabet and period >3**, including periodic Vigenère/Beaufort with an unknown key.
   - Only period 3 was powered (cjager-36). cjager-37 has 10% power.
   - bourdeau-71 excludes "any key layer" by argument only, conditional on its own flip layout.
   - bugfish-06/12 report no power.
3. **General Nihilist/Polybius coordinate ciphers with arbitrary keys.** Only keyword lists from context were tested (bourdeau-45), or no power was given (ltz, cmarc, mhart).
4. **Keyed columnar transposition of arbitrary width/key + substitution**, beyond enumerated route families (atelier-26 tested 1,665 routes; mhart, bugfish and bourdeau-55 are unpowered).
5. **Noisy channel with ≥8 misreads, insertions/deletions, or a systematic misspelling channel.** Results: 0xins 4-9/20 and 4/12; bourdeau 8 misreads 0.56-0.79, 10 misreads 1/4.
6. **Multiple nulls / null classes**, and **key change mid-message / separate header** (atelier-14, bourdeau-32/62, mruck-13).
7. **Digraphic and polygraphic systems:** Playfair, nomenclator or codebook, and Bifid. These were dismissed or tested without controls.
8. **Grilles** (bugfish survey recovery 8%) and **depth / one-time key reused across the 3 lines** (cmarc-33, unreported).
9. **Running-key / book / index cipher into a specific text.** This includes the July 1897 covering letter, which NoAutopilot proposed but which was blocked.
10. **True shorthand (Pitman/Taylor) as the glyph system.** Phonetic English, by contrast, is covered.
11. **Languages beyond the six major ones:** Dutch, Portuguese and Swedish are partly covered (bourdeau-56). Danish, Welsh, Polish and Irish are not.
12. **Music beyond note-per-glyph melody models:** rhythm or duration by arcs, quotation of specific Elgar themes (bourdeau-36/37 no power), and counterpoint (ltz used fabricated data).
13. **Syllabic / abugida readings**, and **shape homophony derived from flips** (cjager-62: 39% letters).
14. **Mechanisms that generate P1-P3 (axis preservation / half-turns) by construction**, such as a flip-inducing key, a mirror-writing habit, or a drawing rule combined with a cipher. Only bourdeau-15/25 and cjager-61/62/63 touch these, and all lack power or are circular.

## Reproducibility notes

- **Reproducible from repo code+data:**
  - cmarc `scripts/01..06` (structural stats; the refutation scripts point at `/home/user` paths).
  - cjager scripts (except tests that need a private Elgar-letters file and music21 corpora).
  - atelier `code/original/` structural scripts (round 1 audit.py, rounds 5-9).
  - mruck `chi2_header_test.py` and the move76/78 scripts.
  - mhart `monte_carlo_sim.py`.
- **Not reproducible:**
  - bourdeau: the missing top-level `lang` module, `elgar_register.txt` and cmudict. Several key numbers (P1 counts, bigram P, Padgett) have no output file, although the ledger agent recomputed P1 and P6 and they match.
  - bugfish: `lab/*.py` is missing.
  - ltz: the lag-6 result has no code.
  - emil: plaintexts are private.
  - atelier: the language model, corpus and dictionary are excluded, so its language-scored results can't be rerun.
- **Self-corrections to respect:**
  - cjager: the "Elgar key" used in early runs was not the notebook key; position 32 was misread; the "looks like English" p=0.18 is retracted; held-out p=0.0039 was a lucky seed.
  - atelier: round 7 retracts the language-order advantage under pair-preserving nulls.
  - bourdeau: step 16 is superseded by R26; R65 is retracted by R65b.
  - mruck: the Italian result and z=7.83 are retracted.
  - 0xins: its README line "never beat shuffles" contradicts its own e=0 z=+3.52.
