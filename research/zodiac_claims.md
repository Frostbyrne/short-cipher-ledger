# Zodiac Z13 / Z32 claims ledger and replication-audit notes

Compiled 2026-12-06. Machine-readable version: `zodiac_claims.jsonl` (99 rows, one claim per line). Its fields are `id, repo, repo_date, file_section, claim_type, cipher, hypothesis, claim, transcription, null_model, n_samples, statistic, value, multiplicity, reproducibility, flaws, audited_by_winchxyz`.

How this was built:
- Every number was read from the repositories' own files (README, reports, result JSON/CSV). Nothing was rerun.
- The "flaws" column holds this audit's observations. Where a flaw comes from another repo's measurement, that repo is named.
- `audited_by_winchxyz` means one of three things:
  - YES: the claim is among winchxyz's 43 audited proposals.
  - PARTIAL: winchxyz tested the same claim or measurement, but not this repo's statistic.
  - NO: not covered.
- winchxyz finished on 2026-10-07 (commit 283893b). Anything published after that date is unaudited by construction.

## Repositories examined

| repo | last push | Z13/Z32 content | covered by winchxyz? |
|---|---|---|---|
| winchxyz/zodiac-z13-z32 | 2026-10-07 | 8-task negative study, lead workflow, audit of 43 proposals | (the audit) |
| doranchak/zodiac-killer-ciphers | 2026-03-01 | Oranchak's code/data; no new Z13/Z32 claims; no top-level license | n/a |
| nibzard/zodiac | 2026-09-29 | LLM-driven "autoresearch" solver; exact A* ensembles; Z32 "dominant reading" | **No** |
| dstampher/zodiac-z32-cipher | 2026-04-15 | GeoCSP funnel; IN THREE AND THREE EIGHTHS RADIANS TEN; geometry + "<1e-12" | Phrase yes (Z32-21); **geometry/enrichment/joint-p no** |
| maddiedreese/zodiac | 2026-08-01 | THREE AND THREE EIGHTHS RADIANS & SIX INCHES, affine route (29,8), La Honda | **No** (only a footnote on the "1969 Edition" imprint in research/z32_map.md) |
| ahmed-alhaj-sec/zodiac-cipher-investigation | 2026-10-17 | Z32 structure tests, Foxon re-audit, H4a design, Z340 reconstruction | **No** (post-audit) |
| JordanEmonoel/zodiac-short-ciphers | 2026-12-01 | ~40 tests: DOS key count, SBI joint key, joint model, map measurements, LLM tests | **No** (post-audit) |
| fadihathwa-star/z32-forensic-benchmark-v5 | 2026-11-29 | Audit of the Reese (maddiedreese) solution; grammar census; map registration | **No** (post-audit) |
| StanLapsus/the-mt-diablo-code | 2026-11-25 | Map-geometry coincidences (PDF only) | **No** (post-audit) |
| ashtonwallen/ciphers (zodiac/) | 2026-11-29 | Z13 name/phrase counts, loosened-reading rates, Z32 corpus fits, radians | **No** (post-audit) |
| Insphare/zodiac-z13 | 2026-05-14 | NEIL [X]. G. KING (Zenodo DOI) | **No** |
| Nightlightsea/Z13_name | 2026-11-27 | "A ONE K MANY M" / ANYONE (letters literal) | **No** (post-audit) |
| RadioZodiac13/Radio-Z13 | 2026-09-03 | "Radio" instrument; G.F.R.POSTE candidate | **No** |
| taufiq0205/zodiac-cipher-analysis | 2026-08-23 | ML family router; no candidates | No (nothing to audit) |
| praetorian-inc/zodiac-z32-cipher-research | 2025-03-21 | Praetorian proposal (not cloned, 110 MB) | Yes (Z32-23) |
| BudongJW, Firefighter2303, alexanderdfox, ghostsecktos33-web, Andreuvisk, RobotWhiteBread, doranchak/z32-digits-gps-experiment | various | Literature notes, tools, or private work; no quantitative Z13/Z32 claims published | n/a |

Search used: `gh search repos "z13" zodiac`, `gh search repos "z32" zodiac`, and `gh search repos zodiac cipher --updated ">2025-06-01"`, run 2026-12-06. That gave 44 hits; the Dorabella, block-cipher and font repos were dropped as irrelevant.

## Task 2a: what winchxyz did NOT do, or left open

These come from their own text: REPORT.md Appendix C, §8 and §7.5, the `open_threads` field of `results/summary.json`, and research/z32_map.md.

**Runs cut short by machine contention (Appendix C):**
- Full-scale `circles_distinct` phrase enumeration.
- Full-vocabulary 3-word searches beyond a sample. The 27M estimate is biased low; at least 1.78M were observed.
- Homophonic slip and filler-letter phrase runs.
- One-slip and name enumerations for the audit.
- The scrambled-isomorph dictionary comparison.
- The grammar null with 408 patterns (only 20 null patterns were used for the 1-in-3,907 comparison).

**Hypotheses never tested:**
- A cycling-aware homophonic *name* likelihood. They expect it to remove most homophonic name fits.
- Fillers between name parts; foreign name lists.
- Subsets of the letters-literal pins.
- Insert/delete misspellings.
- Transpositions of Z13 other than reversal.
- **A key model combined with transposition for Z32.** Their transposition test is weak by construction under a free key.
- **A converged joint Z13+Z32 key solver.** Their test detected 0 of 5 synthetic shared-key pairs.
- Treating Z32's crosshair or omega as a null.
- Arc-length readings of "inches along the radians".
- A spatially matched school null.

**Model limits:**
- The n-grams come from 1850-1945 American fiction.
- The cycling model is fitted on only two ciphers whose habits differ.
- Crime-site coordinates come from Wikipedia's location map.

**Data and evidence they say would settle things (§8, open_threads):**
- Higher-resolution images of the 20 Apr 1970 letter, to decide circles-one-vs-three (Bayes factor 10^2-10^4.5) and whether the `[` hook is deliberate.
- The illegible print code on the map inset, to date the map edition. The "1969 Edition" imprint is on the exemplar's legend panel, not on the mailed inset, so the edition is only inferred.
- A 1970 USGS Mt. Diablo quad, to fix the declination Zodiac could have used.
- More ciphertext under the same key.
- A pre-registered test on unseen data.

**Prior-art blind spots (§7.5):**
- YouTube transcripts (Let's Crack Zodiac episodes 23, 24 and 27 part 1).
- Reddit, Tapatalk, zodiackillersite.com, zodiackiller.com.
- The Baber Colab notebook, Medium, SSRN, and Foxon's PDF.

**Process caveats:**
- `results/summary.json` predates the lead workflow; REPORT and DECISION take precedence.
- Subagent summaries survive only in `results/synthesis/reports_and_reviews.json`.
- The language data is not redistributed, so a full rerun needs a Gutenberg/Norvig/Census rebuild, and `--download` picks a different Gutenberg sample over time.

## Task 2b: claims winchxyz did not audit

**Published before the audit (7 Oct 2026) but missed.** winchxyz's search list covered Cipher Mysteries, the T.C. blog, Stampher's GitHub and the Praetorian blog.

1. **maddiedreese/zodiac (2026-08-01).** Z32 = THREEANDTHREEEIGHTHSRADIANSSIXIN under affine route (29,8), endpoint La Honda. Claimed controls: p=.00049, .00534 and .01931. This is the most elaborate unaudited Z32 candidate. Main problems (R01-R04):
   - Its own frozen verdict was `RIVAL_CENSUS_FAIL_NOT_SOLVED`. A later goal amendment waived the external-prediction condition and loosened the endpoint criterion before the result was renamed a "proposed solution".
   - The route rests on a "1969 Edition" imprint that winchxyz says is not on the mailed inset.
   - The README and the amendment contradict each other on the role of the "12".
   - fadihathwa (post-audit) later found 728 grammar strings compatible with route (8,29) and Holm-adjusted p>0.70 on every component.
2. **dstampher geometry (2026-04-15).** winchxyz audited only the phrase and the point, not these:
   - Near-equilateral triangle, "1 in 37,000" (S03). The triangle doesn't even contain the solution point.
   - 87% of survivors at clock hours 8/10, "5.2x enrichment" (S04). This is a lexical artifact of the 1=31 lock: survivors end in EIGHT or TEN.
   - Joint p < 1e-12 (S05). It multiplies a filter rate by post-hoc geography.
3. **nibzard/zodiac (2026-09-29).** Exact A* ensembles (Z13: 52 readings within 4 nats). Z32 "dominant reading" ORSANFRANCALIFPLEASERUSHTOEDITOR, 3.44 nats clear. Problems (N02):
   - There is no null model.
   - The LM was trained 5x on Zodiac letters that contain "Rush to Editor" 10 times.
   - The enumeration code was never committed.
4. **Insphare/zodiac-z13 (2026-05-14, Zenodo DOI).** Candidate NEIL [X]. G. KING (I01). It treats the triple circle as a space or null, has no null model, and is ranked by name frequency.
5. **RadioZodiac13 (2026-09).** G.F.R.POSTE (X02). No null; the author concedes this.

**Published after the audit (unaudited by construction):**
- **JordanEmonoel (2026-12-01).** New statistics winchxyz lacks:
  - Density-of-states count, ~10^26 keys (J01).
  - Simulation-based-inference joint-key test, BF ~1 / 0.05 (J09). This addresses winchxyz's open joint-key item.
  - Joint cipher x phrase model, +2.6 bits on Z408, ~1.1 bits on Z32 (J13).
  - Grinell BF 0.35 (J14).
  - LLM generation tests (J15).
  - Pre-registered crosshair measurement (J16).
  - Key-size BF ~180 (J07).
  - Its "new" map-scale claim (J17) is not new: shaqmeister published it on 2026-05-12, and winchxyz F7.
- **fadihathwa (2026-11-29).** Audit of Reese: grammar census, Holm controls, map registration. It finds 5.30° map tilt against winchxyz's 4.6°, with a 2.5 km registration RMS (F01-F04).
- **ahmed-alhaj-sec (2026-10-15).**
  - Alphabet-size Monte Carlo rejecting a uniform 54-symbol alphabet (p=0.0248, uncorrected; H01).
  - Foxon re-derivation (H03).
  - An H4a design that duplicates winchxyz's Z32 carry-over test (H04).
  - An unsourced candidate point (H05).
- **StanLapsus (2026-11-25, PDF only).** New post-hoc coincidences:
  - BRS and Washington & Cherry 60.06° apart, "1 in 200" (L02).
  - Columbus Pkwy at clock line 10, 3.5 in (L03).
  - Nautical-chart compass rose, "1 in 8" (L04).
  - It also restates LHR 1 rad / 3 in at "2-6%", below winchxyz's wider-family 0.12-0.33 (L01).
- **ashtonwallen (2026-11-29).**
  - Name and phrase counts: 21 of 78M FIRST+LAST names (A01).
  - Loosened-reading rates: anagram 12.5% (A03).
  - Penn angle 60.5°, 31% chance (A06).
  - A zero-power "0 corpus windows" key-reuse test (A02).
- **Nightlightsea (2026-11-16).** "A ONE K MANY M / ANYONE", letters-literal anagram reading with no statistics (X01).

## Cross-repo disagreements worth checking

- **Map tilt:** winchxyz 4.6° (4.2-4.9); fadihathwa 5.30° (registration RMS 2.5 km); StanLapsus ~5°; JordanEmonoel 4-5°. **Scale:** 7.0-7.2 / 7.03 / 7.06 / 7.0-7.2 mi/in. The scale agrees across repos; the tilt differs by ~0.7°.
- **Penn angle:** winchxyz 60.28°; ashtonwallen 60.5° (coordinates ±1-2°). **Chance:** 0.18-0.51 against 31%.
- **Key carry-over to Z13:** winchxyz used a permutation test (curiosity, refuted); ashtonwallen used corpus-window matching (0 hits, no power). Don't treat the two as replications.
- **Z13 key-type BF:** winchxyz 10^2.7-10^3.8; JordanEmonoel ~180, or 1.8 with lazy homophone choice. Same direction, but the strength depends on the model.
- **Z32 key size:** winchxyz ≥45 symbols (posterior 0.94); ahmed rejects a uniform 54-symbol alphabet at p=0.0248, uncorrected across ~14 models.
- **Transcription:** nibzard and the older Oranchak wiki use `AENz8K8M8tNAM`. It has the same isomorph as `AENz0K0M0[NAM` but collides with Z32/Z340 symbols in cross-cipher tests. Note that `research/prior_art.md` in this project also quotes the older string.
- **Grammar fit rates for radian phrases:** winchxyz 1 in 3,907 (P=0.60); JordanEmonoel 371 of 943,093, p=0.14; Stampher 61 of 154,572; fadihathwa 13.05% compatible with some affine route. All say "no better than chance".

## Ledger (compact view; full fields in the JSONL)


### winchxyz/zodiac-z13-z32 (last push 2026-10-07)

| id | type | cipher | claim | null / n | statistic = value | multiplicity | repro | flaws | audited |
|---|---|---|---|---|---|---|---|---|---|
| W01 | descriptive | Z13 | 53 of 112,021,522 English 13-letter windows fit (1 in 2.1M) homophonic; 12 (1 in 9.3M) strict; pattern removes 21.0 bits (CI 20.6-21.4) of ~34 bits; ~1,500 expected fitting strings word-aligned (range 420-4,000) | Sliding-window count over 870 Gutenberg American fiction texts (114M letters); 6-gram entropy on held-out text / 112M windows; info estimate 40,000 samples | window fit rate; bits; 2^(H-C) = 1/2.1e6; 21.0 bits; ~1.5e3 fits | n/a (descriptive) | tools/nullmodel_windows.py, tools/nullmodel_info.js; reviewer rerun results/nullmodel/review/ | Expected-fit count spans 0.004 to 7,900 depending on assumed entropy rate (modelling choice); single-genre corpus (1850-1945 fiction). | self (this is the audit) |
| W02 | descriptive | Z32 | 29,475 of 112M windows fit (1 in 3,800; 1 in 4,465-5,361 in other corpora); 11.9 bits; 10^6-10^19 fitting English texts; strict substitution impossible (29>26) | Corpus window count / 112M windows | fit rate; bits = 1/3,800; 11.9 bits | n/a | tools/nullmodel_windows.py | Upper bound of 10^19 depends on 6-gram entropy; lower 10^6 assumes 1 bit/letter. | self (this is the audit) |
| W03 | descriptive | Z13,Z32 | 42% of random rearrangements of Z13's symbols and 25% of random 3-pair Z32 patterns are fitted by English at least as often as the real ciphers | Scrambled isomorphs (100 for Z13, 300 for Z32) / 100 / 300 | fraction of scrambles with fit rate >= real = 0.42 / 0.25 | n/a | tools/nullmodel_windows.py --scrambled13 100 --scrambled 300 | None noted; small scramble counts. | self (this is the audit) |
| W04 | descriptive | Z13,Z32 | 13-letter simple-substitution phrases: 1/12 exact recovery (default objective), 4/12 with 6-gram likelihood objective (Wilson CI 14-61%); 32 letters 8-9/12; Zodiac-style keys need 200-340 letters; solver beats truth 12/12 on Z32-pattern nulls | Synthetic ciphers from held-out English / 12 per length (10 at long lengths) | exact recovery count = 4/12 @13; 9/12 @32 (simple) | n/a | tools/nullmodel_lengthscan.js; results/nullmodel/review/review_objective.js | Short Zodiac-style points degenerate (encryptor gave homophones only to letters present; no repeats) - acknowledged; n=12 per cell. | self (this is the audit) |
| W05 | descriptive | Z13 | 1 in 12M = 26^8/26^13 (uniform letters, homophonic), not strict; real English 5.6x more often (1 in 2.1M); 213 fits / 0.5e9 tests matches rate 4.8e-7 | Analytic + name-list rate / n/a | rate = 4.8e-7 per FIRST LAST | n/a | tools/nullmodel_oranchak.sh | Corrects a mislabel in own literature notes. | self (this is the audit) |
| W06 | exclusion | Z13 | FIRST LAST fits (no fillers): 6/44 strict, 72/321 homophonic (male/female); 5.6-69M with 0-2 fillers; 0 of 36 suspects (386 renderings) fit canonical/bracket/reversed/crosshair/literal; 5 fits only under circles_distinct+fillers vs 5.48 expected | Matched random names drawn from census prior / 10,000 reps (suspects); exhaustive enumeration 416 cells | binomial/MC p for suspect fits = p=0.69; expected suspect fits under canonical 0.015 | None across variants beyond reporting all | tools/z13names_*.js; independent reviewer DP matched all 416 cells | Low power acknowledged (0.015 expected). Name lists US SSA 1900-1955 + Census only. | self (this is the audit) |
| W07 | exclusion | Z13 | Only ALFRED E NEUMAN and JUAN V CORONA fit canonical with one slip, both pre-selected because fitted to Z13; 0 fits after excluding them vs 0.2-0.9 expected | Random names / n/a | nominal p = 0.001 (selection artifact) | Flagged as selection artifact | results/z13names/review/ | - | self (this is the audit) |
| W08 | descriptive | Z13 | 25,761,330 simple / 148,816,201 homophonic fits from 60,006-word vocab; 22 (simple) and 64 (homophonic) at/above real-phrase median fluency; 3/22 and 9/64 pass grammar check vs 84% of real phrases; best A DEFINITIVE AT, ON THE DEFEAT OF, IN THE DESERT IS, SOUTH THE HOUSE | Fluency distribution of 2,002 real 13-letter phrases; coverage test / 2,002 real phrases | count above percentile = 22/64 | n/a | tools/z13phrases_enum.js, z13phrases_batch.js | circles_distinct at full scale and slip/filler runs not completed (Appendix C). | self (this is the audit) |
| W09 | descriptive | Z13 | Z13: 22 fits above median vs scramble median 13 (20% of scrambles >=22); best fit -8.31 vs scramble median -8.59; real same-profile phrases median 12 | Random rearrangements of Z13's 13 symbols / not stated in summary | percentile = 20th-percentile tail (p~0.20) | n/a | results/z13phrases/review/run_review.sh | - | self (this is the audit) |
| W10 | exclusion | Z13 | True phrase with Z13's profile ranks median 2 among its fits (top-1 6/20, top-10 17/20); Zodiac's own 13-letter windows rank median 58 of 4,151,724; Z13's top fits are fragments -> hypothesis disfavoured | Calibration with real phrases and Z408/Z340 windows / 20 phrases; Zodiac windows (n not in summary) | rank of truth = median 2; median 58 | n/a (final step labelled judgement) | tools/z13phrases_review_calib.js | Calibration n=20; disfavouring step is a judgement; vocabulary-limited (60k words, <=4 words in calibration). | self (this is the audit) |
| W11 | candidate_solution | Z13 | Best one-slip fit; matched by scrambles 8% of the time | Scramble null / not stated | p = ~0.08 | none | tools/z13phrases_review_slipnull.js | - | self (this is the audit) |
| W12 | exclusion | Z13 | First p=0.0008; FWER 0.0051 (4 transcriptions x 2 stats), 0.0102 both keys; pre-registered replication 0.0147 (primary 6-gram), 0.0096 (word), 0.039 over 12 tests; frequency-free 360-arrangement test 0.144; Z408 negative control 0.026/0.022 (failed control); Sidak over 51 analyses 0.23 (orig) / 0.87 (rep); BH q 0.12/0.23; Sellke BF bound 13.7/2.9 | 8 nulls: permuted key, glyph-class (+/- crosshair), iid letters, occurrence-weighted, two isomorph nulls, real Z408/Z32 windows / 10,000 draws per null (137 windows for window null) | best 6-gram, best word-segmentation, top-10 mean = rep p 0.0105-0.0246 (6-gram), 0.0052-0.0145 (word) | FWER within task; Sidak over 24 and 51 analyses; BH over 1,862 p-values; Bonferroni over 1,992 | Pre-registered (prereg.md hashed); tools/lead_replicate_*.js; independent brute-force matched | Effect mostly letter frequency + shared N=E; verdict refuted by 3 skeptics. | self (this is the audit) |
| W13 | exclusion | Z13 | DREAM A TORPEDO rank 3/456,976 (word) and 14th (6-gram) under circles_distinct; DR EAT A TORPEDO rank 348; TOTPEDO rank 174/676 canonical; 1.5-2.0% of random keys as fluent; LR 10-18 within transcription, 1.9-3.9 after look-elsewhere; joint chance 0.0051-0.0082 -> 0.23-0.34 over 51 analyses | Random keys (permute, stratified) / 10,000 | fraction of random keys >= fluency; likelihood ratio = 1.5-2.0%; LR 1.9-3.9 | Look-elsewhere over 5 circle transcriptions x 2 keys; Sidak over 51 | tools/lead_torpedo_null.js, lead_torpedo_derived.py | Theme lists built knowing the claim (acknowledged). | self (this is the audit) |
| W14 | exclusion | Z13 | Z408 key word stat p=0.25-0.29; best of 127 partial subsets FWER 0.026 (best stat), 0.05-0.12 (counts); best completion TREATY TO THE TO | Random keys / 20,000 (partial) | FWER = 0.026 | FWER over 127 subsets | tools/keyprior_z13subsets.js | - | self (this is the audit) |
| W15 | exclusion | Z408,Z340 | 47 shared symbols, 5 agree vs 2.64 expected | Random relabelling / not stated | p = ~0.12 | n/a | tools/key_analysis.py | - | self (this is the audit) |
| W16 | exclusion | Z32 | All p>=0.28 over 7 transcription variants; partial pins key-level p 0.67-0.93; joint key untestable (0 of 5 synthetic shared-key pairs detected; solver not converged) | Random keys / 1,000 (Z32 full pin) | p = p~0.8; >=0.28 | per-variant reporting | tools/keyprior_fullpin.js --ciphers z32.* | Joint-key test had zero power - reported as non-evidence. | self (this is the audit) |
| W17 | positive_structure | Z13 | BF 10^2.7-10^3.8 (allocation-model dependent); 0 of 20,000 phrases enciphered with Zodiac-style 54/63-symbol cycled keys give <=8 distinct symbols vs 24% simple; Z340-homophone check: profile 99x rarer (random choice), ~48,700x rarer (cycling) | Fitted cycling/allocation model from Z408+Z340; simulated encipherments / 20,000 phrases; 12.4M windows (skeptic check) | Bayes factor = 10^2.7-10^3.8 | n/a (model averaging over 3 regimes, key sizes 20-68) | tools/cyclemodel_pipeline.js | Fitted on only two ciphers whose habits differ; reviewer reduced original 10^3.3-3.8. | self (this is the audit) |
| W18 | positive_structure | Z13 | BF for distinct over one: 10^2.0 (simple), 10^2.8 (small homophonic), 10^4.5 (Zodiac-size); posterior 0.06-0.91 depending on image prior | Pattern likelihood under key models / n/a | Bayes factor = 10^2.0-10^4.5 | n/a | tools/cyclemodel_hyp.js | Posterior prior-dependent; only BF robust; images cannot settle. | self (this is the audit) |
| W19 | descriptive | Z13 | pooled n=28 synthetic ciphers: mean log10 rank change -0.29 (SE 0.10), sign test p=0.004; effective candidates 15.3->12.7 | Synthetic 13-letter model ciphers / 28 | two-sided sign test = p=0.004 | n/a | tools/cyclemodel_calib.js | Modest gain; singles out no candidate. | self (this is the audit) |
| W20 | positive_structure | Z13 | Smallest windows with Z13's repeat profile: 22 (Z408), 15 (Z340 written; 14 reading order) - reproduces Oranchak 2012; no 5-symbol window of Z408/Z340 has a symbol three times (new) | Exhaustive window scan of 748 solved symbols / 748 symbols | min window length = 22 / 15; 0 triples in 5-windows | n/a | tools/lead_priorart_windows.py | - | self (this is the audit) |
| W21 | positive_structure | Z32 | Pattern favours Zodiac-size key >=45 symbols (posterior 0.94), weak preference for strict Z408-style cycling (BF ~4); P=0.73 that three random pairs are this ordinary | Pattern likelihood / n/a | posterior / BF = 0.94; BF~4 | n/a | tools/cyclemodel_* | Assumes English plaintext. | self (this is the audit) |
| W22 | exclusion | Z32 | 2,980 restarts over 13 configs, no key repeated in top 200; best score -126.27 ordinary (Z32 -127.9 vs 12 null ciphers -129.1+/-1.8, z=0.14); solver beat truth on 12/12 nulls; 1,065 all-dictionary outputs ungrammatical | Null ciphers with Z32's exact pattern / 12 | z-score = 0.14 | n/a | tools/z32search_solve.js | - | self (this is the audit) |
| W23 | exclusion | Z32 | 80 of 88 theme words fit at every position; positive control with THREE in text moved cost only 1.4 points (p=0.098) -> test has no power | Null ciphers; positive control / 6 null ciphers; 4 seeds | crib cost = p=0.098 (positive control) | n/a | tools/z32search_*; results/z32search/cribs* | - | self (this is the audit) |
| W24 | exclusion | Z32 | 376,072 of 1,469,362,720 grammar derivations fit (1 in 3,907) = null median for random 3-pair patterns (P=0.60); reviewer grammar 1 in 2,365; audit grammar ~5.1M of 1.46e10 | Random repeat patterns with 3 pairs / 20 null patterns (quick); 408-pattern null not run | fit rate percentile = P=0.60 | n/a | tools/z32search_grammar.js | Grammar null with 408 patterns not completed (Appendix C). | self (this is the audit) |
| W25 | exclusion | Z32 | 51 read orders: held-out English fits 0-41 vs null median 25; one order p~0.04 (cols_tb_rl) as chance predicts; skip19 outlier = grammar artifact | Null per order / 51 orders | p = min ~0.04 | Not formally corrected (1 of 51 noted) | tools/z32search_*; results/z32search/orders | Weak by construction under free homophonic key; key model x transposition not run. | self (this is the audit) |
| W26 | descriptive | Z32 | True north 4.6 deg clockwise of map-up (4.2-4.9); scale bar ~9% too long: 7.0-7.2 ground mi per paper inch; crosshair 0-arm 1.9-3.2 deg CW of map-up (not magnetic north 16.9 E); Blue Rock Springs 0.5-1.1 mi beyond top edge; inset 6.7x8.1 in | n/a (georeferencing on two scans, independent geodesy) / landmark subsets | angle / scale = 4.6 deg; 7.0-7.2 mi/in | n/a | tools/mapgeometry_core.py; results/mapgeometry/review/independent.py | Known: shaqmeister 2026-05-12 (4.6 deg, 7.02 mi/in). Independent confirmation. | self (this is the audit) |
| W27 | exclusion | Z32 | 60.28 deg = 1.052 rad (5.2% over); chance some pair this close 0.18-0.51 | Random site pairs / not stated | p = 0.18-0.51 | n/a | tools/mapgeometry_radian.py | - | self (this is the audit) |
| W28 | exclusion | Z32 | 0.13 mi at 6.4 mi/in; p 0.01-0.05 (narrow integer families) to 0.12-0.33 (wider) at 0.25-mi tolerance; on mailed sheet 0.92 rad, 2.69-2.75 in; reads CCW against clockwise labels | Grid of radian/inch families / 20,000 trials | p = 0.01-0.33 | Family-width sensitivity only | tools/mapgeometry_radian.py --trials 20000 | Post hoc; angle known before (ZKF, Hodel, Grinell, DMW). | self (this is the audit) |
| W29 | exclusion | Z32 | p=0.07-0.14 after look-elsewhere | Random bearings with look-elsewhere / not stated | p = 0.07-0.14 | look-elsewhere | results/mapgeometry/ | - | self (this is the audit) |
| W30 | exclusion | Z32 | 2 of 44 claim points within 1 mi of a site (one by construction), p=0.05; grid points k=0.5-6 rad, n=0.5-12 in under 8 conventions: none within 1 mi in 4 main conventions; school test uninformative | Random points (not spatially matched for schools) / 20,000 | p = 0.05 | n/a | tools/mapgeometry_gridhit.py | School null not distance-matched (acknowledged). | self (this is the audit) |
| W31 | exclusion | Z13,Z32 | Z13: 10 compatible-but-chance, 5 incompatible, 3 untestable; Z32: 13/4/8; wiki: 1,148 of 1,153 fit; none supported | Enumerated dictionary fits, theme grammars, corpus windows, Zodiac's own windows / 3M theme samples; 300 null names; 1,000 null phrases | rank among fits; conflict counts = see audit.csv | n/a | tools/audit_check.js; results/audit/audit.csv | Fluency-rank argument for Z32 corrected in review; audit as of 2026-10-07 only. | self (this is the audit) |
| W32 | exclusion | Z32 | 2 conflicts = his declared misspellings; 15.3% of random English 32-letter windows fit with <=2 slips on that order | Random English windows on Foxon's order / not stated | fraction = 15.3% | n/a | tools/audit_check.js | - | self (this is the audit) |
| W33 | exclusion | Z13 | 0 of 423,922 distinct box orders fit (canonical, bracket, reversed); 91 homophonic orders only under circles_distinct, none with LIZABETH order; 0/92,464 columnar, 0/282,352 grid orders; 4-9% of random profile-matched names pass | Random profile-matched names / 300 names | pass rate = 4-9% | n/a | tools/lead_priorart_boxperm.py --names 300 | Method reconstructed from secondary accounts (Colab unreadable); low power. | self (this is the audit) |
| W34 | exclusion | Z32 | p=0.02 but controls HOUSE+GARDEN 0.03, PEOPLE+TOWN 0.02 -> geometry of repeats | Control word pairs / n/a | p = 0.02 | controls | results/z32search/pairs | - | self (this is the audit) |
| W35 | descriptive | Z13,Z32 | Negative release; limit is information, not computation | various / various | n/a = n/a | Sidak over 51 analyses | Full reproduction needs Gutenberg/Norvig/Census rebuild (not redistributed) | Language data not redistributed; Windows/Git-Bash tested. | self (this is the audit) |

### nibzard/zodiac (last push 2026-09-29)

| id | type | cipher | claim | null / n | statistic = value | multiplicity | repro | flaws | audited |
|---|---|---|---|---|---|---|---|---|---|
| N01 | descriptive | Z13 | Exact A*: 2/9/52/1007 distinct readings within 1/2/4/8 nats; best OGICALANATION; no dominant reading | None (model-relative enumeration) / exhaustive within margin | count within margin = 52 @4 nats; 1007 @8 | n/a | Enumeration tool lived in /tmp and is NOT committed; solver solve.py is | Not reproducible from repo; LM trained on Zodiac letters x5 + one Conan Doyle novel (tiny corpus); only repeat equalities enforced. | NO (not in audit; repo predates audit) |
| N02 | candidate_solution | Z32 | ORSANFRANCALIFPLEASERUSHTOEDITOR leads runner-up by 3.44 nats; only reading within 2 nats; 468 within 8 nats; claims Z13/Z32 'bracket the unicity distance from both sides' | None / exhaustive within margin | score gap (nats) = 3.44 nats | none | Enumeration tool not committed | No null: a 5-gram LM trained 5x on Zodiac letters (contains 'Rush to Editor' 10x, envelope addresses) will regurgitate its own corpus under only 3 equality constraints (winchxyz: 1 in 3,800 English windows fit Z32). Dominance reflects LM overfit, not information; contradicts winchxyz W22 (z=0.14, solver beats truth 12/12). Author concedes 'agreement with model, not confirmation' but README headline still states the unicity bracketing claim. | NO |
| N03 | descriptive | Z13,Z32 | Z13 name-ness max 0.48 (median 0.20); Z32 SF/Chronicle family 0.81, best other 0.67 | None / 1007 / 468 readings | LLM score = 0.48 / 0.81 | n/a | Needs proprietary API key (TYPESAFE_API_KEY) | LLM training data contains Zodiac literature (acknowledged); not reproducible without the service. | NO |
| N04 | descriptive | Z408,Z340,synthetic | Synthetic recovery 6/20 (340: 5/5, 100: 1/5, 32 and 13: 0/5); Z408 replay without crib to edit distance 6/408; Z340 gap +0.41 nats with true order | Synthetic ciphers / 20 | recovered count = 6/20 | n/a | solve.py (ZODIAC_BUDGET) | Z408 plaintext is in the LM corpus (acknowledged) - inflates Z408 replay. | NO |

### dstampher/zodiac-z32-cipher (last push 2026-04-15 (created 2025-12))

| id | type | cipher | claim | null / n | statistic = value | multiplicity | repro | flaws | audited |
|---|---|---|---|---|---|---|---|---|---|
| S01 | candidate_solution | Z32 | 2,044,224 generated -> 154,572 length 32 -> 61 pass 3 homophonic locks -> 54 inside map bounds; primary IN THREE AND THREE EIGHTHS RADIANS TEN (DMW 2019 phrase) | None (no null patterns) / 2,044,224 phrases | survivor count = 61 lock passes (1 in 2,534) | none | z32.py, verify.py, check_claims.py (stdlib) | Rejection rate (99.9974%) is a filter property, not evidence; winchxyz shows same grammar family fits at the null rate (P=0.60). | YES (Z32-21: unsupported) |
| S02 | descriptive | Z32 | 38.10995N 122.18535W; 1.15 mi from Blue Rock Springs, 2.47 mi from Lake Herman Rd; 'radians' read as clock hours (30 deg), 6.4 mi/in, declination 17 deg | n/a / n/a | distance = 1.15 mi | n/a | verify.py | Uses printed 6.4 mi/in (true inset scale 7.0-7.2) and a rectangular lat/lon 'map bound' (37.3-38.8N, 121-123W) not the mailed inset; 'radians' re-read as clock hours. | PARTIAL (winchxyz tested 10 o'clock/3 3/8 in point: unsupported) |
| S03 | positive_structure | Z32 | Sides 3.34/3.31/3.36 mi, max angle deviation 0.8 deg; Monte Carlo ~1 in 37,000 | Uniform random point in MD-Lake Berryessa-Presidio triangle with LHR-BRS edge fixed / 1,000,000 (seed 32) | fraction within 0.8 deg of equilateral = ~2.7e-5 | none | verify.py V7 | Triangle does not contain the Z32 solution at all; centroid vertex is derived from a post-hoc choice of 3 'cardinal' sites; tolerance set to the observed 0.8 deg; no look-elsewhere over site triples/shapes. Irrelevant to the cipher. | NO |
| S04 | positive_structure | Z32 | 87% of 54 survivors at clock hours 8 or 10; 5.2x enrichment vs uniform 2/12 | Uniform clock-hour expectation / 54 survivors | enrichment ratio = 5.2x | none | verify.py V8; output/z32_results.csv | Lexical artifact: 25 survivors end in EIGHT, 22 in ...S TEN. Lock 1=31 forces letter 2 = last letter, which IN/AT/ON-prefixed phrases satisfy with TEN (N) and EIGHT (T). The uniform null ignores the grammar; nothing geographic. | NO |
| S05 | positive_structure | Z32 | Conservative joint probability < 1e-12 | Product of survival rate x triangle-area/zone-area x 1/90 Presidio alignment / n/a | product of probabilities = <1e-12 | none | verify.py V5 | Multiplies a filter survival rate (not a null probability) by post-hoc geographic probabilities assumed independent; no multiplicity; invalid inference. | NO |
| S06 | descriptive | Z32 | 100-ft equilateral triangular depression 254 m NW, positive crop mark, absent 1964, visible 1982 | None / n/a | n/a = n/a | n/a | Imagery only | Pure post-hoc visual pattern; no null for triangle-like features near random points. | NO |
| S07 | descriptive | Z32 | Presidio 8.03, LHR 10.09, BRS 10.04, solution 10.00 | n/a (Presidio +/-2 deg assigned 1/90) / n/a | clock hour = 8.03/10.09/10.04 | n/a | verify.py V2 | Coordinates and 17 deg declination assumed; near-alignment of LHR/BRS bearings was noted before (Penn etc.). | PARTIAL (winchxyz Penn/LHR tests) |

### maddiedreese/zodiac (last push 2026-08-01)

| id | type | cipher | claim | null / n | statistic = value | multiplicity | repro | flaws | audited |
|---|---|---|---|---|---|---|---|---|---|
| R01 | candidate_solution | Z32 | Route position(i)=(8+29i) mod 32 from '1969 Edition' imprint; plaintext THREEANDTHREEEIGHTHSRADIANSSIXIN (cut mid-word, CHES supplied by July letter); 29-class key; endpoint La Honda | see R02 / n/a | repeat conflicts = 0 conflicts | n/a | scripts/reproduce_z32_solution.sh; clean-room validator 10/10 | Route source: winchxyz research/z32_map.md says the '1969 Edition' imprint is on the exemplar's legend panel, NOT on the mailed inset (edition inferred); ahmed notes 1968/1969 claims conflict. Chain of free choices: route from imprint digits, '.38'->3/8, '12'+'SFPD-0'->antipode 6, whole number from {0,3,6,9}; README says 12 is kept out of the fraction derivation while GOAL_AMENDMENT says 12 supplies the denominator bound. | NO (repo predates audit; not in 43 proposals) |
| R02 | positive_structure | Z32 | 48/99,999 same-multiplicity layouts as strong: add-one p=.00049; equality-layout 533/99,999 p=.00534; 90-token direct-digit family p=.01931; .37 decimal sensitivity p=.02 | Seeded random equality layouts; decimal and operator-family alternatives / 99,999 | add-one p = 0.00049 / 0.00534 / 0.01931 / 0.02 | none across the whole chain of interpretive choices | research/*_20260801.py; validators | Own frozen verdict RIVAL_CENSUS_FAIL_NOT_SOLVED (lower-complexity provenance; .37 control failed); a post-hoc GOAL_AMENDMENT waived the external-prediction condition and relaxed the endpoint criterion, then relabelled 'proposed solution'. Rules formalized after seeing the surface (WP1 report admits). Null randomizes layouts, not the analyst's choice of operators. | NO |
| R03 | descriptive | Z32 | 27/8 rad clockwise from the dial 0 and 6 printed inches: 8.5-17.0 px outside the tight 'La Honda' word box under 3 rotations; accepted as 'vicinity' | None / 3 rotations | pixel distance = 8.49-16.95 px | n/a | research/z32_highres_mailed_map_registration_* | Endpoint criterion loosened after miss; fadihathwa: closest approach of ray to La Honda 4,629 m, look-elsewhere p=0.13. | NO |
| R04 | descriptive | Z32 | 215,040 raw rows, 9,216 dedup, 20 complete repeat-compatible candidates, 1 primary | n/a / 215,040 | count = 20 complete | n/a | research/z32_end_to_end_rival_census_20260801.py | 20 complete rivals within own family alone; fadihathwa finds 728 grammar strings compatible with (8,29). | NO |

### fadihathwa-star/z32-forensic-benchmark-v5 (last push 2026-11-29)

| id | type | cipher | claim | null / n | statistic = value | multiplicity | repro | flaws | audited |
|---|---|---|---|---|---|---|---|---|---|
| F01 | exclusion | Z32 | 1,039,592 unique 32-letter polar grammar strings: 135,704 (13.05%) compatible with >=1 of 512 affine keys; 6,376 with literal-dial 16; 728 with (8,29); 8 of those contain SIX | Own grammar census / 1,039,592 | compatibility rate = 13.05%; 728 @ (8,29) | n/a | Z32_FINAL_AUDIT/route_engine/p02_route_families_audit.py; pytest 15/15 | Grammar is the author's own; reference metrics from another source lacked files. | NO (post-audit) |
| F02 | exclusion | Z32 | T1 random English matches >=1 of 512 affine keys 0.1308; T2 strict Q4 0.25; T3 literal-dial 0.4375; T4 SIX 84/715=0.117; T5 La Honda within 9 km Sidak 24x 0.133; T6 crosshair offset Mahalanobis 0.738; all Holm p>0.70 | Monte Carlo random English strings; combinatorial; map-registration scatter / 100,000 (T1) | raw p, Holm = Holm 0.70-0.875 | Holm-Bonferroni over 6 | Z32_FINAL_AUDIT/polar_geometry/p04_polar_and_competitors.py | Despite all-null controls the synthesis labels Reese 'DEFENSIBLE / CONDITIONALLY UNIQUE' and gives the 2D polar class 85% confidence (subjective, inconsistent with INCONCLUSIVE verdict). | NO |
| F03 | descriptive | Z32 | 20 GCPs: similarity RMS 2,498.6 m (LOOCV 2,789 m); map-up 5.30 deg CCW of true N; ruler scale 7.0281 mi/in; crosshair 0-arm 3.02 deg CW of image-up; crosshair 555-756 m from summit mark | n/a / 20 GCPs | RMS; angle = 5.30 deg; 7.03 mi/in | n/a | results/MAP_CALIBRATION_GCP.csv | Registration RMS ~2.5 km is large; 5.3 deg vs winchxyz 4.6 deg (4.2-4.9) - partly disagreeing; scale agrees with shaqmeister/winchxyz. | NO |
| F04 | descriptive | Z32 | SHA-256 frozen 1,170 candidates: 42 hits in literal-dial 16, 280 in affine 512 | n/a / 1,170 | hits = 42 / 280 | n/a | outputs/11_blind_test_summary.json | Shows many rivals of the same form fit the Reese route. | NO |

### JordanEmonoel/zodiac-short-ciphers (last push 2026-12-01)

| id | type | cipher | claim | null / n | statistic = value | multiplicity | repro | flaws | audited |
|---|---|---|---|---|---|---|---|---|---|
| J01 | descriptive | Z32 | ~10^26 keys score at least as well as typical true 32-letter text | Wang-Landau density of states (validated by exact counts on tiny cases) / n/a | key count = ~1e26 | n/a | rust/dos, python/dos_run.py | - | NO (post-audit) |
| J02 | descriptive | Z13,Z32 | Z32 key ~136 bits, unicity ~43 symbols; Z13 simple ~11; perfect behaviour model gains <=8 bits vs ~86 needed for Z32 | Analytic (3.2 bits/letter redundancy) / n/a | bits = 43 symbols; 8 bits | n/a | rust/ciphermap, python/behavior_ceiling.py | Redundancy 3.2 bits/letter assumption drives unicity. | NO |
| J03 | descriptive | synthetic | Similar to AZdecrypt on 112 synthetic ciphers; at 32: 5-14% letters, 0 solved; longer search finds wrong text beating truth 10/10 | Synthetic ciphers / 112; 10 | accuracy = 0 solved @32 | n/a | rust/zsolve, python/az_compare.py | - | NO |
| J04 | exclusion | Z13 | 0 of 63,898 13-letter windows fit | Corpus windows / 63,898 | count = 0 | n/a | python/z13_analysis.py | Corpus far too small to be informative (winchxyz rate 1 in 2.1M => expected ~0.03). | NO |
| J05 | exclusion | Z13 | Exact fit ~1 in 11M FIRST LAST combos (men born 1920-50); one error 1 in 40,000 to 1 in 5M; no named suspect fits | Census/SSA name combinations / not stated | fit rate = 1/11e6 | n/a | python/z13_errors.py, z13_errors2.py | Mostly duplicates winchxyz W06 (Python output in Portuguese). | NO |
| J06 | exclusion | Z13 | At chance in every family vs matched control lists | Matched control word lists / not stated | p = at chance | n/a | rust/z13slang, rust/zodjoint | - | NO |
| J07 | positive_structure | Z13 | Simple, transposition, Vigenere fit 8-distinct profile; Zodiac homophonic does not; key size 90% interval 26-35, BF ~180 vs Zodiac-size key (1.8 with lazy homophone choice); robust to variants except circles distinct (10 distinct, 1.9% of Zodiac windows) | Simulated 16 families; likelihood over key sizes 26-90 / 2.4M simulations | Bayes factor = ~180 (1.8 lazy) | n/a | rust/goodturing, rust/ciphermap, rust/transcr | Strongly model-dependent (1.8 vs 180); agrees in direction with winchxyz W17 (10^2.7-3.8). | NO |
| J08 | positive_structure | Z13,Z32 | Bayes factor 38-40 -> RETRACTED (statistic chosen after looking) | Post-hoc statistic / n/a | BF = 38-40 (retracted) | none | python/kinship.py | Retracted by author. | NO |
| J09 | exclusion | Z13,Z32 | Simulation-based inference classifier (AUC 0.8 on real Z408/Z340 pairs): BF ~1 with large keys, ~0.05 if Z13 used a small key | Simulated shared/unshared key pairs / not stated | Bayes factor = ~1 / 0.05 | n/a | rust/sbisim, python/sbi_train.py, results/sbi/RESUMO.txt | winchxyz listed a joint Z13+Z32 test as untestable/open; this is a new attempt. | NO |
| J10 | exclusion | Z32 | 5 of 47 shared symbols same letter, p=0.16 | Random relabelling / not stated | p = 0.16 | n/a | python/key_reuse.py | Actually tests Z408 vs Z340 key agreement (same as winchxyz W15), not Z32 decoding. | NO |
| J11 | exclusion | Z32 | Grammar of 943,093 phrases (3,333 direction/distance pairs): 371 fit vs random-pattern median 174; p=0.14 | Random patterns with same repeat structure / not stated | p = 0.14 | n/a | python/z32_grammar.py | Replicates winchxyz W24 direction with independent grammar. | NO |
| J12 | exclusion | Z32 | p=0.57 (fits), 0.43 (sites hit) vs sites rotated about Mt Diablo; power 6% | Rotated sites / not stated | p = 0.57 / 0.43 | n/a | python/z32_places.py | Power 6% - uninformative (acknowledged). | NO |
| J13 | descriptive | Z32 | Habits: Z408 cycling c=0.65, Z340 written order 0.36, error rate ~2%; joint model +2.6 bits on Z408 held-out (truth top 10% in 74% of windows; KS 0.028), no gain on Z340; Z32 ~1.1 bits on meanings, top-20 overlap 0-2 across 3 priors | Held-out Z408/Z340 windows; simulations / not stated | bits gained = +2.6 (Z408), ~1.1 (Z32) | n/a | rust/z32joint | Fails to transfer to Z340. | NO |
| J14 | exclusion | Z32 | Bayes factor 0.35 under joint model; lands outside San Francisco at measured scale | Joint model / n/a | Bayes factor = 0.35 | n/a | python/ext_targets.py | Audited by winchxyz too (Z32-09 unsupported); BF is new. | PARTIAL (claim audited, statistic new) |
| J15 | exclusion | Z32 | Constrained Qwen sampling: 3 of 4,800 legible direction+distance; 8,141 LLM-template phrases: 0 fit (~2 expected) | Expected fit rate / 4,800; 8,141 | count = 0 vs 2 expected | n/a | python/qwen_constrained.py, llm_templates.py | Requires local LLMs. | NO |
| J16 | exclusion | Z32 | Pre-registered: vertical arm 2.6 deg from paper vertical (not within 3 deg of 16.9); circle radius ~0.30 in / 2.1 mi (not whole) | Pre-registered thresholds / n/a | angle = 2.6 deg | n/a | python/map_measure/ | Agrees with winchxyz (1.9-3.2 deg). | PARTIAL (winchxyz measured same arm) |
| J17 | descriptive | Z32 | Content ~7.0-7.2 mi/in vs printed 6.4; true north 4-5 deg CW of paper vertical; labelled 'new' (no earlier report found) | n/a (8 landmarks + ruler photo) / 8 landmarks | scale = 7.0-7.2 mi/in | n/a | results/map_measure_out.txt | FALSE NOVELTY: shaqmeister (forum 2026-05-12, 7.02 mi/in, 4.6 deg) and winchxyz F7 (2026-10-07) published it; repo cites winchxyz elsewhere (B1). | PARTIAL (same measurement already in winchxyz) |
| J18 | descriptive | Z32 | 1,788 effective meanings -> 225 (paper 1.9 bits, land 0.2, cipher 0.9; ~3 bits; 4-6 missing) | n/a / n/a | bits = ~3 bits | n/a | python/onpaper.py, landsea.py | - | NO |

### StanLapsus/the-mt-diablo-code (last push 2026-11-25)

| id | type | cipher | claim | null / n | statistic = value | multiplicity | repro | flaws | audited |
|---|---|---|---|---|---|---|---|---|---|
| L01 | positive_structure | Z32 | Ends 215-391 m from LHR turnout; ~2-6% chance of coincidence | not documented (PDF) / not stated | p = 0.02-0.06 | not stated | PDF only, no code | Known before (ZKF ~2011, Hodel 2010, Grinell, DMW); winchxyz: 0.01-0.05 narrow / 0.12-0.33 wide, and 0.92 rad / 2.7 in on the mailed sheet; post hoc. | PARTIAL (same coincidence audited by winchxyz) |
| L02 | positive_structure | Z32 | 60.06 deg apart; ~1 in 200 | not documented / not stated | p = ~0.005 | not stated (pair chosen among sites) | PDF only | Post-hoc pair selection among >=5 sites and many angle targets (radian, clock hours); no look-elsewhere shown. Related to Penn's BRS-Presidio 60.28 deg. | NO |
| L03 | candidate_solution | Z32 | Only nearby stretch matching sunlight-triggered bomb drawing; 'plausible; low confidence'; best point 38.0950N 122.1440W | None / n/a | n/a = n/a | n/a | PDF only | Qualitative terrain matching; no null. | NO |
| L04 | positive_structure | Z32 | ~1 in 8 | not documented / not stated | p = ~0.125 | none | PDF only | Weak, post hoc. | NO |
| L05 | exclusion | Z32 | It is one of 20 of 64 distances on the same line that pass the cipher test | Enumeration of distances / 64 | fraction passing = 20/64 | n/a | PDF only | Consistent with winchxyz. | PARTIAL |
| L06 | descriptive | Z32 | ~7.06 mi/in; sheet rotated ~5 deg | n/a / n/a | scale = 7.06 mi/in | n/a | PDF only | Matches shaqmeister (7.06 in Sept 2026) / winchxyz. | PARTIAL |
| L07 | descriptive | Z32 | LHR corridor ~4 in 10; point ~1 in 5; ~9 in 10 no bomb; <1 in 10 any single text | None / n/a | subjective probability = 0.4 / 0.2 | n/a | PDF only | Unquantified priors. | NO |

### ashtonwallen/ciphers (zodiac/) (last push 2026-11-29)

| id | type | cipher | claim | null / n | statistic = value | multiplicity | repro | flaws | audited |
|---|---|---|---|---|---|---|---|---|---|
| A01 | descriptive | Z13 | 21 of 78,089,588 13-letter census FIRST+LAST combos fit (3 also strict); weighted 3.6e-8; F+MI+L 296; F+M+L 3,057; 2-word (top 20k) 19; 3-word (top 3k) 334; 26 of 28.2M corpus windows (18 distinct, 2 word-aligned: ON THE DEFEAT OF) | Exhaustive enumeration / 78M names; 28.2M windows | count = 21; 26 | n/a | zodiac/tools/z13_names.py, pattern_windows.py | Claims 'Z13 can say anything is wrong' - conflates small list-limited counts with the space of possible messages (winchxyz: ~1,500 English fits, millions with fillers). | NO (post-audit) |
| A02 | exclusion | Z13,Z32 | 0 corpus windows consistent with either partial key plus repeat pattern (Z13 and Z32) -> 'does not use the key as is' | Corpus window match / 28.2M windows | count = 0 | n/a | zodiac/tools/pattern_windows.py | Near-zero power: Z13 fit rate is ~1/2M windows before pinning 6 letters, so 0 hits are expected even if the key was reused; winchxyz's permutation test is the appropriate one. | NO |
| A03 | exclusion | Z13 | Random census names fitting: <=1 letter wrong 1.5e-5 (FL)/4.8e-5 (FML); <=2 wrong 1.4e-3/1.8e-3; any transposition (anagram) 12.5%/13.0% | 400,000 random 13-letter census names (weighted) / 400,000 | rate = 12.5% anagram | n/a | zodiac/tools/z13_loose.py | Anagram rate higher than winchxyz box/columnar rate (4-9%) because 'any transposition' is broader. | NO |
| A04 | exclusion | Z13 | MARVIN MERRILL: 5 conflicts, fits only as anagram (~1 in 8 random names do); Baber's ~71M generated names would leave ~9M fits; ALFRED E NEUMAN 1 letter off, ~1 in 65,000 random names that close | Random names / 400,000 | rate = 1/8; 1/65,000 | n/a | zodiac/tools/z13_loose.py | Consistent with winchxyz W33. | PARTIAL (claims audited; new rates) |
| A05 | descriptive | Z32 | 8,143 of 28M windows (1 in 3,500), 7,548 distinct, 394 word-aligned | Corpus windows / 28M | rate = 1/3,500 | n/a | zodiac/tools/pattern_windows.py | Agrees with winchxyz W02. | PARTIAL |
| A06 | exclusion | Z32 | Penn BRS-Presidio angle 60.5 deg; random sites as close 31%; no magnetic bearing within 12 deg of whole radian (random do better 93%) | Random sites / not stated | p = 0.31; 0.93 | n/a | zodiac/tools/radians.py | Site coordinates approximate +/-1-2 deg; 60.5 vs winchxyz 60.28 deg. | PARTIAL |
| A07 | exclusion | Z32 | Agrees with 2 of 30 Z340-key glyphs and 1 of 27 Z408-key glyphs | n/a / n/a | agreement count = 2/30; 1/27 | n/a | notes only | No null for agreement count. | PARTIAL |
| A08 | descriptive | Z13,Z32 | Solver cracks Z408 from scratch (96% letters); at <=200 letters wrong answer outscores truth in every trial; Z13/Z32 outputs (OFTHEREMENTOM) no better than for random patterns | Random patterns / not stated | score = n/a | n/a | zodiac/tools/short_solve.py, length_curve.py | - | NO |

### ahmed-alhaj-sec/zodiac-cipher-investigation (last push 2026-10-15)

| id | type | cipher | claim | null / n | statistic = value | multiplicity | repro | flaws | audited |
|---|---|---|---|---|---|---|---|---|---|
| H01 | positive_structure | Z32 | Rejects uniform 29-symbol alphabet and English homophonic 1-3 symbols/letter; uniform 54 borderline-rejected p=0.0248; consistent with 63-500 symbols and 5-20 symbols/letter | Monte Carlo repeat distribution per model / 20,000 per model (pre-registered 100,000; deviation disclosed) | two-sided p = 0.0248 (u54) | none across ~14 models | z32_structure/run_structure.py | Many models tested at alpha 0.05 without correction; 1-symbol/letter rejection is trivial (29>26). Partly conflicts with winchxyz (key >=45 posterior 0.94; 54 not rejected). | NO (post-audit) |
| H02 | exclusion | Z32 | p=0.788, 0.490, 0.510, 0.457 for printed-order variants O1-O4; power 0.10 (2/20 English controls) | Permutation null / 20 controls | p = 0.46-0.79 | 4 orders (Bonferroni planned) | z32_checkpoint/ | Uninformative (power 0.10) - acknowledged. | NO |
| H03 | exclusion | Z32 | 204 configurations, 34 valid readings, 2 agree with figure layout; literal TWELVEINCHESALONGTHETHREERADIANS satisfies all 3 pairs in no config (paper's order 1 of 3); p=0.417 over 3,544 phrases (null destroys positional structure) | Phrase permutation null / 3,544 phrases | p = 0.417 | n/a | z32_independent_audit/ (needs Foxon PDF) | Consistent with winchxyz W32 (2 conflicts = declared misspellings). | PARTIAL (Foxon audited by winchxyz) |
| H04 | descriptive | Z32 | Designed, not run; synthetic power 0.963 at full symbol matching, 0.583 at 80%; type I 0.010 | 999 letter-value permutations / 300 replicates/scenario | power = 0.963 | Bonferroni over 4 orders (alpha 0.0025) | z32_h4/calibrate_h4.py | Calibration uses uniform 3 symbols/letter, not real Z340 key (acknowledged); winchxyz already ran this test (W16: p>=0.28). | NO |
| H05 | candidate_solution | Z32 | 13.352 mi from Mt Diablo, bearing 284.461; nearest registered radial 6.348 deg off (1.476 mi); not supported under registered conventions; provenance unknown | Registered radial conventions / n/a | offset = 1.476 mi | n/a | z32_phase5_audit/analysis/reproduce_models.py | Source of the candidate not recorded. | NO |
| H06 | descriptive | Z340 | Pre-registered M5 matcher: 68.2% held-out letter agreement (Wilson 0.609-0.748); not a reproduction | Majority baseline 13.5% / 170 held-out positions | accuracy = 0.682 | n/a | z32_checkpoint/methods/ | Calibration only; Z32 work halted pending this. | n/a |

### Insphare/zodiac-z13 (last push 2026-05-14)

| id | type | cipher | claim | null / n | statistic = value | multiplicity | repro | flaws | audited |
|---|---|---|---|---|---|---|---|---|---|
| I01 | candidate_solution | Z13 | Converges on NEIL ? G KING (score 0.9465, surname rank #35); rivals RYAN ? D WARD 0.7012, RYAN ? T HART; 19 initials remain | None (no random-name null) / SSA 1930-75 male + Census surnames | name-frequency score = 0.9465 | none (several structural hypotheses tried: M=space, 0=space, 0=null) | separator_hypothesis.py, null_extended.py, rank_candidates.py | No null: treating the thrice-repeated circle as space/null removes the main constraint; the two 'independent' hypotheses share the same remaining constraints; score is a frequency prior; strict bijectivity is an assumption Zodiac never used; winchxyz crosshair_null/circles results show thousands of name fits once constraints are relaxed. | NO (repo predates audit) |
| I02 | exclusion | Z13 | Railfence/columnar 0 hits; Vigenere/Beaufort (14 keys) 0; Caesar 26 shifts 0 name hits; 3,394 self-reference windows 0 | None / 3,394 windows | hits = 0 | n/a | transposition_test.py, vigenere_test.py, self_reference_test.py | 14 keys is not an exhaustive Vigenere test. | NO |

### Nightlightsea/Z13_name (last push 2026-11-16)

| id | type | cipher | claim | null / n | statistic = value | multiplicity | repro | flaws | audited |
|---|---|---|---|---|---|---|---|---|---|
| X01 | candidate_solution | Z13 | Reads 'A ONE K - MANY M' (reward taunt) and 'ANYONE'; 13 punch-card holes coincidence | None / n/a | none = n/a | none | Images only | Post-hoc rearrangement (reversal, mirroring) chosen to fit; no null; winchxyz letters_literal: no English word sequence fits by substitution. | NO (post-audit) |

### RadioZodiac13/Radio-Z13 (last push 2026-09-02)

| id | type | cipher | claim | null / n | statistic = value | multiplicity | repro | flaws | audited |
|---|---|---|---|---|---|---|---|---|---|
| X02 | candidate_solution | Z13 | Letters G,F,R,P,O,S,T,E 'appear within' the 13 via the instrument; POSTE (phase 1) withdrawn; author says null controls still needed | None (acknowledged) / n/a | none = n/a | none | HTML simulators; docx/pdf | Combinatorial instrument with free parameters; acknowledged it 'can produce attractive coincidences by chance'. | NO |

### taufiq0205/zodiac-cipher-analysis (last push 2026-08-23)

| id | type | cipher | claim | null / n | statistic = value | multiplicity | repro | flaws | audited |
|---|---|---|---|---|---|---|---|---|---|
| X03 | descriptive | Z13,Z32 | Z13 and Z32 ranked 'combined cipher' but 5/7 and 4/7 features outside training range; classical decoder recovers 3.2% of Z408; no candidates | Synthetic families / n/a | class probability = n/a | n/a | python -m src.phase6 | Extrapolated classifier; no claim. | NO |

### praetorian-inc/zodiac-z32-cipher-research (last push 2025-03-21)

| id | type | cipher | claim | null / n | statistic = value | multiplicity | repro | flaws | audited |
|---|---|---|---|---|---|---|---|---|---|
| X04 | candidate_solution | Z32 | Brute-forced ~24,000 combinations (per winchxyz) | n/a / ~24,000 | n/a = n/a | n/a | scripts in repo | Per winchxyz: multi-step with free parameters. | YES (Z32-23: indistinguishable from chance) |

### Transcriptions used

winchxyz, dstampher, maddiedreese, fadihathwa, JordanEmonoel, ashtonwallen and Insphare use the Oranchak ASCII scheme (`AENz0K0M0[NAM`, `C9J|#Ok[AMf8?ORTGX6FDVj%HCELzPW9`). winchxyz is the only repo that systematically runs variants: 5 for Z13, 6 for Z32, plus `letters_literal` and Z32 reversed. JordanEmonoel tests every single-symbol merge and split. nibzard uses the older wiki scheme, which has the same isomorphs. ahmed uses the typeset transcription from arXiv:2403.17350, not checked against images. Nightlightsea uses a Unicode reading with the letters read literally.
