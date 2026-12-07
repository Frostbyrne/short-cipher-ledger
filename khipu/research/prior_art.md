# Prior art: non-numeric information in Inka khipus, and the Open Khipu Repository

Compiled 2026-12-07. Sources are linked inline and in the bibliography. **Verification legend:**
[V] = checked directly this session (repo, database, or fetched page). [A] = checked only at abstract, press or review level. [M] = from memory or secondary mention, **not verified**. Treat [M] items as leads, not facts.

---

## 1. The Open Khipu Repository (OKR)

### 1.1 Provenance
- **Harvard Khipu Database Project (KDB)**, run by Gary Urton and Carrie Brezine at Harvard from about 2002 to 2012. It was served at khipukamayuq.fas.harvard.edu, which is now defunct. The KDB merged Ascher databook transcriptions (AS-numbered), Urton's own recordings (UR), and later recordings (HP, JC, QU, etc.). [A]
- **OKR GitHub repository** (`khipulab/open-khipu-repository`), created 2020-09-17. Its first commits added a SQLite `khipu.db` converted from the KDB. Jon Clindaniel did this conversion (git history shows "Add khipu.db", 2020-09; "Clean missing values", 2021-06; "Implement renaming procedure -> KH okr_num", 2022-07). [V]
- **KH#### naming** came from Brezine, Clindaniel, Ghezzi, Hyland and Medrano (2024), *Latin American Antiquity* 35(4):1039–1044. [A]
- **Release v2.1.0** (Zenodo DOI 10.5281/zenodo.18025748, 2025-12-22). It assigned 72 new KH numbers (KH0631–KH0702) and moved `khipu.db` into `data/`. It added raw recording files in folders `data/KH0631_0632`…`KH0702`: xlsx, txt and pdf notes, and one `AS1-AS9.db`. [V] The last commit was 2026-08-04, a contributors update. [V]
- **Governance.** The Advisory Board is Brezine, FitzPatrick, Ghezzi, Hyland, Medrano and Splitstoser, and Mackinley FitzPatrick is the administrator. The README says plainly that `khipu.db` holds "published khipu data… recorded by khipu scholars through 2017". [V]
- **Recovered legacy KDB.** An independent recovery of the 2012 KDB from the Internet Archive is on Zenodo (10.5281/zenodo.21514490, described in OKR issue #1). It contains one khipu (AB001 = KH0701, 156 cords) that the OKR has in the registry but holds no cord data for. It also has 14 alternate recordings (2,323 cords) of khipus the OKR holds, and Urton's khipu-type and `ARCHIVE_NUM` tables. [V: issue text; Zenodo record not opened]

### 1.2 Licence
- The GitHub repo is **MIT** (per the GitHub API). [V]
- Zenodo lists the licence as "Other (Open)". [V]
- The KH registry CSV has no separate licence. Cite via the Zenodo DOI.

### 1.3 Size (v2.1.0 `khipu.db`, queried this session) [V]
| Table | Rows |
|---|---|
| `khipu_main` | 619 khipus (612 with ≥1 cord; KH0601–0607 empty) |
| `cord` | 54,403 |
| `cord_cluster` | 14,847 |
| `knot` | 110,677 |
| `knot_cluster` | 60,169 |
| `primary_cord` | 633 (14 extra rows; see quality issues) |
| `ascher_cord_color` | 56,306 (53,236 distinct non-primary cords; 1,065 distinct `FULL_COLOR` strings) |
| `okr-kh-numbers.csv` | ~702 KH numbers issued (registry > database) |

- Recorder prefixes in `INVESTIGATOR_NUM`: UR 371, AS 149, HP 56, JC 23, QU 18.
- Top provenances: blank 172, Pachacamac 90, Incahuasi 52, Ica 49, unknown 46, Leymebamba 22.
- The **Collata khipus are absent.** No match on Collata in nickname, provenance or notes. [V]

### 1.4 Schema (key fields) [V]
- **khipu_main**: `KHIPU_ID, OKR_NUM (KHxxxx), INVESTIGATOR_NUM (UR/AS/HP…), PROVENANCE, REGION, MUSEUM_NAME/NUM, EARLIEST_AGE/LATEST_AGE, CREATED_BY, DUPLICATE_FLAG/DUPLICATE_ID, ARCHIVE_NUM, NOTES`.
- **primary_cord**: `PCORD_ID, STRUCTURE (P plied/B braid/W wrapped), THICKNESS, PCORD_LENGTH, FIBER, TERMINATION, BEGINNING, TWIST, ATTACHED_TO_ID` (inter-khipu links).
- **cord**: `CORD_ID, PENDANT_FROM, ATTACHED_TO, CORD_LEVEL` (1 = pendant, 2+ = subsidiary levels, ≤0 = top cords and similar), plus:
  - `CLUSTER_ID, CLUSTER_ORDINAL, CORD_ORDINAL, ATTACH_POS, CORD_LENGTH, THICKNESS`
  - `TWIST` (final ply S/Z/U)
  - `ATTACHMENT_TYPE` (R recto / V verso / H overhand / U unknown)
  - `FIBER` (CN cotton, CL camelid, A alpaca, L llama, W wool, H human hair, AH animal hair, V vegetal, CC, CW, X)
  - `TERMINATION` (B broken, C cut, R ravelled, K knotted, D doubled, U unfinished, TT canutito)
  - `CANUTO_ID`
- **cord_cluster**: groups of cords (`START/END_POSITION, NUM_CORDS, SPACING, CLUSTER_LEVEL, GROUPING_CLASS`).
- **knot**: `TYPE_CODE`, `DIRECTION` (S/Z/U), `knot_value_type` (decoded value), `KNOT_ORDINAL, CLUSTER_ID, NUM_TURNS, AXIS_ORIENTATION`.
  - Knot types are S single (75,055), L long (26,380), E figure-eight (8,356), plus EE, LL, BL belted long, SP spiral, TF tufted.
  - Directions: Z 66,028, S 32,082, U 12,531.
- **knot_cluster**: decimal-place clusters (`START_POS, END_POS, NUM_KNOTS, TOTAL_VALUE`).
- **ascher_cord_color**: Ascher colour codes `COLOR_CD_1..5` with `OPERATOR_1..5`, which encode the colour pattern type:
  - `-` = barber-pole (plied together)
  - `:` = mottled
  - `/` = colour change along the cord
  - `PIGMENTATION_CD_*`, `RANGE_BEG/END`, `FULL_COLOR`
  - `ascher_color_dc` has 64 codes with RGB values and a hue-class letter, e.g. W white, AB light brown, MB, KB… All of this follows the Aschers' databook conventions.
- **Other tables**: dictionary tables `*_dc`, and `canuto`/`canutito` (wrapped sleeves), each with colour tables.

### 1.5 Ascher databook codes
The Aschers' *Code of the Quipu: Databook* (I, 1978; II, 1988) is hosted at Cornell ([courses.cit.cornell.edu/quipu](https://courses.cit.cornell.edu/quipu/index.htm)). It covers 200+ khipus and introduced AS-numbering and the colour code set. The OKR keeps this colour code set and the colour-pattern operators. [A]

Two known problems:
- The OKR's `ascher_cord_color` table reuses those codes for non-Ascher recorders, which may have applied them differently.
- Medrano, Khosla and others report that some Ascher khipus were relabelled under UR names in the KDB. [A]

### 1.6 Known data-quality issues (these affect any null model)
1. **Malformed or incomplete khipus.** Khosla says about 20% of KDB khipus were malformed or incomplete: cords without knots, phantom knots, and cords belonging to other khipus. Over 200 KDB khipus needed repair, and Kylie Quave's 22 khipus were mostly truncated in the KDB. ([KFG DatabaseBuild](https://khipufieldguide.com/databook/DatabaseBuild.html)) [A]
2. **Relational integrity**, from the Disentangle Lab audit ([OKR_DATA_QUALITY_ISSUE.md](https://github.com/Disentangle-Lab/khipu-structural-graphs/blob/main/docs/OKR_DATA_QUALITY_ISSUE.md)): [V for counts I re-derived, otherwise A]
   - 14 duplicate or multi-row `primary_cord` entries
   - 13 of 41 `ATTACHED_TO_ID` inter-khipu links are copy-down artefacts
   - 526 orphan knots and about 330 orphan colour rows
   - 19 level-1 cords whose `PENDANT_FROM` stores the `KHIPU_ID`, which creates spurious cross-khipu joins
   - `knot_cluster.TOTAL_VALUE` is always 0 or NULL; use `knot.knot_value_type` instead
   - `REGION` is empty for 484 of 619 khipus
3. **Unflagged double recordings.** `DUPLICATE_FLAG` = 0 everywhere [V]. Reported duplicates or split khipus:
   - KH0140/KH0483 (AS125 = UR247)
   - KH0121/KH0473 (the same khipu recorded from opposite ends)
   - KH0132/KH0456
   - KH0097/KH0586, KH0049/KH0362, KH0192/KH0470
   - Basel fragments KH0682–0691 repeat runs from KH0450 and KH0147

   See OKR issues [#3](https://github.com/khipulab/open-khipu-repository/issues/3), [#4](https://github.com/khipulab/open-khipu-repository/issues/4) and [#5](https://github.com/khipulab/open-khipu-repository/issues/5). Some of these are already merged in the KFG. **Cross-khipu statistics must de-duplicate first.**
4. **Recorder (cataloger) confounding.** Coverage of R/V attachment, twist and colour detail varies hugely by recorder. Recto/verso coverage is 3.4% at Pachacamac and 13.7% at Ica, against 94–100% at Puruchuco, Leymebamba and Incahuasi (Disentangle Lab). In this session's query [V]:
   - Only **237/612** khipus have ≥80% of cords with known R/V.
   - **468/612** have ≥80% known ply.
   - **459** have ≥80% known knot direction.
   - Only **7** khipus have ≥10 S-ply *and* ≥10 Z-ply cords. Only 32 have any within-khipu ply variation, and 43 are all Z.
   - **65** khipus have ≥10 R *and* ≥10 V cords.
   - Fibre is recorded for 31,402 of 54,403 cords, and only **20** khipus have more than one fibre type.

   These are hard limits on statistical power for ply, attachment and fibre hypotheses.
5. **Value decoding.** About 9.7% of pendants carry multi-number patterns that a plain knot-value sum flattens. E and L knots are inconsistent at about 1–2% ([Phuderoso K007](https://github.com/Phuderoso/voynich-case-files/blob/main/expeditions/khipu/case-file/K007-decoding-audit.md)). [A]
6. **Damage and preservation bias.** 21% of cords are broken or ravelled, and 49% at Incahuasi. A knotting-rate effect for colour-banded cords disappears on intact cords (Disentangle Lab). [A]
7. **Curator's own view.** Khosla, who built the KFG, calls the OKR "a historical db unsuited for modern analysis" and recommends the KFG spreadsheets instead (comment on OKR issue #3, Nov 2026). [V]

### 1.7 Khipu Field Guide (KFG) — Ashok Khosla
- **Site**: [khipufieldguide.com](https://www.khipufieldguide.com). Run by Khosla since 2020, with Medrano, Quave, Karen Thompson, FitzPatrick and others.
- **Size**: 703–711 khipus, "well-formed": deduplicated, back-filled from Ascher databooks, Harvard Excel files and Clindaniel's thesis files, and checked for referential integrity.
- **Format**: one Excel file per khipu, plus Python pickles.
- **Licence**: none stated on the site. [A]
- **Public code and data**: [`khipufieldguide/data-science-khipu-article`](https://github.com/khipufieldguide/data-science-khipu-article) (MIT; Zenodo 10.5281/zenodo.10472429; last push Jan 2024) contains [V]:
  - 650 khipus as Excel and as a MariaDB dump in OKR-compatible format
  - Ascher sum-relation CSVs, one per khipu, plus a summary
  - `khipu_summary.csv`
  - Quarto/Jupyter HTML for the article's analyses
- **Known snapshot bug**: the Jan 2024 `khipu_summary.csv` silently dropped 2,313 subsidiary cords. This is fixed in the current 711-khipu staging build ([concordance audit](https://github.com/Disentangle-Lab/khipu-okr-kfg-concordance)). [A]
- **Agreement with OKR**: OKR and KFG agree 100% on cord-level TWIST and ATTACHMENT where both are known. That means the KFG did not re-observe these fields, so it **does not fix ply or attachment missingness**. [A]
- **No standalone GitHub repo** for the full KFG codebase was found. The notebooks are on the site ([notebook/analyses](https://www.khipufieldguide.com/notebook/analyses/)). Topics include:
  - Pendant-pendant sums (with handedness and colour variants)
  - Colour bands, Ascher colour counts, white cords
  - Z cords, % S/Z knots
  - Recto/verso ratios, figure-eight knots
  - Benford and Zipf
  - Equal sums
  - Whether these notebooks use formal null models could not be verified: the pages were truncated on fetch.
- **Downstream toolkit**: Da Fieno Delucchi's K-CAT ([github](https://github.com/adafieno/khipu-computational-toolkit)), built on KFG with 709 khipus. It reports χ² and Kruskal–Wallis tests but **no permutation nulls**. It claims the summation constraint holds for 6.6% of parent-child groups, and that colour predicts value magnitude. [A]

---

## 2. Published hypotheses about non-numeric or semantic content

| # | Claimant (year) | Claim | Data | Tested against a null? |
|---|---|---|---|---|
| 1 | L. Locke (1912/1923) | Decimal place-value knots; S/L/E knot types | AMNH khipus | N/A (foundational; uncontested) |
| 2 | M. & R. Ascher (1978/1988 Databooks; *Code of the Quipu* 1981; M. Ascher 2002, 2005) | Pendant-sum, group-sum, subsidiary-sum, matching/duplicate khipus, cross-khipu sums; colour, spacing and S/Z as format markers | ~200 khipus; 59 in the 2005 relations paper | **No.** Relations found by inspection, with no chance-rate estimate [A/M] |
| 3 | Urton (1994 "A new twist…"; 2003 *Signs of the Inka Khipu*) | Khipu construction is a sequence of binary choices: fibre (cotton/camelid), spin and ply direction (S/Z), attachment (recto/verso), knot direction (S/Z), colour class, odd/even values, and others. Reviewers quote 2⁶ × 24 colours = 1,536 possible signs (not 2⁷ = 128). Signs are read as marked/unmarked pairs | KDB khipus, illustrative | **No.** No joint-distribution test of the binary features. Reviews (Covey in *LAQ*; *American Scientist*; *ReVista*) call it untested and say the 7 choices are neither exhaustive nor strictly binary [A] |
| 4 | Urton & Brezine (2005, *Science* 309:1065) | Puruchuco archive: 21 khipus in a 3-level accounting hierarchy, with upper-level values equal to sums of lower ones. Seven khipus numerically linked. **[M]** A 3-cord figure-eight-knot "intro" sequence proposed as a toponym for Puruchuco | 21 Puruchuco khipus (KDB) | **No formal null** reported [A]; toponym claim [M] |
| 5 | Urton (2005, *LAQ*) | Matching khipus (Chachapoyas) as duplicate accounts; numeric "identity labels" | 3 Leymebamba khipus | No |
| 6 | Urton & Chu (2015, *LAQ* 26:512) | Inkawasi storehouse archive: paired near-identical khipus as checks; fixed values read as tax | ~30 Inkawasi khipus | No. Competing readings (Hyland: seed reserve; Clindaniel: credit/debit) [A] |
| 7 | Urton (2017, *Inka History in Knots*) | Synthesis: census and tribute hierarchy, decimal administration, narrative possible | KDB | No [M] |
| 8 | Hyland, Ware & Clark (2014, *LAQ* 25:189) | Mangas khipu board (colonial, with an alphabetic name list): S-knots = Hanan, Z-knots = Urin moiety | 1 hybrid board, 246 legible names | Not a formal test; n = 1 object. The 2024 *LAQ* paper describes it as "contested" [A] |
| 9 | Hyland (2014, *Am. Anthropologist* 116:643) | Ply direction is meaningful: S = unmarked, Z = marked. Based on Uhle's 1895 testimony on the Cutusuma khipu | 1 ethnographic khipu + testimony | No statistics [A] |
| 10 | Hyland (2016, *J. Material Culture* 21:490) | Anchucaya (20th c.): colour banding vs seriation explained by labour obligations and ethnic categories | Anchucaya khipus (MNAAHP) + testimony | No statistics [A] |
| 11 | Hyland (2017, *Current Anthropology* 58:412) | Two Collata "epistles" (18th c.) use 95 distinct colour × fibre × ply combinations, in the logosyllabic range. Final three cords read phonetically as lineage name "Alluka". Animal fibres (vicuña, alpaca, deer, viscacha…) told apart by touch | 2 khipus, privately held in San Juan de Collata | **No.** Sign count not compared with any model of a non-script system. **Not in OKR** [V]; no public cord-level dataset found. Critics (Brokaw, Burger) raise colonial influence and the extent of logosyllabic use [A] |
| 12 | Clindaniel (2018 SAA "Are Inka khipu knots anything more than numbers?"; 2019 Harvard PhD) | Non-numerical signs are "dicent symbols" in binary, hierarchical pairs, conventionalised across the empire but limited by genre and political geography. Benford's-law analysis of knot values (2018). Colour linked to textile production (2019 SAA) | KDB (+ Inkawasi) | Uses statistical/computational methods, but **the full thesis was not accessible**. Specific results (e.g. which features act as marked pairs, effect sizes, nulls) are **unverified** [A] |
| 13 | Medrano & Urton (2018, *Ethnohistory* 65:1) | Six Santa Valley khipus (KH0323–0328) match a 1670 census of San Pedro de Corongo, read in six-cord groups. Recto/verso attachment = moiety; colour = category; values = tribute | 6 khipus, ~130 census individuals | Arithmetic and structural match, no formal null [A] |
| 14 | FitzPatrick (2024, *Ethnohistory* 71(4):443) | Refines #13: recto = marked, verso = unmarked; adds a social-hierarchy reading | Same 6 khipus | **Reports p-values (Table 3), but these are disputed.** OKR issue #2: all 13 p-values equal ((err+1)/2)/67, consistent with a uniform verso-count null. Under binomial or khipu-level nulls with best-of-20 alignment selection, the outside replications get P ≈ 0.36–0.94, and a floor of p ≈ 0.24 because attachment is nearly constant within each khipu [V: issue] |
| 15 | Medrano & Khosla (2024, *LAQ*, doi 10.1017/laq.2024.5) | 650-khipu KFG corpus. Ascher-type sum relations describe ≥74% of khipus. White pendants mark the edges of sum-cord clusters. Top cords mark "working" khipus. Rejoins a broken khipu | KFG 650 | Exhaustive search, but **no published chance-rate or permutation baseline found** in the accessible text (full text paywalled) [A] |
| 16 | Thompson (2024/2025, *Ñawpa Pacha*) | Re-assessments of KH0082–0083 (Ascher); value of alternate recordings | 2 khipus | No [A] |
| 17 | Khosla (KFG blog, 2026, "From Arithmetic to Algebra") | Claims double-entry or "equal-sum" structures, e.g. in KH0326 | KFG | Not formally tested [A: issue thread] |
| 18 | Contreras / Disentangle Lab (2026, arXiv:2607.00185 + 4 repos; **not peer reviewed**) | See §3 | OKR v2.1.0 | **Yes**: within-khipu permutation and circular-shift nulls, BH-FDR, some pre-registration |
| 19 | Phuderoso "Voynich" case files K001–K113 (2026; AI-run, **not peer reviewed**) | Sum-cord detection, cross-khipu copies, sum-cord colour | OKR → KFG | **Yes**: pre-registered, calibrated nulls, planted controls, power reported |
| 20 | Hackatón Global del Quipu 2026, Cusco (Nov 27–29): KnotZero/QuipuBLAST, PachaCode | Search for the Huánuco 1549 structure; permutation nulls, FDR, E-values. Best candidate KH0492 (Incahuasi) | OKR ("Open Quipu") | Yes, but hackathon-grade [A] |

Kylie Quave: she has curatorial and KFG involvement, and the KDB holds her 22 khipus, mostly malformed. No specific non-numeric hypothesis paper by her was found. [A]

Milillo: her PhD thesis, "Meaningful matters in the Andean khipu technology" (St Andrews), is embargoed until 2030. Her published work is on materials and colour (*Heritage* 2023, dye analysis), not ply direction. No statistical OKR analysis by her was found. [A]

---

## 3. What has been tested against nulls, and what has not

### 3.1 Already done (mostly non-peer-reviewed, Nov–Dec 2026)
- **Colour seriation and banding vs chance.** Disentangle Lab ([khipu-structural-graphs](https://github.com/Disentangle-Lab/khipu-structural-graphs), [khipu-intra-grammar](https://github.com/Disentangle-Lab/khipu-intra-grammar)):
  - Adjacent pendants in the same cluster share a colour 13.6 percentage points above a within-khipu permutation null.
  - Colour match drops 19.3 pp across cluster boundaries.
  - About 76% of 467 khipus are classified as banded (35.5%), seriated (31.5%) or hybrid against intra-khipu nulls.
  - Colour positional homology across equal-sized groups: 44.5% of 299 khipus significant at BH-FDR; numeric homology 40.8%. The two co-occur (OR 6.4).
  - **Caveat**: these are descriptive layout regularities ("tabular format"). They do not show information beyond the numbers.
- **R/V attachment.** Runs of recto/verso are 14.5 pp above null within clusters and +5.7 pp across boundaries.
  - R/V vs knot direction: MH-OR 0.78, p = 0.012, but the sign flips relative to the pooled estimate.
  - Ply S/Z vs knot direction: null (MH-OR 1.02).
  - Santa Valley R/V purity per khipu reproduced. FitzPatrick's significance has been challenged (issue #2).
- **Sum relations vs chance**:
  - Top-cord = adjacent cluster sum: 37 of 105 observed vs 7.2 expected.
  - Parent = sum of subsidiaries: 103 vs 72.3 (Disentangle Lab).
  - Within-cluster boundary subtotals: **at chance** (36 vs 35.4). Cross-group homologous-slot sums: 1.8×.
  - Phuderoso K001–K004: adjacent sum cords significant in only 10–20 of 457 khipus, with detector power about 38–66%. Pendant = subsidiaries sum is real but concentrated in KH0349 (UR113).
  - **No calibrated replication yet of Medrano & Khosla's "≥74%"** under a matched null. The open question is what fraction of random khipus with the same value distribution would show ≥1 Ascher relation.
- **Sum-cord colour.** Sum cords share colour with their summands above chance (KFG replication, p < 10⁻⁴, driven by a few Inkawasi khipus). Boundary distinctiveness is supported on KFG but not on OKR ([K021](https://github.com/Phuderoso/voynich-case-files/blob/main/expeditions/khipu/case-file/K021-sum-cord-colour.md)/[K074](https://github.com/Phuderoso/voynich-case-files/blob/main/expeditions/khipu/case-file/K074-kfg-sum-cord-colour.md)).
- **Cross-khipu copies.** Target-decoy and permutation scans found the duplicate and split pairs listed in §1.6. Power for copies of 6 cords or fewer is low (0.11–0.23).
- **Colonial-schema alignment.** A pre-registered test against *Textos Andinos* transcriptions found 0/30 matches, with power reported (70.8% at k = 5). The authors attribute the null to geographic mismatch ([khipu-semantic-alignment](https://github.com/Disentangle-Lab/khipu-semantic-alignment)).
- **Provenance from structure.** Topology alone predicts macro-region at 43% balanced accuracy vs 25% chance (300 label permutations). The arXiv v1 "twist ratio p ≈ 10⁻²⁷⁶" cluster was an artefact of unrecorded twist (U) and recorder confounding, as the authors' own v2 audit shows.

### 3.2 Gaps (not done, or not done rigorously)
1. **Conditional information test: do categorical channels carry information *beyond* number and position?** Nobody has estimated I(colour; value | position, cluster, khipu) or I(R/V; value | …), with bias-corrected MI and within-khipu, structure-preserving nulls. Existing NMI results are unconditional (e.g. colour → knotted +0.063), or they confound colour with layout. This is the core question and it remains open.
2. **Urton's binary features: joint distribution vs independence (and vs a "redundant/format" model).** No log-linear or MI test of whether fibre × ply × attachment × knot-direction × colour-class × value-parity combinations exceed a within-khipu independence model. No estimate of the effective number of distinct "signs" either. Power is limited:
   - Only 7 khipus have substantial S and Z ply mix.
   - Only 65 have ≥10 R and ≥10 V cords.
   - Only 20 mix fibres.

   **Knot direction** (S 32k / Z 66k, 459 khipus ≥80% known) is the best-powered binary channel. Its within-cord and within-cluster consistency vs value, knot type and position has not been rigorously null-tested (Disentangle Lab tested only its pairing with ply and attachment).
3. **Power analyses before claims.** Apart from Phuderoso and the semantic-alignment work, nobody reports power. In particular, no minimum-detectable-effect analysis exists for ply or attachment given the missingness above.
4. **Calibrating Ascher sum-relation prevalence (Medrano & Khosla 74%) against matched random khipus.** This needs a null that preserves the value distribution, cluster sizes and Benford-like magnitudes, with multiple-testing accounting over all candidate relation types. Sum-relation "detection rate vs chance" by relation type and corpus is therefore unknown.
5. **Colour-sequence entropy / "narrative" tests.** No test of whether colour or knot sequences on *non-arithmetic* khipus (those without sum relations, the ~26% in Medrano & Khosla) have lower conditional entropy or longer-range dependence than accounting khipus, or than Markov/shuffle nulls. That would be the natural statistical signature to look for if any khipus are narrative. Zipf and Benford notebooks exist on KFG, but no null-calibrated comparison between khipu classes was found.
6. **Re-testing published semantic claims with proper nulls**:
   - Mangas S/Z = moiety (n = 1, not in OKR)
   - Hyland's S/Z ply markedness on OKR khipus: is Z-ply enriched on specific positions or values?
   - Clindaniel's marked-pair claims: unverifiable without the thesis
   - Urton & Brezine's Puruchuco toponym sign: test the frequency of the "intro" motif at Puruchuco vs elsewhere with a permutation null
7. **Hyland's Collata claims are untestable on open data.** Collata is not in OKR or KFG, and no cord-level dataset was found. The 95-sign count has never been compared with what a non-script system (accounting categories, lineage labels) would produce. A proxy test is possible: the distribution of colour × fibre × ply combination counts across OKR khipus of similar size.
8. **De-duplication and recorder controls.** Most published (and many 2026) cross-khipu analyses predate the duplicate findings and do not stratify by `CREATED_BY`/`INVESTIGATOR_NUM`. Any new test should use recorder-stratified or within-khipu nulls and a deduplicated corpus.
9. **Independent replication of FitzPatrick (2024) and Medrano & Urton (2018) with an agreed null.** Issue #2 shows that the published p-values rest on an unstated null. With six khipus that are nearly pure R or V, the test is underpowered; a perfect alignment cannot go below p ≈ 0.24 under a khipu-level null.

---

## 4. Bibliography (with URLs)

**Data and repositories**
- OKR GitHub: https://github.com/khipulab/open-khipu-repository ; Zenodo v2.1.0: https://doi.org/10.5281/zenodo.18025748 ; earlier record: https://zenodo.org/records/6908343
- OKR issues #1–#5: https://github.com/khipulab/open-khipu-repository/issues
- Recovered Harvard KDB legacy archive: https://doi.org/10.5281/zenodo.21514490
- Khipu Field Guide: https://www.khipufieldguide.com ; build notes: https://khipufieldguide.com/databook/DatabaseBuild.html ; analyses: https://www.khipufieldguide.com/notebook/analyses/ ; blog: https://khipufieldguide.ghost.io/
- KFG article data and code: https://github.com/khipufieldguide/data-science-khipu-article (Zenodo 10.5281/zenodo.10472429)
- Ascher databooks (Cornell): https://courses.cit.cornell.edu/quipu/index.htm
- K-CAT: https://github.com/adafieno/khipu-computational-toolkit ; https://adafieno.github.io/khipu-computational-toolkit/
- Older KDB EDA: https://github.com/rdfgiraldez/KhipuAnalysis

**Recent computational (2026, not peer reviewed)**
- Contreras, arXiv:2607.00185: https://arxiv.org/abs/2607.00185 (summary: https://huggingface.co/papers/2607.00185)
- Disentangle Lab repositories: https://github.com/Disentangle-Lab/Khipu-ML ; /khipu-structural-graphs ; /khipu-intra-grammar (Zenodo 10.5281/zenodo.24619730) ; /khipu-okr-kfg-concordance ; /khipu-semantic-alignment
- Phuderoso case files: https://github.com/Phuderoso/voynich-case-files/tree/main/expeditions/khipu
- Hackathon: https://github.com/OwerLopez/KnotZero ; https://github.com/HilstonWill/PachaCode

**Peer-reviewed and books**
- Ascher, M. & R. Ascher (1981) *Code of the Quipu* (repr. *Mathematics of the Incas*, 1997); *Code of the Quipu: Databook* I (1978), II (1988). M. Ascher (2005) "Numbers and relations from ancient Andean quipus", *Arch. Hist. Exact Sci.* 59. [M for 2005 details]
- Urton, G. (2003) *Signs of the Inka Khipu*, U. Texas Press: https://muse.jhu.edu/book/3012 ; reviews: https://www.americanscientist.org/article/string-theory ; https://revista.drclas.harvard.edu/signs-of-the-inka-khipu ; Covey, *LAQ*: https://www.cambridge.org/core/product/2EF2BA82C616EB562AE8CB05E534FEA4
- Urton, G. & C. Brezine (2005) "Khipu Accounting in Ancient Peru", *Science* 309:1065–1067. Press coverage: https://www.nature.com/news/2005/050808/full/news050808-11.html
- Urton, G. (2005) "Khipu Archives: Duplicate Accounts and Identity Labels…", *LAQ*. DASH PDF: https://dash.harvard.edu/server/api/core/bitstreams/7312037e-6b09-6bd4-e053-0100007fdf3b/content
- Urton, G. & A. Chu (2015) "Accounting in the King's Storehouse: The Inkawasi Khipu Archive", *LAQ* 26(4):512–529: https://www.cambridge.org/core/journals/latin-american-antiquity/article/accounting-in-the-kings-storehouse-the-inkawasi-khipu-archive/417CED6AB7ED0F6D37DC7A3E84F698D5
- Urton, G. (2017) *Inka History in Knots*, U. Texas Press. [M]
- Hyland, S., G. Ware & M. Clark (2014) "Knot Direction in a Khipu/Alphabetic Text from the Central Andes", *LAQ* 25(2):189–197: https://www.cambridge.org/core/journals/latin-american-antiquity/article/div-classtitleknot-direction-in-a-khipualphabetic-text-from-the-central-andesdiv/C7898F2731F82777C595F599909745B5
- Hyland, S. (2014) "Ply, Markedness, and Redundancy", *American Anthropologist* 116(3):643–648, doi 10.1111/aman.12120: https://research-repository.st-andrews.ac.uk/handle/10023/6639
- Hyland, S. (2016) "How khipus indicated labour contributions in an Andean village", *J. Material Culture* 21(4):490–509: https://research-portal.st-andrews.ac.uk/en/publications/how-ikhipusi-indicated-labour-contributions-in-an-andean-village-/
- Hyland, S. (2017) "Writing with Twisted Cords", *Current Anthropology* 58(3):412–419: https://www.journals.uchicago.edu/doi/10.1086/691682 ; OA copy: https://core.ac.uk/download/143472183.pdf
- Hyland, S. "Khipus, Khipu Boards, and Sacred Texts", *LARR*: https://cambridge.org/core/journals/latin-american-research-review/article/khipus-khipu-boards-and-sacred-texts-toward-a-philology-of-andean-knotted-cords/61B91DF0E21873EFE260B7B61A1B8AF9
- Clindaniel, J. (2019) *Toward a Grammar of the Inka Khipu: Investigating the Production of Non-numerical Signs*, PhD, Harvard: https://dash.harvard.edu/handle/1/42029631 ; SAA 2018 abstract: https://core.tdar.org/document/443168/ ; SAA 2019: https://core.tdar.org/document/450299/
- Medrano, M. & G. Urton (2018) "Toward the Decipherment of a Set of Mid-Colonial Khipus from the Santa Valley, Coastal Peru", *Ethnohistory* 65(1):1–23, doi 10.1215/00141801-4260638. Press: https://news.harvard.edu/gazette/story/2017/08/a-students-mines-voices-from-the-incan-past
- FitzPatrick, M. (2024) "New Insights on Cord Attachment and Social Hierarchy in Six Khipus from the Santa Valley, Peru", *Ethnohistory* 71(4):443–469. Preprint: https://osf.io/preprints/socarxiv/sr8kw
- Medrano, M. & A. Khosla (2024) "How Can Data Science Contribute to Understanding the Khipu Code?", *LAQ*, doi 10.1017/laq.2024.5: https://www.cambridge.org/core/journals/latin-american-antiquity/article/how-can-data-science-contribute-to-understanding-the-khipu-code/E2D0E68A0515F3F9582A23C63693F4CE
- Brezine, Clindaniel, Ghezzi, Hyland & Medrano (2024) "A New Naming Convention for Andean Khipus", *LAQ* 35(4):1039–1044, doi 10.1017/laq.2023.71: https://cambridge.org/core/journals/latin-american-antiquity/article/new-naming-convention-for-andean-khipus/A1B2108CA17B97489330EF7AC9BFB1B5
- Medrano, M. (2021) Gresham lecture "Knot Just Numbers": https://www.gresham.ac.uk/node/15237
- Milillo, L. PhD thesis (St Andrews, embargoed to 2030): https://research-portal.st-andrews.ac.uk/en/studentTheses/meaningful-matters-in-the-andean-khipu-technology/

## 5. Could not verify
- The full texts of Clindaniel (2019), Medrano & Khosla (2024), FitzPatrick (2024), Hyland (2017), and Urton & Brezine (2005) were not accessible: paywalled or fetch failures. Their specific methods and nulls are reported from abstracts, press, or third-party replications.
- Urton's exact list of seven binary features, and whether the sign count is 1,536 (2⁶ × 24) or about 1,500 by another route. Reviews give 2⁶ × 24 = 1,536.
- The details of Hyland's Collata sign inventory (number of colours and fibre types) beyond "95 symbols". Whether any supplementary cord-level data exists.
- The Puruchuco toponym sign (from memory).
- Whether KFG notebooks such as `equal_sums_inquiry_stats` and `benford_match` use formal nulls. The page fetch was truncated.
