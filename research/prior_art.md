# Prior-Art Survey: Z13, Z32 and the Dorabella Cipher

Compiled 2026-12-06. Sources were web-searched and fetched where possible. Anything marked **[unverified]** was not confirmed against a primary source. Anything marked **[own check]** is a small computation done for this survey; the code is not part of the literature.

---

## 0. Executive summary

- **None of the three ciphers has an accepted solution as of Dec 2026.** Every claimed solution is unvalidated. The few rigorous works are mostly *negative results*:
  - Oranchak/Blake/Van Eycke 2024: Z13 and Z32 do not meet unicity requirements.
  - Hauer et al. HistoCrypt 2021 and Wase, Cryptologia 2023: Dorabella is not a simple English or Latin monoalphabetic substitution (MASC).
- **Correction to the brief's Z13 pattern.** In every transcription found, symbols 4 and 10 are **different glyphs**. The correct repeat structure is **1=12, 3=11, 5=7=9, 8=13**. Positions 2, 4, 6 and 10 are singletons, giving 8 distinct symbols. Oranchak's machine transcription is `AENz8K8M8tNAM`.
- **Correction on Z32 claimants.** Corey Starliper's 2011 claim was about **Z340** ("My name is Leigh Allen"), not Z32. "LABOR DAY" is part of **Fayçal Ziraoui's** 2021 Z32 reading.
- **Dorabella transcriptions disagree at several positions.** The disputes are concrete and enumerable (see §3.2). The most-used digital strings (Oranchak's and Hauer et al.'s) differ at 2 of 87 positions. Schmeh's 2017 blog string differs from both at about 23.
- **Unclear or doubtful names from the brief.** "Mark Stoneman" (Dorabella) was not found anywhere; the closest match is **Mark Pitt** (2015–2019). Searches for "Gaikowski" and "Alan Kent" as Z13 solutions turned up nothing verifiable.

---

## 1. Z13 ("My name is ___", letter postmarked 20 Apr 1970)

### 1.1 Context
The letter to the *San Francisco Chronicle* reads: "This is the Zodiac speaking. By the way have you cracked the last cipher I sent you? My name is —", followed by 13 symbols. It also contains a bomb diagram. Text: [Wikisource, April 20 1970 letter](https://en.wikisource.org/wiki/Zodiac_Killer_letter,_April_20th_1970).

### 1.2 Canonical transcription
- **Oranchak (zodiac-killer-ciphers repo, `Ciphers.txt`):** `AENz8K8M8tNAM`. Here `z` is the circle-cross (Zodiac ⊕) and `t` is a distinct, different symbol. [GitHub: doranchak/zodiac-killer-ciphers](https://github.com/doranchak/zodiac-killer-ciphers/blob/master/src/main/java/com/zodiackillerciphers/ciphers/Ciphers.txt)
- **Community Unicode renderings** (Cipher Mysteries comments): `AEN+8K8M8ωNAM` and `AEN⊕♉K♉M♉λNAM`. Symbol 10 is rendered as ω, λ, or "_I_" depending on the writer. All renderings keep #4 ≠ #10. [Cipher Mysteries 2017](https://ciphermysteries.com/2017/12/16/zodiac-killers-z13-cipher-meets-z340-cipher); [zodiacresearch blog 2025](https://zodiacresearch.blogspot.com/2025/07/canonical-cipher-3-z13-vol1-entropy.html)
- **"8" glyphs (positions 5, 7, 9):** Oranchak's code calls them "circled 8s". Some solvers treat them as wildcards or spaces. [Census.java](https://github.com/doranchak/zodiac-killer-ciphers/blob/master/src/main/java/com/zodiackillerciphers/names/Census.java)
- **Repeat structure [own check]:** 13 tokens and 8 types. Repeats: A {1,12}, N {3,11}, 8 {5,7,9}, M {8,13}.
- **Disputed readings:**
  - The identity and shape of glyph #10.
  - Whether the 8s are the same symbol as the Z408 "8".
  - Rotated or mirrored readings, e.g. Milton Kim's `NAMAENO…` as Japanese *namae no*.

  No formal glyph-variance study was found.

### 1.3 Claimed solutions (Z13)
See the master table in §4. Notes:
- **ALFRED E NEUMAN.** Proposed in Graysmith's *Zodiac Unmasked* (2002, p.128). Praised in Bauer's *Unsolved!* (2017) and on [History.com](https://www.history.com/articles/the-zodiac-ciphers-what-we-know). It needs **one misencipherment**: cipher N must stand for both F and M. [own check] It is otherwise pattern-consistent, including the singleton constraints under simple substitution.
  - Pelling's crib test placed ALFREDENEUMAN in Z340 (pre-solution): 197 of 328 positions survived the isomorph test. This was a feasibility count, not a significance test.
- **Name-shaped fits that satisfy the pattern with zero violations under homophonic rules [own check]:** e.g. LAURACATAPULT and GARYLYLELARGE. This illustrates non-uniqueness.
- **Named-suspect readings that are NOT pattern-consistent [own check]:**
  - EARLVANBESTJR: 6 violations under homophonic rules.
  - MARVINMERRILL: 6 violations.
  - MYNAMEISLEIGH: 6 violations.

  These claims therefore rely on extra machinery (anagram, Vigenère, number tricks), not straight substitution.
- **Z408 key applied naively [own check]** with Oranchak's symbol-letter correspondence: `WEEDASAHAREWH`. This is meaningless. It assumes Oranchak's glyph codes mean the same glyphs across ciphers, which should be verified against images. Rick A. Roberts gives a similar reading, `WEE(ZODIAC)OIKOIHIREWH`.
- **Z340 key:**
  - Ziraoui (2021) used it with a calendar-position and Trifid step to get "KAYR" → Lawrence Kane/Kaye.
  - Wikipedia reports Ryan Garlick (UNT) getting "DR EAT A TORPEDO" via the Z340 key **[unverified mechanism]**. That string has 2 pattern violations [own check].

### 1.4 Computational / statistical work on Z13
- **Oranchak's enumerations** ([Z13 Solutions wiki](http://zodiackillerciphers.com/wiki/index.php?title=Z13_Solutions)):
  - Hundreds of name and phrase fits.
  - 3,142 two-word solutions.
  - About 1.28 million three-word phrases.
  - Census-name enumeration code: `Census.z13Search()`, `Z13WordSearch`, `Z13CorpusScanner`, `LaffertyZ13`.

  **Name-database enumeration has therefore been done, as a demonstration of non-uniqueness.** No calibrated null model or likelihood ranking was published.
- **Oranchak, Blake & Van Eycke** ([arXiv:2403.17350](https://arxiv.org/abs/2403.17350), §8.2.1): under minimal assumptions Z13 and Z32 "do not meet the unicity distance requirements"; "there is no known test that can scientifically falsify or validate candidate solutions."
- **Alex Baber (2025)** claimed census plus "AI" narrowing to Marvin Merrill (alias of Marvin Margolis). Ex-NSA Ed Giorgio endorsed it, per LA Times coverage. The method has not been published in reproducible form. Critics include The Decipherist and Margolis's son. [Newsweek](https://www.newsweek.com/were-zodiac-killer-black-dahlia-murderer-same-man-marvin-margolis-11259702); [Decipherist critique](https://thedecipherist.com/api/pdf/why_the_baber_case_is_a_hoax)
- **Zenodo preprints, 2025–26 (all unreviewed, no null-model statistics):**
  - Dominik, "Revisiting the Zodiac Z13: Constraint Collapse…", Nov 2025. [zenodo 17593525](https://zenodo.org/records/17593525)
  - Bradford, "A Vigenère Solution… MY NAME IS LEIGH", Mar 2026. Tested 4,388 names but used no baseline; lists "Anthropic (Claude AI)" as contributor. [zenodo 19245779](https://zenodo.org/records/19245779)
  - Also [zenodo 17561378](https://zenodo.org/records/17561378) **[not read]**.

---

## 2. Z32 ("Button" letter, 26 Jun 1970) and the Mt. Diablo / radians clue

### 2.1 Context
- The letter enclosed a Phillips 66 Bay Area map. Mt. Diablo is marked with a crosshair labelled 0/3/6/9 clockwise, "0 is to be set to Mag. N."
- Zodiac claimed the map plus the code locate a buried bomb ("you have untill next Fall to dig it up").
- PS in the 26 Jul 1970 "Little List" letter: "The Mt. Diablo code concerns Radians + # inches along the radians."
- Sources: [Wikisource June 26](https://en.wikisource.org/wiki/Zodiac_Killer_letter,_June_26th_1970); [Wikisource July 26](https://en.wikisource.org/wiki/Zodiac_Killer_letter,_July_26th_1970). Map image: [zodiackiller.com HugeMap](http://www.zodiackiller.com/HugeMap.html)

### 2.2 Canonical transcription
- **Oranchak:** `C9J|#OktAMf8oORTGX6FDVj%HCELzPW9`, laid out as 2 rows on a 17-wide grid. [Ciphers.txt](https://github.com/doranchak/zodiac-killer-ciphers/blob/master/src/main/java/com/zodiackillerciphers/ciphers/Ciphers.txt)
- **Repeat structure [own check]:** 32 tokens, 29 types. Repeats: C {1,26}, 9 (triangle) {2,32}, O {6,14}.
- **Praetorian (2026) named-glyph transcription:**

  `C TRIANGLE J I SQUARE O K DOWNARROW A M F TRIANGLE OMEGA O R T G X CIRCLEX F D V ZIGZAG FILLEDCIRCLE H C E L CIRCLEPLUS P W TRIANGLE`

- **Disputed readings, from comparing the two:**
  - Position 12 is `8` (distinct) for Oranchak and the same triangle as positions 2 and 32 for Praetorian.
  - Positions 11 and 20 are `f` vs `F` (distinct, probably reversed F) for Oranchak and identical "F" for Praetorian.
  - Pelling counts exactly three repeated shapes (C, O, hollow triangle), which agrees with Oranchak. Whether #12 is a filled or hollow triangle matters.

### 2.3 Claimed solutions (Z32)
- **Gareth Penn (1981 article; *Times 17*, 1987):** radian geometry centred on Mt. Diablo, aligning attack sites. This is geometric, not cryptographic. Pelling calls it "fairly unlikely." [Cipher Mysteries Z32](https://ciphermysteries.com/zodiac-killer-z32)
- **Sundberg & Thelin (2014):** Z32 as shorthand or half-plaintext. Known only via Foxon's citation **[not read directly]**.
- **Fayçal Ziraoui (June 2021):**
  - Used the Z340 key and found fragments "NORT", "IDOBLA" (Diablo), "FIND", "LABOR", "DAY".
  - His coordinate guess points to Lake Tahoe, tied to Donna Lass's disappearance on Labor Day 1970.
  - Emmanuel Thomé (INRIA) called the methods sound. Others called the choices arbitrary.
  - [IFLScience](https://www.iflscience.com/editors-blog/zodiac-killers-final-two-messages-may-have-been-decoded-and-his-identity-finally-revealed-once-and-for-all/); [Oxygen](https://oxygen.com/crime-news/faycal-ziraoui-says-he-cracked-remaining-zodiac-ciphers)
- **Floe Foxon (IACR ePrint 2023/982):**
  - Polar coordinates from Mt. Diablo using the clock-dial reading; implausible coordinates are excluded, leaving one candidate.
  - Tested as plaintext under Z340-style transposition. The author says further work is needed.
  - The PDF returned 403 to automated fetch, so this survey relies on the abstract and secondary summaries. [ePrint 2023/982](https://eprint.iacr.org/2023/982)
- **Dominik (Dec 2025 / Jan 2026, Zenodo):** argues Z32 is "formally underdetermined" or "structurally undecodable". [17966491](https://zenodo.org/records/17966491); [18202334](https://zenodo.org/records/18202334)
- **D. Stampher (2026, Zenodo + GitHub):**
  - Claims plaintext "IN THREE AND THREE EIGHTHS RADIANS TEN", projected to 38.10995 N, 122.18535 W (near Lake Herman Rd).
  - [zenodo 18645227](https://zenodo.org/records/18645227); [github dstampher/zodiac-z32-cipher](https://github.com/dstampher/zodiac-z32-cipher); also [zenodo 18335902](https://zenodo.org/records/18335902) **[not read]**.
- **Nathan Sportsman, Praetorian (posted 1 Apr 2026, note the date):**
  - Splits the cipher at the triangles into bearing/distance/action trigrams. Brute force over 22,500 radian and 1,476 degree parameter combinations, with a "Bayesian posterior" (degree 50%, radian 39%).
  - Self-admittedly post-hoc; no out-of-sample test.
  - [Praetorian](https://www.praetorian.com/blog/a-possible-solution-to-the-zodiac-killer-z32-cipher/)
- **Forum work:**
  - Bearing about 58° true and about 21.6 mi from the summit.
  - Pelling's "o'clock with magnetic north" reading: SF sits at roughly 8 o'clock with 1970 declination of about 15–17° E.
  - [Tapatalk "Radians, hopefully a final note"](https://www.tapatalk.com/groups/zodiackillerfr/viewtopic.php?p=202412)
- **Z408 key applied [own check]:** `?if?lnirwhda?ngoaoesnbxlt?etdiei`. Nonsense; 4 symbols do not occur in Z408. Pelling reaches the same conclusion.
- **Lyndon Lafferty:** linked by the brief to Z32, but no Z32 claim was found. Oranchak's wiki lists a Lafferty **Z13** reading ("NAME (IS) GRANT").

### 2.4 Statistical status
- Oranchak et al. 2024: with 29 of 32 symbols unique it is "almost trivial to generate plausible plaintexts."
- **No published work combines the cipher with the map/radians constraint in a falsifiable joint likelihood with a pre-registered null.** Praetorian comes closest in spirit but tuned its parameters on the target.

---

## 3. Dorabella (Elgar to Dora Penny, 14 July 1897)

### 3.1 Facts
- 87 characters on 3 lines (29/31/27).
- Each glyph is 1–3 semicircles in 8 orientations at 45° steps, giving 24 possible types. Only **20 types are used** in the Hauer et al. transcription.
- A small dot follows the 5th character of line 3. A possible second dot appears in some editions: Pelling's 1947 edition has none, Belanger's 1949 copy shows one.
- The only source is Dora Powell (née Penny), *Edward Elgar: Memories of a Variation* (Methuen 1937; later editions). **The original is lost.**
- Penny's account: the note was enclosed in a letter from Alice Elgar to Dora's stepmother, with "Miss Penny" pencilled on the back. She "never had the slightest idea" what it meant. [Wikipedia](https://en.wikipedia.org/wiki/Dorabella_Cipher); [Cipher Mysteries](https://ciphermysteries.com/other-ciphers/the-dorabella-cipher)

### 3.2 Transcriptions (verbatim)
**(a) Hauer et al. consensus** (majority of 5: Schmeh 2018, Hartmeier 2017, Pelling 2012, and two of the authors). The letter A–H is the orientation, the digit 1–3 the semicircle count. [arXiv:2509.17950](https://arxiv.org/html/2509.17950v1)
```
A2 E3 B2 A3 A1 C2 G1 A3 D1 H2 B3 F2 F1 B1 F2 C3 F2 F2 C2 E3 E3 F2 B1 H1 H2 H1 C1 B3 F3
G1 F2 G1 C2 H1 A3 D1 D2 A3 B2 F2 F2 B2 C2 C1 F1 G1 F2 B3 F2 C2 G2 F3 F1 B1 H1 D1 D1 H1 B3 F3
B2 F3 C2 G2 F3 B2 B1 G2 G3 C1 F3 B2 F2 C2 G2 F1 F3 C1 A3 E3 C1 F3 C2 A3 B1 H1 A3
```
**(b) Oranchak (`Ciphers.txt`)**, a single string, split here at 29/31/27:
```
BPECAHTCKYFRQDRIRRHPPRDXYXGFS
TRTHTCKLCERREHGQTRFRHUSQDXKKXFS
ESHUSEDUWGSERHUQSDCPGSHCDXC
```
**(c) Schmeh, Cipherbrain "Top 50 #26" (2017)**, letters in first-occurrence order. [link](https://scienceblogs.de/klausis-krypto-kolumne/2017/08/03/the-top-50-unsolved-encrypted-messages-26-the-dorabella-cryptogram/)
```
ABCDE FGDHA IJKLJ MJJFB BJNGO GNIP
GJGFQ DHRSC JJCFN KGJIJ FTPKL QHHQI P
CPFUP CLUUN PCJFU KPNDB NPFDL ED
```
**(d) Elgar's notebook ("Marco") key applied by Pelling.** The apostrophe marks the dot.
```
BLTACEIARWUNISNFNNELLHSYWYDUO
INIEYARQATNNTEDMINUNEHOMSYRRYUO
TOEHO'TSHGDOTNEHMOSALDOEADYA
```
**Disagreements between these readings [own check, 1-based positions over 87]:**
- **(a) vs (b): positions 34 and 78.** At 34, (b) has T, which elsewhere = G1, while (a) has H1. At 78, (b) has D (= B1) while (a) has C1.
- **(d) vs (b):** positions **13, 22, 34, 85**. Position 34 is disputed by two independent comparisons, so it is the most ambiguous glyph.
- **(c) vs (b):** about 23 positions conflict, and (c) has only 21 distinct letters. It is not isomorphic to (a) or (b), e.g. it makes position 1 = position 10. Treat (c) as a variant reading or erroneous; check against the image before using it.

### 3.3 Elgar's cipher-related material
- **1896 "Nihilist" cryptogram:**
  - Set by John Holt Schooling in the *Pall Mall Magazine* (April 1896) as part of a "Secrets in Cipher" series; some sources say *Pall Mall Gazette*.
  - Elgar solved it in a night and noted the solution on sheet music for *Cockaigne*. The Elgar Birthplace holds index cards on it.
  - He bragged about it in R. J. Buckley's 1905 biography.
  - A Nihilist cipher is a Polybius-square derivative.
  - [Nautilus 2013](https://nautil.us/the-artist-of-the-unbreakable-code-234588); [enigmathemeunmasked blog](https://enigmathemeunmasked.blogspot.com/2021/10/elgars-german-sixth-enigma-ciphers.html) (enthusiast source)
- **"Liszt fragment" (April 1886):** 18 similar glyphs in a concert programme margin. Anthony Thorley proposed "GETS YOU TO JOY, AND HYSTERIOUS"; Schmeh finds it unconvincing. [Cipher Mysteries](https://ciphermysteries.com/2015/05/30/elgars-hysterious-other-ciphertext)
- **Notebook ("Marco") pages, 1924 or later** (dated by the dog Marco, 1924–1939), at the Elgar Birthplace:
  - Same semicircle system. Letter grouping per Thomas Ernst: `ABC DEF GHIJ / KLM NOP / QRS / TUVW / XYZ`, giving 24 symbols with I/J and U/V merged.
  - Enciphered samples: "MARCO ELGAR", "A VERY OLD CYPHER", "DO YOU GO TO LONDON?"
  - Also clock-face-like diagrams (per Wikipedia).
  - Applying this key to Dorabella gives the nonsense in (d).
  - [Schmeh 2018](https://scienceblogs.de/klausis-krypto-kolumne/2018/07/13/two-more-unsolved-cryptograms-created-by-edward-elgar/)
- **"Cryptogram" card:** 18 semicircle glyphs in 3 lines plus "b -8, 5; · : x". Covered in Bauer's *Unsolved!*.
- **Sotheby's 2016 Lot 92 micro-cryptogram.** [Cipher Mysteries](https://ciphermysteries.com/2016/07/02/elgar-micro-cryptogram-sold-at-sothebys)
- **Wordplay habits:**
  - "Craeg Lea" is built from (C)arice, (A)lice, (E)dward + ELGAR reversed.
  - The GEDGE musical cryptogram.
  - Phonetic spellings such as "Dorabellllla".
  - Backslang, e.g. "crehpi" for cipher, per Gaffney via Nautilus.
  - **The brief's "Japanese" phonetic style and the specific reversed forms could not be verified online.** Check Percy Young (ed.), *Letters to Nimrod* (1965), and Kevin Allen's Jaeger study.
- **"EACGB" 1920s cipher:** **not found in any source**. It may be misremembered.

### 3.4 Claimed solutions and analyses (Dorabella)
See the table in §4. Key computational and statistical works:
- **Sams (1970), *Musical Times* 111(1524):151–154:**
  - 109-letter reading ("STARTS: LARKS! IT'S CHAOTIC, BUT A CLOAK OBSCURES MY NEW LETTERS…") from 87 glyphs, explained as phonetic shorthand.
  - Hauer et al. call it "not systematic, verifiable, or falsifiable."
  - [JSTOR 956733](https://www.jstor.org/stable/956733)
- **Schmeh (HistoCrypt 2018), "Examining the Dorabella Cipher with three lesser-known cryptanalysis methods":** vowel and consonant identification; no usable result. In 2021 he raised the forgery-by-Dora hypothesis, based on Ernst. [fake post](https://scienceblogs.de/klausis-krypto-kolumne/is-the-dorabella-cryptogram-a-fake/)
- **Hauer, Choi, Sundar, Hindle, Smallwood, Kondrak, "Experimental Analysis of the Dorabella Cipher with Statistical Language Models", HistoCrypt 2021.** This is the most rigorous work. [PDF](https://ecp.ep.liu.se/index.php/histocrypt/article/download/159/115); code and data [doi:10.5281/zenodo.4819086](https://doi.org/10.5281/zenodo.4819086). Findings:
  - The best MASC solver (HillClimbC) reaches about 88% decipherment accuracy on random 87-character English ciphers, yet gives gibberish on Dorabella (`ychswamsopledieveeacceirprult…`). Conclusion: not a simple English MASC.
  - TRIAL language-ID over 380 languages ranks Latin 1st, English 3rd, Scots 5th.
  - A text-vs-music classifier favours language.
  - **Mirrored adjacent pairs:** 13 observed vs a mean of 3.64 in enciphered English, **p ≈ 0.0012** (123 of 100k). Interpreted as structure, not a hoax.
  - The longest run with no two adjacent equal semicircle counts is 12, p ≈ 0.27, so not significant. This tests Keith Massey's 2017 "friendly joke" claim.
- **Wase (2023), "Dorabella unMASCed", *Cryptologia* 49(1):15–24:** modern solvers solve MASCs of this length but fail on Dorabella. Conclusion: not an English or Latin MASC. [doi:10.1080/01611194.2023.2271466](https://doi.org/10.1080/01611194.2023.2271466)
- **Hauer et al., "Dorabella Cipher as Musical Inspiration"** (2021 SMP workshop; arXiv Sept 2025):
  - A melody (CANTUS-corpus) language model yields a semi-musical decipherment, which was then edited by hand.
  - Explicitly **not** a claimed solution. Pitch-plus-duration encodings were judged unlikely.
  - [arXiv:2509.17950](https://arxiv.org/abs/2509.17950)
- **Elgar Society 2007 centenary competition:** £1,500 prize, judges chaired by Kevin Jones, 7 serious entries, **no winner**. Entries were described as "disconnected chain[s] of bizarre utterances." [BBC Proms archive](https://web.archive.org/web/20120316162757/http://www.bbc.co.uk/proms/2007/interact/puzzles/dorabellacode.shtml)

---

## 4. Master table of claimed solutions

| Cipher | Claimant | Year | Claim | Method | Statistically tested? / status |
|---|---|---|---|---|---|
| Z13 | R. Graysmith; C. Bauer endorsing | 2002 / 2017 | ALFRED E NEUMAN | Homophonic substitution, 1 misencipherment | No. Pattern fit only; Pelling crib-feasibility count in Z340 |
| Z13 | Ryan Garlick | — | DR EAT A TORPEDO | Z340 key (per Wikipedia) | No; 2 pattern violations [own check] |
| Z13 | Fayçal Ziraoui | 2021 | KAYR → Lawrence Kane/Kaye | Z340 key → numbers → differences → Trifid | No. Widely viewed as arbitrary |
| Z13 / Z340 | Case Breakers (Colbert, Bucholtz) | Oct 2021 | Gary Francis Poste | Anagram/letter removal in Z340 plaintext; "alternate message" undisclosed | No; FBI dismissed it; Oranchak: "vanishingly unlikely" |
| Z13 | "Cindee" (blog comment) | 2020 | Earl Van Best Jr | Anagram-style | No; 6 pattern violations [own check]. (Gary L. Stewart's 2014 book makes Van Best claims mainly via Z340 [unverified detail]) |
| Z13 | Lyndon Lafferty | ~2012 | NAME (IS) GRANT | Anagram (per Oranchak wiki) | No |
| Z13 | Alex Baber | 2025 | Marvin Merrill (= Marvin Margolis) | Census + "AI" + cryptanalysis; not published | No reproducible test; ex-NSA endorsement; contested |
| Z13 | T.C. "SDS" (zodiacresearch blog) | 2025 | Andrea J. Odell | Shannon-entropy "cascade" from Z340 | Entropy figure only; no hypothesis test |
| Z13 | M. Dominik (Zenodo) | 2025 | No plaintext; "corridor" in Z340 | Structural argument | No |
| Z13 | J. Bradford (Zenodo) | 2026 | MY NAME IS LEIGH (Arthur Leigh Allen) | Vigenère with crib | Candidate counts but no null/baseline |
| Z13 | Oranchak (wiki) | 2010s–2023 | Thousands of fits | Exhaustive word/name/census search | Demonstrates non-uniqueness |
| Z340 (not Z32) | Corey Starliper | 2011 | "My name is Leigh Allen" | Shifting Caesar key | Refuted; superseded by the 2020 solution |
| Z32 | Gareth Penn | 1981 / 1987 | Radian geometry linking crime scenes | Map geometry | No; doubted |
| Z32 | Sundberg & Thelin | 2014 | Shorthand / half-plaintext | — | Not read; criticised by Foxon |
| Z32 | Fayçal Ziraoui | 2021 | LABOR DAY / FIND / DIABLO; Lake Tahoe coordinates | Z340 key + coordinate guess | No |
| Z32 | Floe Foxon | 2023 | Single polar coordinate candidate | Clock-dial polar coordinates + Z340 transposition | Partial; author says incomplete |
| Z32 | M. Dominik | 2025–26 | Z32 is underdetermined / undecodable | Formal argument | Not peer-reviewed |
| Z32 | D. Stampher | 2026 | "IN THREE AND THREE EIGHTHS RADIANS TEN" | Search + geographic projection; code on GitHub | Not independently assessed |
| Z32 | N. Sportsman (Praetorian) | Apr 2026 | Triangle centroid on Diablo meridian | Parameter brute force + Bayesian weights | Post-hoc; tuned on target |
| Dorabella | Eric Sams | 1970 | "STARTS: LARKS! IT'S CHAOTIC…" | Frequency analysis + phonetic shorthand | Not falsifiable (109 letters from 87 glyphs) |
| Dorabella | Tony Gaffney ("Jean Palmer") | ~2007–08 | Private-language reading | Notebook clock diagram, backslang | No |
| Dorabella | Tim S. Roberts | 2009 | "Lady Penny, writing in code is such busy work…" | MASC with 2 glyphs per letter | Informal statistical argument; Pelling doubtful |
| Dorabella | Richard Henderson | 2011 | Affectionate message | MASC + 2 nulls | No |
| Dorabella | Mark Pitt | 2015–19 | "DORA X" key, dial cipher; also Liszt fragment | Initials of Variations dedicatees | No |
| Dorabella | Allan Gillespie | 2015 | — | Running key + stutter | No |
| Dorabella | Keith Massey | 2017 | Friendly joke / nonsense | Mirror pairs, semicircle runs | Tested by Hauer 2021: mirror effect real (p≈0.001), run effect not |
| Dorabella | Thomas Ernst / K. Schmeh | 2017 / 2021 | Forgery by Dora Penny | Handwriting/angle patterns, provenance | Circumstantial |
| Dorabella | James Mulliss | 2019 | — | [link](https://jamesmulliss.wordpress.com/the-dorabella-cipher-solution/) | No |
| Dorabella | Wayne Packwood | 2020 | Chess-romance line + "RATS" | Dot-"baton" rearrangement, per-glyph shifts | No; shifts unexplained |
| Dorabella | Zackery Belanger | 2021–26 | Rose key; botanical plant list; "Like to the Damask Rose" | Multi-key rotations | Self-rated "moderate"; no probability test. [dearcipher.space](https://www.dearcipher.space/enigma) |
| Dorabella | Dan Bartlett | 2024 | Anagram reading ("Alice") | Book | No |
| Dorabella | Javier Atance; Santa & Santa (2010) | — | Music (scale degrees, π) | Orientation → note | Hauer 2021: music unlikely |
| Dorabella | Hauer et al. | 2021 / 2025 | Melody "inspiration" | Melody-LM decipherment | Explicitly not a solution |

---

## 5. Serious computational infrastructure and literature
- **Z340 solution:** found 5 Dec 2020 by Oranchak, Blake and Van Eycke. It is a homophonic cipher with diagonal (knight's-move-like) transposition over sections, plus misencipherments. About 650,000 transposition candidates were run through **AZdecrypt** (Van Eycke).
  - The FBI CRRU verified it.
  - Paper: [arXiv:2403.17350](https://arxiv.org/abs/2403.17350).
  - Unicity: J. von zur Gathen, "Unicity distance of the Zodiac-340 cipher", *Cryptologia* (2023), gives ≤152 characters, so 340 is uniquely solvable.
- **Tools:**
  - AZdecrypt (homophonic n-gram solver).
  - zkdecrypto (older open-source homophonic solver).
  - Oranchak's Java toolkit (GitHub `doranchak/zodiac-killer-ciphers`).
  - For MASCs: HillClimb/HillClimbC (Norvig), TreeSearch (Hauer et al. 2014), Unravel (Nuhn et al. 2015).
  - BION cipher-type classifier, which classified Dorabella as "patristocrat".
- **Books and lists:**
  - Craig Bauer, *Unsolved!* (Princeton UP, 2017), chapters on Dorabella and Zodiac.
  - Schmeh, Top 50 unsolved list (Dorabella is #26).
  - Elonka Dunin, [Unsolved codes list](https://elonka.com/UnsolvedCodes.html) and *Mammoth Book of Secret Codes* (2006).
  - Nick Pelling, [Cipher Mysteries](https://ciphermysteries.com), with Zodiac and Dorabella categories.
- **Unicity, back-of-envelope [own check, not from literature]:**
  - English redundancy is about 3.2 bits per character.
  - **Dorabella as a MASC** (20 used types → 26 letters): key entropy is about log2(26!/6!) ≈ 79 bits, so U ≈ 25 characters. At 87 characters it is **well above unicity**, which is why solver failure is evidence against a MASC.
  - **Z13** (8 types, homophonic key, 26^8 ≈ 37.6 bits): U ≈ 12. That is marginal, but the real determinant is the count of fluent 13-letter strings matching the isomorph. Oranchak shows thousands, so it is non-unique in practice.
  - **Z32** (29 types): key entropy ≫ 32 × 3.2 bits, so hopeless without the side channel (map/radians).

---

## 6. Open gaps (where rigorous statistical work has NOT been done)
1. **Z13 isomorph null model.**
   - Nobody has published the probability that a random fluent string or name of a given class fits the 1=12, 3=11, 5=7=9, 8=13 pattern, with and without singleton-distinctness and one misencipherment allowed.
   - Without that baseline, claims like ALFRED E NEUMAN or LEIGH cannot be ranked. A census-weighted likelihood of every (first, last) name fit is missing.
2. **Z13 glyph uncertainty.** There is no formal transcription-variance analysis (symbol #10; whether the 8s are Z408/Z340 homophones). There is no test of Z13 under the actual Z340 key with every homophone ambiguity enumerated and scored against a null.
3. **Z32 joint model.**
   - No study treats the cipher, map scale (Phillips 66 sheet, roughly 6.4 mi/in claimed), 1970 magnetic declination, and "radians + # inches" as one constrained hypothesis space.
   - Such a study would need pre-registered parameters and a Monte-Carlo false-alarm rate, i.e. how often random 32-glyph strings "decode" to coordinate-like phrases under the same freedom.
   - The exact map edition and scale should be pinned down from archival copies.
4. **Z32 transcription.** The disputes at positions 11/20 and 12 have not been resolved from high-resolution scans.
5. **Dorabella transcription consensus.**
   - Positions 13, 22, 34, 78 and 85 (and the second dot) need image-level adjudication and sensitivity analysis.
   - Hauer et al. gave a consensus but no per-position vote table.
6. **Dorabella beyond MASC.** Few results exist under homophonic, nomenclator, phonetic/backslang, anagram, or mirrored-pair-as-digraph models. Hauer et al. suggest mirrored pairs could encode double letters, but this is untested.
   - **The Marco notebook grid** (`ABC DEF GHIJ / KLM NOP / QRS / TUVW / XYZ`) as a *structured* key family (rotations, offsets) has not been exhaustively searched with a language-model score and null calibration.
7. **Forgery hypothesis.** There is no quantitative comparison of Dorabella glyph-angle statistics against the Marco pages, the Liszt fragment, or Dora's handwriting.
8. **Systematic falsification of published claims.** No paper scores the claims in §4 under a common metric (description length or likelihood ratio against random keys).

---

## 7. Could not verify
- Foxon 2023 full text (403 on fetch).
- Wase 2023 full text (paywall; abstract only).
- The Sundberg & Thelin paper.
- Gary L. Stewart's specific Van Best cipher claims.
- Any "Gaikowski" or "Alan Kent" Z13 solution.
- "Mark Stoneman".
- Elgar's "Japanese" spelling and the "EACGB" cipher.
- The Z13 Solutions wiki's total count.
- Zenodo 17561378 and 18335902.
- No 2026 Dorabella claim beyond Belanger's March 2026 refinement was found. Very recent items may have been missed.

## 8. Bibliography (URLs)
- Oranchak, Blake, Van Eycke (2024). The Solution of the Zodiac Killer's 340-Character Cipher. https://arxiv.org/abs/2403.17350
- Oranchak, zodiac-killer-ciphers (code, transcriptions). https://github.com/doranchak/zodiac-killer-ciphers
- Oranchak, Z13 Solutions wiki. http://zodiackillerciphers.com/wiki/index.php?title=Z13_Solutions
- von zur Gathen, J. (2023). Unicity distance of the Zodiac-340 cipher. *Cryptologia*.
- Foxon, F. (2023). On the 32-Character Zodiac Cipher. IACR ePrint 2023/982. https://eprint.iacr.org/2023/982
- Pelling, N. Zodiac Killer Z32. https://ciphermysteries.com/zodiac-killer-z32
- Pelling, N. (2017). Zodiac Killer's Z13 cipher meets Z340 cipher. https://ciphermysteries.com/2017/12/16/zodiac-killers-z13-cipher-meets-z340-cipher
- Pelling, N. The Dorabella Cipher. https://ciphermysteries.com/other-ciphers/the-dorabella-cipher
- Bauer, C. The Zodiac ciphers: what we know. https://www.history.com/articles/the-zodiac-ciphers-what-we-know
- Bauer, C. (2017). *Unsolved!* Princeton UP. ISBN 978-0691167671.
- Wikipedia, Zodiac Killer. https://en.wikipedia.org/wiki/Zodiac_Killer
- Wikisource, Zodiac letters (Apr 20, Jun 26, Jul 26 1970). https://en.wikisource.org/wiki/Zodiac_Killer_letter,_April_20th_1970 (and analogous URLs)
- IFLScience (2021), Ziraoui claim. https://www.iflscience.com/editors-blog/zodiac-killers-final-two-messages-may-have-been-decoded-and-his-identity-finally-revealed-once-and-for-all/
- Oxygen (2021), FBI dismisses Case Breakers. https://oxygen.com/crime-news/fbi-dismisses-case-breakers-claim-they-solved-zodiac-killer-case
- Rolling Stone (2021), Case Breakers critique. https://www.rollingstone.com/culture/culture-news/zodiac-killer-expert-debunks-identity-theory-1238068
- Newsweek (2025), Baber/Margolis. https://www.newsweek.com/were-zodiac-killer-black-dahlia-murderer-same-man-marvin-margolis-11259702
- The Decipherist, Baber critique. https://thedecipherist.com/api/pdf/why_the_baber_case_is_a_hoax
- The Register (2011), Starliper. https://www.theregister.com/2011/07/25/zodiac_cipher_cracker/
- Praetorian (2026). https://www.praetorian.com/blog/a-possible-solution-to-the-zodiac-killer-z32-cipher/
- Zenodo: 17593525, 19245779, 17561378, 17966491, 18202334, 18335902, 18645227. https://zenodo.org/records/<id>
- Stampher Z32 code. https://github.com/dstampher/zodiac-z32-cipher
- zodiacresearch blog (2025). https://zodiacresearch.blogspot.com/2025/07/canonical-cipher-3-z13-vol1-entropy.html
- Wikipedia, Dorabella Cipher. https://en.wikipedia.org/wiki/Dorabella_Cipher
- Sams, E. (1970). Elgar's Cipher Letter to Dorabella. *Musical Times* 111(1524):151–154. https://www.jstor.org/stable/956733
- Hauer et al. (2021). Experimental Analysis of the Dorabella Cipher with Statistical Language Models. HistoCrypt 2021. https://ecp.ep.liu.se/index.php/histocrypt/article/download/159/115 ; data https://doi.org/10.5281/zenodo.4819086
- Hauer et al. (2021/2025). Dorabella Cipher as Musical Inspiration. https://arxiv.org/abs/2509.17950
- Wase, V. (2023). Dorabella unMASCed. *Cryptologia* 49(1):15–24. https://doi.org/10.1080/01611194.2023.2271466
- Schmeh, K. (2018). Examining the Dorabella Cipher with three lesser-known cryptanalysis methods. HistoCrypt 2018, pp.145–152.
- Schmeh, K. (2017). Top 50 #26: Dorabella. https://scienceblogs.de/klausis-krypto-kolumne/2017/08/03/the-top-50-unsolved-encrypted-messages-26-the-dorabella-cryptogram/
- Schmeh, K. (2018). Two more unsolved cryptograms created by Edward Elgar. https://scienceblogs.de/klausis-krypto-kolumne/2018/07/13/two-more-unsolved-cryptograms-created-by-edward-elgar/
- Schmeh, K. (2021). Is the Dorabella cryptogram a fake? https://scienceblogs.de/klausis-krypto-kolumne/is-the-dorabella-cryptogram-a-fake/
- MacNamara, M. (2013). The Artist of the Unbreakable Code. *Nautilus*. https://nautil.us/the-artist-of-the-unbreakable-code-234588/
- Roberts, T. S. Solving the Dorabella Cipher (archived). https://web.archive.org/web/20130509204122/http://www.cryptologicfoundation.org/content/Educational-Programs/documents/Solving_the_Dorabella_Cipher_v2a.pdf
- Packwood, W. (2020). Elgar as cryptographer – Tuning and Turing. *Musical Opinion* 143:34–37. https://www.proquest.com/docview/2423815327
- Belanger, Z. Botanical solution. https://zbelanger.medium.com/a-botanical-solution-to-the-dorabella-cipher-8058046cd21f ; https://www.dearcipher.space/enigma
- BBC Proms 2007 Dorabella Code (archived). https://web.archive.org/web/20120316162757/http://www.bbc.co.uk/proms/2007/interact/puzzles/dorabellacode.shtml
- Powell, Mrs Richard (Dora Penny) (1937). *Edward Elgar: Memories of a Variation*. Methuen.
- Young, P. M. (ed.) (1965). *Letters to Nimrod: Edward Elgar to August Jaeger 1897–1908*.
- Dunin, E. Unsolved codes. https://elonka.com/UnsolvedCodes.html
