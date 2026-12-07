# Phaistos Disc: prior-art survey for a statistical project

Compiled 2026-12-07. Each claim is tagged by how far I could check it:
**[V]** I read it in a primary or near-primary source online during this survey.
**[S]** It comes from a secondary source, such as a search snippet, a press article or a Wikipedia summary.
**[M]** It comes from my background knowledge and I could not check it online. Confirm these before citing them.

Local artefacts made during the survey:
- `canonical_text_wp.json`: the machine-readable text, parsed from the Unicode transcription on en.wikipedia.
- `scripts/parse_wp.py`, `scripts/compare_ridderstad.py`, `scripts/owens_align.py`: the code that does the parsing, the source comparison and the derivation of Owens' sign values.
- `raw/`: the fetched sources (wikitext, Omnika HTML, text extracted from the PDFs).

---

## 1. Canonical machine-readable text

### 1.1 Conventions
- **Sign numbering.** Signs are numbered 01–45 after Evans (Scripta Minoa, 1909). Godart (1995) kept this numbering and supplied the sign names (PLUMED HEAD = 02, SHIELD = 12, and so on). Unicode follows it exactly: sign *n* is U+101CF+*n* (U+101D0–U+101FC). U+101FD is PHAISTOS DISC SIGN COMBINING OBLIQUE STROKE. Unicode encodes the signs only, not the text. **[V]**
- **Reading order.** The text runs clockwise, from the rim inward to the centre, so on the disc it reads right to left. It starts at the radial line marked with five dots on each side. Groups ("words") are numbered A1–A31 and B1–B30 in that order. This is the consensus, following Evans 1921, Godart and Duhoux. **[V]** Some dissent:
  - Ohlenroth, Aartun, Georgiev and Martin read outward.
  - Stawell, Timm and F.G. Gordon read side B first.
  - Revesz (2022, *Mediterranean Archaeology & Archaeometry* 22(1)) argues from stamping experiments that the text was printed left to right. **[S]**
- **Oblique strokes ("virgules").** These are incised with a stylus, not stamped. They always sit under the last sign of a group (in the outside-in reading). The convention is to write them as `/` after that sign. There are 18 in all, 10 on side A and 8 on side B. **[V, recounted]**
- **Counts.**
  - 242 sign positions: 123 on side A and 119 on side B.
  - 241 identifiable tokens, because one sign in A8 is illegible.
  - 45 sign types, 61 groups (31 on A, 30 on B), 53 distinct group forms.
  - Group lengths range from 2 to 7 signs: {2:6, 3:16, 4:21, 5:13, 6:2, 7:3}.
  - I recomputed all of these from the parsed text, and they match the frequency table on Wikipedia. **[V]**
  - The "241 vs 242" discrepancy in the literature is entirely the A8 illegible sign.

### 1.2 Text (Evans numbers; `/` = oblique stroke; `??` = illegible)

Source S1 is the Unicode transcription on en.wikipedia "Phaistos Disc" (wikitext fetched 2026-12-07), which I parsed code point by code point. Wikipedia's separate numerical transcription, which cites Achterberg et al. 2004, matches it exactly.

**Side A**
```
A1  02 12 13 01 18/     A12 02 12 32 23 38/     A23 02 12 27 14 32 18 27
A2  24 40 12            A13 39 11               A24 06 18 17 19/   (stroke disputed)
A3  29 45 07/           A14 02 27 25 10 23 18   A25 31 26 12
A4  29 29 34            A15 28 01/              A26 02 12 13 01
A5  02 12 04 40 33      A16 02 12 31 26/        A27 23 19 35/
A6  27 45 07 12         A17 02 12 27 27 35 37 21 A28 10 03 38
A7  27 44 08            A18 33 23               A29 02 12 27 27 35 37 21
A8  02 12 06 18 ??      A19 02 12 31 26/        A30 13 01
A9  31 26 35            A20 02 27 25 10 23 18   A31 10 03 38
A10 02 12 41 19 35      A21 28 01/
A11 01 41 40 07         A22 02 12 31 26/
```
**Side B**
```
B1  02 12 22 40 07      B11 02 26 36 40         B21 22 29 36 07 08/
B2  27 45 07 35         B12 27 25 38 01         B22 27 34 23 25
B3  02 37 23 05/        B13 29 24 24 20 35      B23 07 18 35
B4  22 25 27            B14 16 14 18            B24 07 45 07/
B5  33 24 20 12         B15 29 33 01            B25 07 23 18 24
B6  16 23 18 43/        B16 06 35 32 39 33      B26 22 29 36 07 08/
B7  13 01 39 33         B17 02 09 27 01         B27 09 30 39 18 07
B8  15 07 13 01 18      B18 29 36 07 08/        B28 02 06 35 23 07
B9  22 37 42 25         B19 29 08 13            B29 29 34 23 25
B10 07 24 40 35         B20 29 45 07/           B30 45 07/
```

### 1.3 Other sources compared against S1
- **S2: Ridderstad 2010.** "Lunisolar Calendrical Symbolism on the Phaistos Disk", *Anistoriton* 12(2), Appendix 2, as transcribed on Omnika (https://omnika.org/texts/919). I compared it to S1 by script. All 61 groups are identical. The **only difference is that A24 has no stroke** in S2. **[V]**
- **S3: Owens 2022.** "Minoan Rhapsody" PDF, daidalika.hmu.gr. This is a syllabic transliteration rather than numbers. Aligning it with S1 gives a **perfectly consistent one-to-one sign→syllable map** across all 61 groups, with every group length matching. So Owens' underlying text has the same structure as S1. **[V]** His underscore marks (strokes) differ from S1 in two places:
  - He gives **no stroke on A24**.
  - He **restores a stroke on A8** and reads the illegible sign as 20 (his NE).

These three sources are **not independent epigraphic readings**. All of them derive from Pernier, Evans, Godart and Duhoux. Two independent autopsy-based editions exist but I could not consult them:
- Godart 1995 (pp. 99–109 cover corrections and the illegible sign).
- Duhoux 1977, *Le disque de Phaestos* (Leuven).

**[M]** Neither is online. Nothing above has been checked against photographs.

### 1.4 Known disputes, to model as variants
1. **A8, last sign: illegible.** Godart reads 03 or 20, less probably 08 or 44. It could also be a 46th type. **[V, via Wikipedia citing Godart p.101]**
2. **A24 stroke.** Wikipedia keeps it "for consistency with published sources" but says high-resolution images show "just a crack". Ridderstad and Owens omit it. **[V]**
3. **Possible extra radial divider in A28 or A31 near the centre of side A.** It is over-stamped by sign 03, between 10 and 38. Most scholars ignore it. **[V]**
4. **Erasures and over-stampings.** Godart lists corrections at A1 (02-12-13-01), A4+A5 (29-29-34; 02-12-04), A8 (12), A10, A12 (12), A16 (12-31-26?), A17 and A29 (second 27?), B1 (12-22), B3 (37?), B4 (22-25 over the same), B10 (07?-24?-40?) and B13. **[V, via Wikipedia citing Godart 1995 pp.99–109]**
5. **Internal inconsistency on Wikipedia.** It lists hapax 43 at "B4", but every transcription places it in **B6**. **[V]**
6. **Achterberg et al. renumber the signs.** An independent repo notes their centre groups as A31 = [45,2,36,11,22]. Do not mix their numbers with Evans numbers. **[S]**
7. **Exact repeats, a structural fact to preserve in any null model.**
   - A3 = B20 (29 45 07/)
   - A14 = A20
   - A15 = A21
   - A16 = A19 = A22 (02 12 31 26/)
   - A17 = A29
   - A28 = A31
   - B21 = B26
   - The span A14–A17 (first three signs) recurs as A20–A23, giving the 15-sign exact repeat cited by Giorgi & Baldacci 2026. Sign 02 is group-initial in all 19 of its occurrences, and 13 of the 17 occurrences of 12 follow 02. **[V, recomputed]**

---

## 2. Published decipherments: hypotheses table

The "Values?" column says whether a sign-value table is available (YES/NO). "Dir" is reading direction: in = rim to centre. "Tested?" means tested statistically by anyone against a proper null.

| Claim | Language / type | Values? | Dir | Sample reading | Tested? |
|---|---|---|---|---|---|
| Hempl 1911 | Ionic Greek, syllabic | partial (Harper's) | A first, in | A: *A-po-su-la-r...* | no |
| Stawell 1911 | Homeric Greek | partial | B first, in | *ἄνασσα κῶθί ῥα* | no |
| Schwartz 1959 (JNES 18:105–112) | Mycenaean Greek via Linear B | partial | A first, in | — | no |
| Faucounau 1975/1999/2001 | "proto-Ionic" Greek, acrophonic syllabary | YES, in his books (L'Harmattan) [M] | A first, in | *ka-s (a)r-ko-syo / pa-yi-s / a-ri-o* "Arion son of Argos is without equal" | no. Duhoux (2000) critiques it philologically, e.g. the inconsistent consonantal *s* (D12) |
| Georgiev 1976 | Hittite | ? | A first, out | — | no |
| Fischer 1988 (*Evidence for Hellenic Dialect in the Phaistos Disk*, Lang); *Glyph-Breaker* 1997 | Greek dialect, syllabic | YES in book, not online [M] | A first, in | 02-12 = *E-qe* "hear ye" | no |
| Best & Woudhuizen 1988; Achterberg, Best, Enzler, Rietveld, Woudhuizen 2004 (3rd ed. 2021) | Luwian hieroglyphic-based | YES in the monograph, partial on Wikipedia: 01 = SARU, 02 = a₂, 12 = tu, 11 = SOL SUUS, 39 = Tarhunt; the stroke is a 46th sign read *-ti* | A first, in | *a-tu mi-SARU sa+ti / pa-ya-tu / u Nna-sa-ti...* "In Mesara is Phaistos. To Nestor..." | Partly. Chavadakis 2026 (GitHub) scored a Luwian key on "Achterberg's phonetic transcription" (Z = 4.8), but his own negative control showed the token score is ~94% frequency-driven and he withdrew it |
| Aartun 1992 (Harrassowitz) | Semitic | in book [M] | A first, out | — | no |
| Ohlenroth 1996 (Niemeyer/De Gruyter) | Greek, **alphabetic** with many homophones | in book | A first, out | — | no. Homophony gives him free parameters that defeat any unicity argument |
| Martin 2000 | Greek (A) + Minoan (B), alphabetic | ? | out | — | no |
| Timm 2004/2005 | syllabic, Linear A comparison; identifies ~20 of 45 signs with Linear A/B | partial | B first | e.g. 12 = *qe*, 43 = *ta*, 31 = *ku* (shape analogies widely shared) | no |
| Owens (2007– ) & J. Coleman (Oxford, 2014) | "Minoan" (Indo-European suggested), Linear A/B values | **YES, derived below from Owens 2022** | A first, in | A16 = 02 12 31 26 = **I-QE-KU-RJA** "goddess/lady, pregnant (mother) goddess"; A1 = I-QE-PA-JE-RJU | no |
| Revesz 2015–16 (Int. J. Computers 10:94–100) | Proto-Ugric / Hungarian via Old Hungarian sign values | YES (in paper) [S] | — | "sun hymn" | No. His "computational" support is phylogenetic sign-shape trees |
| Ridderstad 2009/2010 (arXiv:0910.4801) | calendrical / astronomical, non-linguistic | n/a | — | — | Weak (descriptive counts) |
| Davis 2018 (OJA 37(4):373–410); Davis 2026 (BSA) | same language as Linear A; experimental Linear A values | Values in the paper, not checked [S] | in | 10 words begin *a-ka*; *te/ti/tu* cluster word-finally | Partly. Syllabotactic similarity test (2018); 108 of 115 distinct bigrams have Linear A equivalents (2026). No matched-null control reported in the press coverage [S] |
| Gisclon 2026 (HAL hal-05652844; Zenodo 10.5281/zenodo.20630895) | lunisolar / astronomical system | n/a | — | "A09 = Orion, Sirius, Venus" | Self-tested, 15 tests, Fisher p < 10⁻³⁸. Heavily forked: tests and readings were chosen after seeing the data |
| Lackadaisical-Security 2025 (GitHub) | "SOLVED", administrative/religious | claims | — | — | no (no null controls) |
| Haarmann 1990; Whittaker 2005 | logographic; game board (Mehen) | n/a | — | — | no |
| Giorgi & Baldacci 2026 (*Cryptography* 10(4):60) | **protein sequence** (control-type test) | many-to-one maps to 20 amino acids | all | — | **YES, rejected** against matched nulls; includes a unicity calculation |
| Eisenberg 2008 (*Minerva* Jul/Aug 2008, pp. 9–24; addenda Sep/Oct 2008) | **forgery by Pernier**, possibly with Gilliéron | n/a | — | — | Untestable without thermoluminescence (TL) dating. TL has never been done; the Heraklion Museum declined. Counter-evidence is parallels found after 1908: sign 21 on a 1955 sealing and a 1965 bowl, a stamped sign 25 on a Knossos vase, Impressed Fine Ware from Phaistos. Robinson (Nature 2008) reports most scholars treat it as Cretan and genuine [V/S] |

### 2.1 Owens 2022 sign values (derived)
I derived these by aligning Owens' 61 transliterated words with S1. Every sign got exactly one value, with no conflicts. That makes this a strict substitution key, which can be tested directly. Values: **[V]** derived. Whether the 2014 Owens & Coleman key is identical: **[M]**.

```
01 JE   02 I    03 U    04 NWA  05 PU   06 DE   07 TI   08 NO   09 PE   10 ZU
11 TWE  12 QE   13 PA   14 TA   15 SO   16 ZE   17 ?    18 RJU  19 DA   20 NE
21 SWI  22 ZO   23 NA   24 E    25 DWA  26 RJA  27 WI   28 JO   29 AU   30 QI
31 KU   32 RA   33 SA   34 PI   35 TE   36 NI   37 RAI  38 KA   39 RE   40 TU
41 SI   42 ?    43 TJA  44 MI   45 DI   A8?? = NE (i.e. 20)
```

---

## 3. Statistical and computational work

### 3.1 Script type from 45 signs
The standard argument (Wikipedia; Robinson; Duhoux; Godart) uses the type/token ratio. Alphabets have about 20–35 signs, CV syllabaries about 40–90 (Linear B has about 87 syllabograms; the Cypriot syllabary has 55), and logographies have hundreds. 45 types in 241 tokens fits a syllabary, possibly with some logograms. **[V]** To my knowledge it has never been formalised as a likelihood comparison across script classes with matched text lengths. **[M]**

### 3.2 Estimates of the total inventory
- **Mackay 1965.** "On the type-fount of the Phaistos Disc", *Statistical Methods in Linguistics* 4:15–25 **[M for the citation details]**. Robinson (Nature 453:990–1, 2008) reports that Mackay's formula predicts **56–57 signs**, so about 11–12 signs never appear on the disc. **[S]**
- National Geographic gives "55 or 60". **[S]**
- Faucounau's estimate of about 88–95 is reported as being considered too high. **[S]**
- **I found no published Good–Turing, Chao1, or Efron–Thisted estimate with confidence intervals.** The frequency-of-frequencies vector is easy to compute: f1 = 9, f2 = 8. Chao1 gives 45 + 9²/(2·8) ≈ 50.1, a lower-bound estimator. That is a quick number I computed myself, not from the literature.

### 3.3 Unicity distance and "too short"
- **Duhoux 2000.** "How not to decipher the Phaistos Disc: a review", AJA 104(3):597–600, doi:10.2307/507232. It is the standard critique. The general claim that the text is too short to verify a decipherment without new text is universal in the literature (e.g. Wikipedia: "Linguists are doubtful whether the inscription is sufficiently long"). **[V/S]**
- **Formal unicity calculations appear only recently:**
  - lessthanzero/phaistos-disk METHODOLOGY.md takes H(K) = log₂45! ≈ 266 bits and redundancy D ≈ 2.5 bits/char, giving U ≈ 106 signs. It notes that U exceeds 400 once free parameters such as dialect and vocabulary are allowed (GitHub, not peer-reviewed). **[V]**
  - Giorgi & Baldacci 2026 compute a Shannon unicity distance on Swiss-Prot k-mer statistics and show that 242 signs are too few for that alphabet. **[V]**
- **No published power analysis** asks how often the true key would beat N false keys at n = 241. **[searched, not found]**

### 3.4 Entropy, bigrams and repeats
| Work | What | Key numbers |
|---|---|---|
| Zenil & Uthamacumaran 2026, arXiv:2610.08861 | AID/BDM, LZW and Bayesian coding against role-preserving surrogates; Arecibo and Egyptian layouts as controls | unigram H ≈ 4.995 bits; 0.714 bits excess adjacent-sign MI after positional controls; cross-face boundary prediction AUC 0.76/0.86; no code repo [V] |
| Giorgi & Baldacci 2026, *Cryptography* 10(4):60 | protein hypothesis: SA optimiser against optimiser-matched nulls, known-plaintext attack against Swiss-Prot, all reading directions | rejected; uses 242 occurrences [V] |
| Davis 2018 OJA; 2026 BSA | syllabotactics (word-internal pair constraints) compared with Linear A | "strong statistical support" for the same language; 108/115 bigrams [S] |
| Fuls 2019 (book, tredition) + TU Berlin site | normalised weighted sign-position histograms; multivariate segmentation trees | concludes mostly syllabic with some logograms; finds prefixes and suffixes [V for the site] |
| FATILI80/phaistos-disc-structural-analysis (GitHub, 2026, AI-assisted) | permutation nulls preserving word lengths; Holm/BH correction | H(Xₙ given Xₙ₋₁) = 1.630 bits vs 2.346 ± 0.061 (global shuffle) and 2.217 ± 0.068 (within-word shuffle); 27 maximal repeats vs 17.0 ± 2.9 (p ≈ 0.002); STRICT subset drops A20, A21, B12, B28 as uncertain readings [V] |
| 12aiko55 (Chavadakis) 2026 (GitHub, CC-BY) | bigram 02→12 Z = +12; 02 initial 19/19; refrain density; 9 phonetic keys with Bonferroni | key scores mostly frequency-driven (by the author's own control) [V] |
| lessthanzero/phaistos-disk v0.2 (MIT) | workbench; surrogate hierarchy (shuffled → Markov-preserving); "Skeptic Rule" | tooling, no strong claims [V] |
| ChristophDahl/recoverability-cultural-traces (MATLAB) | recoverability limits using a DĀMOS Linear B snapshot; Phaistos as a worked case | Linear B data archived on OSF [V] |
| Montecchi, Streccioni, Ferrara 2024, *Pasiphae* XVIII, doi:10.19272/202433301018 (ERC INSCRIBE) | sign-by-sign review of Linear A, Cretan Hieroglyphic and Egyptian comparisons | "more than one half of the disk and axe's signs have been tentatively compared to Linear A signs... but many are mutually exclusive or based on very subjective judgments" [V] |
| Palaima 2017, "Kober, Bennett, Ventris, Cryptanalysis... and the Phaistos Disc", in *Aegean Scripts* (CIPEM 14) vol. 2: 771–788 | methodological history | PDF at sites.utexas.edu/scripts [S] |
| Younger, "Phaistos Disk signs" web pages | Linear A shape comparisons | people.ku.edu/~jyounger/PHDisc/PHDiscSigns.html [S] |

Searches of **Cryptologia** and **Kadmos** for 2015–2026 turned up nothing on the Phaistos Disc. Search coverage of those journals is weak, so this is not proof of absence. Older Kadmos items do exist, e.g. Schürr 1973, "Der Diskos von Phaistos und Linear A", Kadmos 12:6–19. **[V via citation]** arXiv has only two items: Ridderstad 2009 and Zenil 2026. **[V via arXiv API]**

### 3.5 Shape comparisons used to assign values
Shape matching is the usual source of values: 12 ≈ AB 78 *qe*, 31 ≈ AB 81 *ku*, 43 ≈ AB 66 *ta*, and others (Timm, Owens, Younger, Davis). Montecchi et al. 2024 show that these assignments are subjective and often mutually exclusive. **No study quantifies inter-rater agreement or tests shape-derived keys against random keys with the same number of free assignments.**

---

## 4. Corpora for planted or controlled experiments

| Corpus | Access | Format | Licence | Notes |
|---|---|---|---|---|
| **DĀMOS** (Linear B, Oslo; damos.hf.uio.no) | online, searchable; no official bulk dump found. pyaegean fetches "the full ~5,900-tablet DAMOS corpus on demand", and ChristophDahl's repo expects DĀMOS item JSON (archived on OSF) | JSON per item (via those tools) | **CC BY-NC-SA 4.0** content, GPL-3.0 software (DĀMOS "about/database" page) [V] | cite Aurora 2015, *Procedia SBS* 198:21–31 |
| **SigLA** (Linear A; sigla.phis.me; Salgarella & Castellan) | online; includes all GORILA tablets (since 2021) | web DB; no official export documented | **CC BY-NC-SA 4.0** [V] | palaeographic, sign-level |
| **lineara.xyz / LinearAExplorer** (mwenge, GitHub) | `LinearAInscriptions.js` in the repo | JS/JSON | **no licence file** (GitHub API: null) [V] | from GORILA scans (Godart–Olivier) + Douros |
| **John Younger, Linear A texts** (people.ku.edu/~jyounger/LinearA/) | HTML | HTML | unspecified | the URL did not resolve from this machine [unverified] |
| **pyaegean** (PyPI 0.81.1, Apache-2.0 code) | `pip install pyaegean` | Python objects | per-dataset upstream licences | Linear A 1,721 inscriptions (bundled); **Cypriot syllabary 178 inscriptions from IG XV 1 (BBAW, CC BY 4.0)**; Linear B and Cypro-Minoan as inventories only, plus DĀMOS on demand [V] |
| **Hieroglyphic Luwian: ACLT** (web-corpora.net) / **eDiAna** (LMU) | searchable; eDiAna corpus info states CC BY-SA 4.0 [S] | web | CC BY-SA 4.0 (eDiAna) | Hawkins CHLI print edition (De Gruyter) is the reference |
| **Cypro-Minoan** | Olivier's corpus (HoChyMin 2007); Ferrara 2013 (OUP) print; a PLOS ONE 2022 dataset (Corazza et al.?) [M] | — | — | small, undeciphered: a negative control |

For planted controls, the best ready-made **syllabic** languages with known values are Linear B (via DĀMOS, NC licence) and the Cypriot syllabary (pyaegean/IG XV 1, CC BY). For stamped or logo-syllabic controls, Luwian (eDiAna) is a candidate.

---

## 5. Gaps where rigorous statistics are missing

1. **No variant-aware canonical edition in machine-readable form.** Nobody publishes the text with explicit alternatives: the A8 sign, the A24 stroke, the possible divider in A28/A31, and Godart's erasures. Results should be reported as a distribution over variants.
2. **No calibrated inventory estimate.** There is only Mackay's 1965 point estimate (56–57). No Chao1/ACE/Good–Turing estimate with intervals has been published, and no calibration of those estimators on 241-token samples from known syllabaries (e.g. random 241-token windows of Linear B or Cypriot).
3. **No script-class likelihood test.** The claim "45 types implies a syllabary" has not been tested against matched-length samples from alphabets, syllabaries and logo-syllabaries, with stamped-text conventions such as word dividers taken into account.
4. **No power analysis or false-key discovery rate.** No study asks: given a true substitution key and plausible lexicon freedom, how often does a spurious key score as well at n = 241? Only back-of-envelope unicity bounds exist (lessthanzero; Giorgi & Baldacci).
5. **Almost none of the decipherments has been tested against matched nulls.**
   - Owens' key (§2.1) is a clean bijection and is directly testable, yet it has never been tested.
   - The same goes for Fischer, Faucounau, Aartun and Achterberg, if their tables are digitised.
   - The only claims tested against nulls are the protein claim (rejected) and, partly, Davis's same-language-as-Linear-A claim, with nulls unclear in the coverage I could see.
6. **Shape-matching reliability is unquantified.** There is no inter-rater agreement measure and no permutation test of "sign X looks like Linear A sign Y" against chance resemblance.
7. **Dependence structure.** Null models must preserve the 7 exact repeat sets, the 15-sign repeated span, and the strict group-initial position of 02. Most published tests (Ridderstad, Gisclon, Revesz) do not.
8. **Garden of forking paths.** Many 2025–2026 AI-assisted repos report tiny p-values without pre-registration. Preregistering every test, and planting known plaintexts encrypted under random keys into length-matched texts, would fix this.
9. **Authenticity.** There is still no TL date. Statistical "naturalness" tests, such as comparing the disc against forger-like generators, are untried apart from Zenil's surrogate work.

---

## 6. Bibliography and URLs

**Text, sign list and editions**
- Wikipedia, "Phaistos Disc" (transcriptions, corrections, sign table): https://en.wikipedia.org/wiki/Phaistos_Disc. Raw wikitext: https://en.wikipedia.org/w/index.php?title=Phaistos_Disc&action=raw
- Wikipedia, "Phaistos Disc decipherment claims": https://en.wikipedia.org/wiki/Phaistos_Disc_decipherment_claims
- Unicode chart U+101D0–101FF: https://www.unicode.org/charts/PDF/U101D0.pdf. Everson & Jenkins 2006 proposal N3066: https://www.unicode.org/L2/L2006/06095-n3066-phaistos.pdf
- Ridderstad 2010 transcription (Omnika): https://omnika.org/texts/919. Ridderstad 2009, arXiv:0910.4801: https://arxiv.org/abs/0910.4801
- Evans 1909, *Scripta Minoa* I: https://archive.org/details/scriptaminoawrit02evanuoft. Evans 1921, *Palace of Minos* I (Heidelberg digital edition): https://digi.ub.uni-heidelberg.de/diglit/evans1921bd1/0695
- Godart 1995, *The Phaistos Disc: the enigma of an Aegean script* (Itanos), ISBN 960-7549-02-3 [not online]. Duhoux 1977, *Le disque de Phaestos* (Leuven) [not online]

**Decipherments**
- Owens 2022, "Minoan Rhapsody" (PDF): https://daidalika.hmu.gr/wp-content/uploads/2022/03/march22.pdf. Owens 2008–12 archived page: https://web.archive.org/web/20120920070350/http://www.teicrete.gr/daidalika/pages/page.php?page=phaistos_disk. TEDx 2014: https://www.youtube.com/watch?v=6Chcplx3tZ8
- Achterberg, Best, Enzler, Rietveld, Woudhuizen 2004, *The Phaistos Disc: A Luwian Letter to Nestor* (Henry Frankfort Foundation 13), ISBN 978-90-72067-11-1. Note: no "Rosenthal" appears among the authors.
- Fischer 1988, *Evidence for Hellenic Dialect in the Phaistos Disk* (Peter Lang). Fischer 1997, *Glyph-Breaker* (Copernicus) [M]
- Ohlenroth 1996, *Zum Diskos von Phaistos und zur frühen griechischen Schriftkultur* (Niemeyer/De Gruyter): https://www.degruyterbrill.com/document/doi/10.1515/9783110917147/html
- Aartun 1992, *Der Diskos von Phaistos...* (Harrassowitz), ISBN 3-447-03273-1
- Faucounau 1999, *Le déchiffrement du Disque de Phaistos* (L'Harmattan) [M]
- Schwartz 1959, JNES 18(2):105–112: https://doi.org/10.1086/371517
- Timm 2004, *Indogermanische Forschungen* 109 [M]. Timm 2005 (BoD monograph) [M]
- Revesz 2016, Int. J. Computers 10:94–100 (via Omnika): https://omnika.org/library/ijoc-10-1-computer-aided-translation-of-the-phaistos-disk. Revesz 2022, MAA 22(1): https://maajournal.com/index.php/maa/article/download/653/580/1128
- Davis 2018, OJA 37(4):373–410, doi:10.1111/ojoa.12151: https://zendy.io/title/10.1111/ojoa.12151. Davis 2026 BSA, press coverage: https://greekreporter.com/2026/12/02/phaistos-disk-linear-a-share-same-ancient-minoan-language/
- Gisclon 2026: https://hal.science/hal-05652844 and https://github.com/oliviergisclon-cpu/phaistos-disc-analysis

**Authenticity**
- Eisenberg 2008 addenda (Minerva Sep/Oct 2008): https://sites.utexas.edu/scripts/files/2016/07/eisenberg_2008a.pdf
- Robinson 2008, "A century of puzzling", Nature 453:990–1, doi:10.1038/453990a
- Baldacci 2021, ANE Today 9(11): https://www.asor.org/anetoday/2021/11/phaistos-disk
- Unicode list discussion 2008: https://unicode.org/mail-arch/unicode-ml/y2008-m06/0110.html

**Statistics and methods**
- Duhoux 2000, AJA 104:597–600: https://www.journals.uchicago.edu/doi/10.2307/507232
- Mackay 1965, *Statistical Methods in Linguistics* 4 [M]
- Zenil & Uthamacumaran 2026: https://arxiv.org/abs/2610.08861
- Giorgi & Baldacci 2026: https://www.mdpi.com/2410-387X/10/4/60 (doi:10.3390/cryptography10040060). Preprint: https://www.preprints.org/manuscript/202607.1880
- Montecchi, Streccioni, Ferrara 2024, *Pasiphae* XVIII: https://doi.org/10.19272/202433301018
- Palaima 2017: https://sites.utexas.edu/scripts/files/2020/06/PALAIMA-CIPEM-2017-Phaistos-Disk-ELB-MGFV-AEK-final.pdf
- Fuls: https://www.user.tu-berlin.de/fuls/Homepage/minoan/menueminoan.htm
- Younger, PHDisc signs: http://people.ku.edu/~jyounger/PHDisc/PHDiscSigns.html

**GitHub (2025–2026)**
- https://github.com/FATILI80/phaistos-disc-structural-analysis
- https://github.com/12aiko55/phaistos-disc-analysis
- https://github.com/lessthanzero/phaistos-disk
- https://github.com/ChristophDahl/recoverability-cultural-traces
- https://github.com/fjoelnr/phaistos (image digitisation, 0/61 done)
- https://github.com/Lackadaisical-Security/Phaistos-Disc-Decipherment

**Corpora**
- DĀMOS: https://damos.hf.uio.no/about/database/
- SigLA: https://sigla.phis.me/about.html
- lineara.xyz: https://github.com/mwenge/lineara.xyz
- pyaegean: https://github.com/ryanpavlicek/pyaegean
- ACLT: http://web-corpora.net/LuwianCorpus/search/
- eDiAna: https://www.ediana.gwi.uni-muenchen.de/corpus.php
- Cypriot IG XV 1 (BBAW, via pyaegean)
