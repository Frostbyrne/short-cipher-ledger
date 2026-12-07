# Rohonc Codex: prior-art survey

Compiled 2026-12-07. How sure each claim is:
**[V]** I checked it myself this session: fetched the file or API, ran counts, or read the primary text.
**[S]** Reported by a secondary source I read. Not checked against the primary.
**[U]** Could not verify.

Object: Library and Information Centre of the Hungarian Academy of Sciences (MTA KIK), Department of Manuscripts, shelfmark **MS K 114** (microfilm MF 1173/II). It has 224 leaves (448 pages) of about 12 × 10 cm, with 9–14 lines per page and 87 ink drawings. It came to the Academy in 1838 from Gusztáv Batthyány's library at Rohonc (now Rechnitz). [V: Király 2023, Láng 2010 preprint, MTAK record]

---

## 1. Transcription availability: verdict

**Usable digital transcription: YES for analysis. Not redistributable. No openly licensed full corpus exists.**

Two machine-readable full-length transcriptions exist and I downloaded both this session. Neither carries a licence. Everything else I found is synthetic, invented, or metadata only.

### 1a. Király & Tokai transcription, served by `rechnitzer-kodex.hu` [V]
- **URL:** https://rechnitzer-kodex.hu/ ("Der Rechnitzer Kodex"). It is a Vue single-page app. The JSON API endpoints come from `/js/app.js`:
  - `GET /api/GetPageList` returns 447 folio IDs (e.g. `"004v","004r",...`), listed in K&T's own reconstructed reading order, not shelf order. [V]
  - `GET /api/GetPage/<folio>` returns blocks (`blocktype: main`, captions etc.), and each block holds rows of `{text, rownumber}`. [V]
  - `GET /api/GetCharTable?orderBy={k_v6|v2_0|k_v5|v1_4}` returns the sign table. It has groups `grouping`, `styling`, `printing` (269 groups, 1,640 entries) and `special`. Each sign has codepoints under four encoding versions: v1_4, k_v5, v2_0 and k_v6. [V]
  - `GET /api/GetConversionTable` maps between those encodings. [V, endpoint exists; not downloaded]
  - `GET /api/GetDictionary/{en|hu}` returns the glossary. The English one has **979 entries**, each keyed by a code-word in PUA glyphs, with POS, gloss and folio/line citations (e.g. `044v01`). [V]
  - Font: `https://rechnitzer-kodex.hu/fonts/RohoncCodex.woff`. [S, via styopr613 provenance]
- **Encoding:** Unicode Private Use Area (U+E000–U+EBxx for signs, U+F0xx for editorial markup such as brackets for uncertain or damaged text). The text is **word-segmented with spaces**, following K&T's own segmentation. A single page (006r) uses 44 distinct PUA sign codes. [V]
- **Coverage:** 447 pages. Main-text-only counts, measured independently by two third parties on the same source (and not re-measured by me): **441 pages, 4,372 lines, 29,997 words, 72,862 glyphs, 1,594 PUA glyph types, mean 2.43 glyphs per word** [S: Walter-Evans 2026; styopr613 `kt_stats`]. The figure of "~87,000 glyphs" in your brief does not match this. It may include captions and headers or use a different unitisation. Treat it as unsourced.
- **Sign inventory:** the 1,594 PUA types include variants, ligatures and probably markup-adjacent forms. Third-party counts give the K&T dictionary as **885 codes after merging homographs, 841 glossed** [S: styopr613 ROHONC.md]. Walter-Evans repeats "841 signs" [S].
- **Licence:** **none stated.** `robots.txt` allows everything [V]. Király (2023, fn. 13) says the site exists, together with the digitised text, so that the authors' claims "are verifiable" (ellenőrizhetőek) [V, read in the Hungarian original]. That supports analysis. It does not permit redistribution. The server rate-limits: styopr613 reports 192 of 447 requests refused at 0.4 s spacing. Use ≥1.5 s spacing and cache locally.
- **Downloadable:** yes, page by page through the API. There is no bulk file.

### 1b. Anonymous 2014 "free and open" transcription (Brian, "sektu" blog) [V]
- **URL (dead original):** `http://quint.us/Roho/latest.txt`. The domain now serves something unrelated.
- **Archived copy (works):** https://web.archive.org/web/20180421091607id_/http://quint.us/Roho/latest.txt (222 KB, downloaded). [V]
- **Announcement and documentation:** https://sektu.blogspot.com/2014/03 and https://sektu.blogspot.com/2014/07. The blog also had a glyph catalogue (`quint.us/Roho/glyphbrowse`), search, and a page browser, all now dead. [S]
- **Format:** `Revision 2.5 as of 2014-09-18`. Lines are `<page>: <line>: <glyph glyph ...>`, with `;` for comments, `?` for uncertain or unclear, `#` for an unidentified glyph, and `[?]` for physical damage at a line edge. Glyph codes are capital-letter-plus-digit strings designed so that similar shapes get similar codes (C, CO, CX, CX1Q, B1CU for ligatures). **No word division.** [V]
- **Coverage (my count):** 214 pages (the numbering appears to be openings or pages of the scan, not folios), 4,284 lines, 64,901 tokens including 3,971 `#`, and 990 glyph types. styopr613 reports 4,250 lines, 60,407 readable tokens, 987 types and 6.5% unreadable; the small differences come from how `?`, `#` and damage markers are counted. The author called it about 90% complete and partly machine-produced by his own segmentation software. [V/S]
- **Line order:** stored in reading order, right to left already resolved. styopr613 tested this with 4-grams that straddle line breaks: 36.2σ for the stored order against −0.9σ reversed. [S]
- **Agreement with K&T:** 91.1% glyph agreement on comparable rows, against 12.9% at random. [S: styopr613; not checked by me]
- **Licence:** none. The intent is stated only as "It's time for a free and open transcription". The author is reachable only through the blog.

### 1c. Other candidates checked

| Candidate | URL | What it actually is | Usable as corpus? |
|---|---|---|---|
| styopr613/rohonc-codex (2026) | https://github.com/styopr613/rohonc-codex ; Zenodo https://doi.org/10.5281/zenodo.22902166 | LLM-assisted "reading" built on the K&T transcription. **Does not include the transcription or the dictionary** (`data/` is gitignored). It does include a test harness, derived statistics (CC BY 4.0), code (MIT), and prose (CC BY-NC-ND). `DATA_PROVENANCE.md` is the best existing map of sources and terms. Not peer reviewed. | No (needs K&T data); useful for its harness and stats [V] |
| MarioDiazRamos/rohonc-archival-data (2026) | https://github.com/MarioDiazRamos/rohonc-archival-data | Spanish-language structured *archival* metadata: 721 sources, 572 claims, 21 digitisation records (1840 press, Fischer 1889, Tóth 1899…), discrepancies. **No glyph text.** No licence. | No; useful as a bibliography [V] |
| Lackadaisical-Security/Rohonc-Codex-Decipherment (2025–26) | https://github.com/Lackadaisical-Security/Rohonc-Codex-Decipherment | "Old Romanian (Vlach)", "Brother Gheorghe of Alba Iulia, 1543", "99.2% confidence", "42-symbol rotational cipher", from a single session with an LLM (a Gemini analysis PDF is included). Lexicon JSONs map *its own* symbol names to words. No transcription traceable to the scans. Custom licences. | No [V] |
| umpolungfish/Rohonc_Cartographia and rohonc-engine (2026) | https://github.com/umpolungfish/Rohonc_Cartographia , https://github.com/umpolungfish/rohonc-engine | "RTFF" 12-symbol "family codes" (cr, hk, fa…). The sample file says it has "representative symbol density derived from paleographic analysis". The lines are **synthetic and repetitive, not a transcription**. It also miscites the codex as "Hungarian National Library, Oct. Hung. 73". | No: fabricated [V] |
| DiegoVallejoDev/codex-rohonczi-restoration (2026) | https://github.com/DiegoVallejoDev/codex-rohonczi-restoration | Image pipeline that denoises and synthetically colours the MTAK monochrome PDF (227 pages). Text not transcribed. | Images only (inherits MTAK terms) [V] |
| Zenodo "rohonc" (23 hits, 2025–26) | https://zenodo.org/search?q=rohonc | Almost all are amateur decipherment PDFs. Relevant: Lux 2026 claim audit (dataset, CC BY), https://doi.org/10.5281/zenodo.22980165 and https://doi.org/10.5281/zenodo.24704155 ; Walter-Evans 2026 structure tests, https://doi.org/10.5281/zenodo.24634202 ; Miazga "Rohonc Browser" (Windows exe, 177 MB), https://doi.org/10.5281/zenodo.18742583 . **None publishes a transcription file.** | No [V] |
| Kaggle | — | Nothing found. | No [U: search only] |
| Delia Huegel | http://rohonczcodex.wordpress.com/ | Iconography blog (c. 2012–14). No transcription. | No [S] |
| Miklós Locsmándi | Turán 6 (2006) 41–58 (print) | Statistical observations in print. No digital file found. | No [S] |
| Láng, *Real Life Cryptology* (AUP 2018, OA) | https://library.oapen.org/handle/20.500.12657/28452 | A book about early-modern Hungarian diplomatic ciphers. **The chapter list shows no Rohonc chapter.** I could not grep the full text because the OAPEN PDF download returned HTML. Láng's Rohonc book is a different title (§5). | No [S/U] |
| Gerhard Strasser | — | No Rohonc work found. He is a historian of universal languages and cryptography, which makes him relevant context only. | — [U] |
| Wikipedia/Wikimedia | — | No transcription attempts found on Commons or Wikisource. | No [V for Commons] |
| Jason Edward Lee, *The Rohonc Codex: A Working Solution* (Lulu) | https://www.lulu.com/shop/jason-edward-lee/the-rohonc-codex-a-working-solution/paperback/product-1y5v7zgw.html | Self-published print book that claims a "complete transcription" and glyph tables. Commercial, nothing digital. | No [U] |
| Klaus Schmeh (2018) | scienceblogs.de | Said that "as far as he knew, no transcript or font" was available, which predates the K&T site. | — |

### 1d. Page scans

| Source | URL | Resolution | Terms |
|---|---|---|---|
| MTAK REAL-MS record 80 | https://real-ms.mtak.hu/80/ | `Rohonci_Codex_K_114cs.pdf`: 11 MB, low-res monochrome, 227 spreads of about 880×545 px (≈100 ppi) [V for the file, S for the pixel size]. `Rohonci_Codex_K_114.pdf`: 39 MB, high-res colour, **restricted to repository staff** [V] | "Gratis OA – Tudományos / Oktatási Felhasználásra – Ne Add Tovább!" (free OA, scholarly/educational use, **do not redistribute**) [V] |
| Internet Archive mirror | https://archive.org/details/RohonciCodexK114cs | Same monochrome scan "without the Holybooks watermark": PDF plus `jp2.zip` (13.5 MB) and an ABBYY OCR (useless for this script) | Uploader marked it **Public Domain Mark 1.0** [V]. This conflicts with MTAK's terms. The manuscript is PD, but the scan's status depends on jurisdiction. |
| Wikimedia Commons, Category:Rohonci-kódex | https://commons.wikimedia.org/wiki/Category:Rohonci-k%C3%B3dex | 9 files (single pages 41, 44, 51, 7; two "Pages from the Rohonc Codex"; an Enăchiuc cover) plus `File:Rohonci Codex K 114cs (NO WATERMARK!) (IA RohonciCodexK114cs).pdf` (full scan, 12 MB) | Tagged "Public domain" [V] |
| Hamburg CSMC rescan (2015) | https://www.csmc.uni-hamburg.de/publications/aom/mom/39-en.html | Only 4 openings published on that page (40v/41r, 50v/51r, 82v/83r, 43v/44r). Wikipedia says 8 pages were published. | Credited to MTA. No licence stated [V] |
| MTA KIK direct | http://konyvtar.mta.hu/ | Original by special permission, or microfilm MF 1173/II | — |

**What this means for a statistical project:** you can compute anything from the K&T API and the 2014 file locally. You cannot publish either corpus. Publish code that fetches the K&T data plus derived statistics, which is what styopr613, Walter-Evans and Lux all did. An independent transcription from the scans would be the only route to a redistributable corpus, and only the ≈100 ppi monochrome scan is open.

---

## 2. Decipherment hypotheses

| Claimant | Year | Claimed language / script | Direction | Sign table published? | Tested? |
|---|---|---|---|---|---|
| Károly Szabó; forgery attributed to Sámuel Literáti Nemes | 1866 | 19th-c. forgery imitating "Székely-Hun" runes | n/a | n/a | No evidence links the codex to Literáti (Láng; Király 2023). The Academy's 1898 linguistics committee also called it a forgery. The 1571 letter (2026) refutes a 19th-c. origin. |
| Kálmán Némäti | 1889/1892 | Paleo-Hungarian | — | Sign catalogue of ~792–800 signs (MTAK Ms 884, manuscript) | No |
| Ottó Gyürk | 1970 | Constructed system. Identified numerals and a hyphen | R→L, top→bottom (line-break repeats) | No | Method was statistical (repeats) |
| Attila Nyíri | 1996 | Old Hungarian, read "spontaneously" | **Pages upside down** (he later realised) | No consistent table: signs take different values each time | Refuted on consistency (Gyürk; Láng 2010/2019) |
| Viorica Enăchiuc | 2002 | "Dacian" Vulgar Latin / proto-Romanian, 11th–12th c. Blaki history | **R→L, bottom→top** | **No** code table, though a word dictionary is given | Láng: same strings decoded differently, a frequent digraph read as different letters, wrong line order. Ungureanu 2003 rejects it on historical grounds |
| Mahesh Kumar Singh (with Bárdi) | **2004–05** (Turán), not 2009 | Hindi in an undocumented Brahmi variant | **L→R**, top→bottom (not R→L) | Transliteration of the first 24 pp. published in Turán. No consistent table | Csaba Varga 2005: one digraph read 11 ways, one string with 4 meanings |
| Miklós Locsmándi | 2004–06 | Constructed language, not Hungarian. Simple vs complex signs. A sign read as sentence delimiter | R→L | No | Statistical, unpublished as data |
| Gábor Tokai; Levente Zoltán Király | 2010–11 (Élet és Tudomány; Theologiai Szemle) | Calendar numerals; gospel references at "chapter" heads | R→L | Partial | — |
| **Király & Tokai** | **2018** Cryptologia 42(4); 2023; **2026 grammar** | **Code system** (word-level codebook, not an alphabet). Probably artificial language. Christian Catholic content: Genesis/prehistory, life of Christ, long Passion (to 54r), Resurrection to Pentecost, parables, Marian prayers, legends | R→L, top→bottom. Pages reordered (first page is 4v) | **Yes**: online dictionary (979 entries / ~841 glossed signs) and full transcription at rechnitzer-kodex.hu. Grammar in Cryptologia 2026 | Partly. Lux 2026 found 15 of 30 claims exactly checkable from the facsimile and 14 partly (AI-coded, not human-validated). Walter-Evans 2026 says the structure tests pass, but so does a Markov control. styopr613 found no repeats beyond ~5 lines, against K&T's reported 7-line parallel. Critics include Pelling, Timm and Auer |
| Láng (assessment) | 2010, 2011, 2019, 2021 | Code or pseudo-"perfect language", not a hoax. In 2021 "strongly believes" K&T | R→L | — | Critique of the earlier claims |
| Láng, Bobory, Király & Tokai | 2026 | Same script in 4 pages attached to a **1571** letter from Farkas Porhócs to Boldizsár Batthyány (Hungarian National Archives). Luke passages. Written at Torony by a nervous "deák" | — | — | Archival evidence |
| Rafał Miazga | 2023–26 | Sign-language-like notation with a large nomenclator, possibly by a deaf monk. Claims 99% read | R→L | His own transcription inside a Windows app | No [S] |
| E. B. Argunşah | 2026 (submitted) | The titulus on the cross at 51r reads "JÉZUS" in Székely rovás | R→L | Code on Zenodo | No |
| Various LLM-era claims | 2025–26 | Old Romanian/Vlach (Lackadaisical), Latin mappings, "496 solar grid", "Mohács liturgy" | various | Some lexicons | None credible [V: Zenodo listing] |

### 2.1 Sample decoded passages
- **Nyíri (1996)**, page upside down, in Old Hungarian: "Eljött az Istened… Your God has arrived. Oh, the Lord is flying. There are the holy angels…" [V: Láng 2019]
- **Enăchiuc (2002)**, "Vulgar Latin": "oar striol / inou iu oi iura fidi / tenis nitioi / inou nevi tenes sedani dit = / iu elicen vasi abdi bini / sunar edo lidi sunar titi tisa…", translated as "In our defense, in defense of the Strei! Go to Inau and swear!…". She reads *SUONARES* as "Hungarians". [V: Láng 2019]
- **Singh (2004–05)**: "Oh, Lord, the people here are very poor, sick and hungry, / give them skills and strength to satisfy their needs…" [V: Láng 2019]
- **Király & Tokai**: 137v03–04, read right to left: `úr_teremtő | szül-Mária | bűn | nélkül | Jézus | fogan | te-Mária` ("Lord-creator / bear-Mary / sin / without / Jesus / conceive / you-Mary"), which they identify with "Tu peperisti creatorem… Tu concepisti Jesum sine peccato" (Ave Sanctissima Maria). The subject's name-sign replaces pronoun and verb agreement, which is why a grammar is needed on top of the dictionary [V: Király 2023]. Their first anchor was Matthew 7:17–18 ("give", "tree") [S: Schmeh]. The 5r caption reads "Stop, stop, Abraham" (Akedah) [V: Király 2023].

### 2.2 What K&T decoded in the number and calendar system
- Numerals are Roman-like strokes, with a special sign for **6** in place of V and dedicated markers for 100 and 1000 (Király in comments). Pelling calls this a "1-6-10", effectively senary-flavoured, system. The numeral signs were first spotted by Gyürk (1970). [S: Pelling 2018, 2021]
- Dates are **Anno Mundi**: Mary's birth 5150 (15v, 17v), Jesus's birth 5166 (19v; the Magi at 21r), Resurrection-area 5199 (56v/58r/59r), an ordered list at 22v–23r and 28r–v, and "6666" at 028v02. [S]
- **Colophon at 223v**: "1560 years after the Lord Jesus went to the Father". With the Resurrection set 33 years after birth, this gives **AD 1593** [V: Király 2023, citing Tokai 2011]. The 2026 letter shows the script existed by 1571, so the codex was at least begun earlier.
- **Statistical evidence:** I found no published significance test in the K&T papers that I could access; the 2018 and 2026 full texts are paywalled to me. The case rests on interlinear translations, internal consistency across parallel passages, gospel cross-references, and caption/picture agreement. Király claims 80–90% of the text is translated, depending on the measure [S: Pelling 2021]. Third-party measures: the dictionary covers 62.1% of word tokens and 15.9% of word types [S: styopr613].

---

## 3. Known statistical facts

| Property | Value | Source |
|---|---|---|
| Sign inventory | ~150 "but always new ones" (Láng 2010) [V]; ~800 / 792 (Némäti 1889) [V via Király 2023, Wikipedia]; ~1,000 glyph codes (2014 transcription; 990 types, my count) [V]; 1,594 PUA types (K&T encoding) [S]; 841–885 dictionary codes [S]; "~100 frequent, several hundred appearing only once or twice" (Hamburg CSMC) [S] | The answer depends on how variants and ligatures are handled. Whether C/CO/CX is one sign is the classic merge question (sektu 2014) |
| Frequencies (2014 file, my count) | C 6077, I 5855, D 4719, O 4532, CO 3742, N 2815, H 1975, IX 1664, CX 1595, CX1Q 1048 | [V] |
| Entropy / Zipf | K&T encoding: H1 = 6.23 bits, redundancy 41.4%, Zipf α = 1.58, 643 hapax [S: Walter-Evans]. 2014 file: ~5.9 bits/glyph [S: sektu 2019, https://sektu.blogspot.com/2019/01]. The Zipf fit improves when C/CO/CX are merged [S] | Conditional-entropy structure passes shuffle tests, but a Markov control does too (Walter-Evans) |
| Words | K&T: 29,997 words, 2.43 glyphs per word. The **manuscript has no spaces**; segmentation is the transcribers' | [S] |
| Line structure | 9–14 lines/page. Right-justified. Hyphen-like **double stroke at the left line end** marks continuation. Chapter ends leave space at the bottom of the page, so the text runs top to bottom | [V: Láng 2010/2019] |
| Direction | R→L, top→bottom: Jerney 1844 (justification), Gyürk 1970 (repeats broken at line ends continue on the right of the next line), K&T. Line-break 4-gram test: 36.2σ for reading order against −0.9σ reversed (2014 file) | [V/S] |
| Delimiters | K&T sentence delimiter sits at the line end in 252 of 269 occurrences (styopr613). Locsmándi proposed a delimiter sign | [S] |
| Repeats | Long verbatim parallels: K&T report 133v07–134r02 ≈ 101r04–09 (7 lines). styopr613 finds ≤5 lines at word level. sektu found "40 … 40" parallels (p.5 R11; p.120–121) and the p.1 R4 ≈ p.124 R6 parallel | [S] |
| Line-break continuity | K&T words: 37.1% of straddling bigrams also occur inside lines, against 18.2% chance (39σ) | [S: styopr613] |
| Illustrations | 87 drawings (Csapodi 1973 says 87, not 57). Passion cycle 29r–56v/59r in order. 36% of tower finials are crescents, 18% knobs, 10% twisted crosses. The crescents are read as a depiction of the Holy Land, not Muslim authorship. Art historians (Sallay, Buzás) date the drawings to the 16th–17th c., Central Europe. Tokai finds Byzantine and late-antique iconographic models | [V: Király 2023] |
| Paper | Watermark "anchor in a circle with a star", Briquet 507–508. North Italy, **1530–1540** (similar marks 1530–1600), Venetian masters. Ink analysis "does not seem to contradict" a 16th-c. date | [V: Láng 2010 preprint fn. 13; Király 2023] |
| Missing leaves | At least 22 folios missing. The first and last gatherings are detached, so their order is uncertain | [S] |
| Provenance | Batthyány library. A 1743 catalogue lists "Magyar imádságok, volumen I in 12". The 1571 letter suggests it entered the Batthyány circle then | [S] |

---

## 4. Gaps and cautions
- I could not read the full texts of K&T 2018, K&T 2026 (grammar) or Láng et al. 2026. Semantic Scholar marks Láng et al. 2026 as hybrid OA under CC BY-NC-ND, but tandfonline returned 403. Fetching that PDF should be the next step.
- The figures 72,862 / 1,594 / 841 for K&T come from two 2026 non-peer-reviewed third parties that agree with each other. I did not download all 447 pages to re-measure them, out of courtesy to a rate-limited server.
- I did not check the 91.1% agreement between the two transcriptions.
- Most 2025–26 GitHub and Zenodo material is LLM-generated, and some of it is fabricated. Do not cite it as evidence.

---

## 5. Bibliography

**Primary and scholarly**
- Király, L. Z. & Tokai, G. (2018). Cracking the code of the Rohonc Codex. *Cryptologia* 42(4), 285–315. https://doi.org/10.1080/01611194.2018.1449147
- Király, L. Z. & Tokai, G. (2026). The grammar of the Rohonc Codex. *Cryptologia*, 1–42 (online 2026-09-29). https://doi.org/10.1080/01611194.2026.2693467
- Láng, B., Bobory, D., Király, L. Z. & Tokai, G. (2026). New evidence on the Rohonc Codex: authorship, provenance, and script continuity. *Cryptologia*, 1–24 (online 2026-10-14; OA CC BY-NC-ND). https://doi.org/10.1080/01611194.2026.2711207
- Király, L. Z. (2023). A Rohonci kódex teológiai karaktere. *Hagyomány, Identitás, Történelem 2022*, 363–376. https://doi.org/10.61376/hit.2022.kiraly.25 , PDF: https://htk.kre.hu/images/doc/kiadvanyok/reformacio-oroksege/HIT-2022/Kiraly_HIT2022.pdf
- Láng, B. (2010). Why don't we decipher an outdated cipher system? The Codex of Rohonc. *Cryptologia* 34(2), 115–144. https://doi.org/10.1080/01611191003605587 , preprint: https://repozitorium.omikk.bme.hu/server/api/core/bitstreams/3733e2c7-50d5-4cfd-b8ee-7159cefb2925/content
- Láng, B. (2019). Dead ends in breaking an unknown cipher: experiences in the historiography of the Rohonc Codex. *HistoCrypt 2019*. https://ep.liu.se/ecp/158/006/ecp19158006.pdf
- Láng, B. (2011). *A rohonci kód*. Budapest: Jaffa. https://www.academia.edu/1537618 ; English edition: *The Rohonc Code: Tracing a Historical Riddle*. Penn State UP, 2021. https://www.psupress.org/books/titles/978-0-271-09020-7.html (intro: https://www.psupress.org/sample_chapter/Lang_introduction.pdf)
- Christensen, C. (2022). Review of *The Rohonc Code*. *Cryptologia* 47, 282–284. https://doi.org/10.1080/01611194.2022.2026841
- Bobory, D. (2013). Review of *A rohonci kód*. *Hungarian Historical Review* 2(4), 938–943. https://www.academia.edu/5577690/
- Láng, B. (2018). *Real Life Cryptology*. Amsterdam UP (OA). https://library.oapen.org/handle/20.500.12657/28452
- Láng, B. (2026). From codes to contexts: the maturation of historical cryptology. *History Compass* 24. https://doi.org/10.1111/hic3.70034
- Ungureanu, D. (2003). Review of Enăchiuc (archived). https://web.archive.org/web/20040327150347/http://www.observatorcultural.ro/arhivaarticol.phtml?xid=8266
- Print only (no URL found): Jerney 1844 (*Tudománytár*); Szabó 1866 (*Budapesti Szemle*); Némäti 1889 (MTAK Ms 884) and 1892; Gyürk 1970 (*Élet és Tudomány* 25:1923–28); Csapodi 1973 (MTAK catalogue 5, p.109); Nyíri 1996; Enăchiuc 2002 (*Rohonczi Codex*, Alcor, ISBN 978-973-8160-07-1); Singh & Bárdi 2004–05 (*Turán* 2004/6–2005/1, 9–40); Varga 2005; Locsmándi 2006 (*Turán* 6:41–58); Tokai 2010–11 (*Élet és Tudomány* 65–66); Király 2011 (*Theologiai Szemle* 54:82–93).

**Data, scans and tools**
- K&T transcription and dictionary: https://rechnitzer-kodex.hu/ (API `/api/GetPageList`, `/api/GetPage/<folio>`, `/api/GetCharTable`, `/api/GetDictionary/en`)
- 2014 anonymous transcription (archived): https://web.archive.org/web/20180421091607id_/http://quint.us/Roho/latest.txt ; blog: https://sektu.blogspot.com/2014/07 , https://sektu.blogspot.com/2014/03 , https://sektu.blogspot.com/2019/01
- MTAK scan: https://real-ms.mtak.hu/80/
- Internet Archive: https://archive.org/details/RohonciCodexK114cs
- Commons: https://commons.wikimedia.org/wiki/Category:Rohonci-k%C3%B3dex
- Hamburg CSMC: https://www.csmc.uni-hamburg.de/publications/aom/mom/39-en.html
- styopr613: https://github.com/styopr613/rohonc-codex (see DATA_PROVENANCE.md, ROHONC.md, TESTS.md)
- Walter-Evans (2026), structure tests: https://doi.org/10.5281/zenodo.24634202
- Lux (2026), K&T claim audit: https://doi.org/10.5281/zenodo.24704155 , data: https://doi.org/10.5281/zenodo.22980165
- Miazga: https://doi.org/10.5281/zenodo.18360857 , https://doi.org/10.5281/zenodo.18742583 ; discussion: https://ciphermysteries.com/2023/04/10/rafal-miazga-and-the-rohonc-codex
- Argunşah (2026): https://doi.org/10.5281/zenodo.20369845
- Other repos checked: https://github.com/MarioDiazRamos/rohonc-archival-data , https://github.com/Lackadaisical-Security/Rohonc-Codex-Decipherment , https://github.com/umpolungfish/Rohonc_Cartographia , https://github.com/umpolungfish/rohonc-engine , https://github.com/DiegoVallejoDev/codex-rohonczi-restoration

**Commentary**
- Wikipedia: https://en.wikipedia.org/wiki/Rohonc_Codex
- Schmeh (2018): https://scienceblogs.de/klausis-krypto-kolumne/2018/06/05/rohonc-codex-top-ten-crypto-mystery-solved-part-2-of-2/?all=1
- Pelling (2018), numerals: https://ciphermysteries.com/?p=11000 ; Pelling (2021), review of Láng: https://ciphermysteries.com/2021/05/22/review-benedek-langs-the-rohonc-code ; Huegel: https://ciphermysteries.com/?p=5782 , http://rohonczcodex.wordpress.com/
- GreekReporter (2026), on the 1571 letter: https://greekreporter.com/2026/10/15/letter-new-light-mysterious-rohonc-codex/
