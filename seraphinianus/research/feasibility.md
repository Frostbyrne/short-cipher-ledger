# Codex Seraphinianus script: linguistic or asemic? Feasibility check

Date: 2026-12-07. Method: web search, GitHub API, direct reading of public text files. No page images were downloaded.

## Verdict: PARTIAL (a usable transliteration exists, but it is noisy and incomplete, and the main question has already been tested)

- **A machine-readable whole-book transliteration exists.** Marco Ponzi (2023) ran a neural-network handwriting recogniser over the book. The result covers 303 pages and about 44,800 word tokens of running prose, and it is a public text file on GitHub. That is enough to start statistical work today.
- **Its limits are serious.**
  1. It is OCR output with about an 18% character disagreement rate, not a human transcription.
  2. Its alphabet records pen strokes, not glyphs.
  3. It leaves out every index page, title page, running head, plate title and caption.
  4. It has no licence.
- **The asemic-versus-linguistic question has largely been answered already.** A 2026 word-level study (Wagner/Claude) used this same transliteration and the page scans. It found a real reference apparatus: chapter index entries reappear as section headings. Below that apparatus it found no lexical semantics. A second 2026 project (Furini) uses the Codex as a negative control for Voynich work.
- **What is left for a new project:** a glyph-level re-encoding, a validated hand transcription of a sample, and transcription of the headings and captions that the OCR skipped. Building any of these is manual work.

## 1. Machine-readable transcriptions (Priority 1)

| Resource | Coverage | Format | Licence | Downloadable |
|---|---|---|---|---|
| **Ponzi, `codex_seraphinianus_ocr`** | 303 pages (his p. 6–356), 1,188 text blocks, 7,747 lines, 44,796 tokens, 20,016 types, 359,065 transliteration characters | Plain text; `###PAGE nnn` and `# block-id` headers; ASCII "stroke alphabet" of 34 symbols (`i r g n f e B j E l L O d W S ...`, plus `.` and `?` for uncertainty) | **None stated** (all rights reserved by default) | Yes: `CS_OCR_TRANSLITERATION.txt`, 441,890 bytes, sha256 `a0df6dc7…52c5a6` (I checked it against the pin in Furini's repo) |
| Ponzi ground-truth labels (`CS_DB/gt/words.txt`) | 442 hand-labelled word images (409 distinct labels), expanded about 17-fold by data augmentation into 7,514 lines | Text labels plus zipped word-image crops (36 zips, about 65 MB) | None | Yes. The crops are copyrighted image excerpts; I did not download them |
| Melka & Stanley (2012) | 3 paragraphs, about 200 words, 40 glyph types (reported second-hand by Ponzi) | Inside the paper only | Paywalled journal | No dataset found |
| Fonts | "Serafiniscript" by Reddit user u/Responsible-Class209 (2024); Wagner's traced fonts `CodexSeraphinianus-{Body,Display,Joined}.ttf`; "codex_io" on itch.io (OFL, fan alphabet) | TTF | Mixed; the Wagner fonts are explicitly "research artifact, not licensed product" | Yes. They give a glyph *inventory* only, not a text |
| ConScript / Unicode | None found. Not in the CSUR | – | – | – |
| Zenodo / Kaggle / Hugging Face / theses | None found | – | – | – |
| Reddit r/codexseraphinianus | Ponzi credits a post by u/maimonidies as his inspiration. I found no community transcription corpus | – | – | – |

**What the transliteration is like.** A typical line reads `Xrlrgd DoorrgeiiBid Wogled Wd srrrgffrrgn Wd P`. Wagner (2026) checked it against Ponzi's own training crops and found the following:
- `rrg` is a single descender shape.
- `i`-runs count minims.
- `d j n b` are terminal flourishes.
- `Z/ZZ/ZZZ` are numeral strokes.
- Capitals are word-initial allographs.

So one glyph becomes 2–4 characters. Character-level statistics on the raw file are therefore not comparable with alphabetic texts, but word-level statistics are usable. Furini's audit (E06) measured an exact-match rate on single-word training labels of 73% (284/388) and a positional CER of 18.1%. Furini notes that these are training labels, not independent ground truth, so they are not a validated error rate.

**Copyright.** Luigi Serafini was born on 4 August 1949. He is **alive** as of 2026 (Wikipedia lists him among "Living people"; a June 2025 CBS report covers a dispute over his eviction). The prompt's "died 2024?" is **wrong**. The book stays in copyright until 70 years after his death. Ponzi's file has no licence, and Ponzi is a third party who derived it from a copyrighted work. The safe course is the one both 2026 projects took: reference the upstream commit and do not redistribute it. The only full-page image source anyone uses is the Internet Archive item `codexrotated`, uploaded in 2020 by a user to the "Community Texts" collection with no rights statement. It is publicly fetchable, but nobody has the right to license it. There are **no openly licensed scans**.

## 2. Prior statistical and linguistic analyses (Priority 2)

- **Numerals (Wechsler 1987, Usenet; Derzhanski 2004).** The page numbers use a variant of base 21. Units cycle through 21 glyphs, and higher places are marked with strokes and vees. This is the only "decoded" part of the script. Derzhanski's page (`math.bas.bg/~iad/serafin.html`) is now dead: the URL serves the institute homepage. Wagner links a 2016 Wayback copy, which I could not fetch, so I have not read Derzhanski's further observations myself.
- **Serafini, 11 May 2009, Oxford University Society of Bibliophiles.** He said the script has no meaning, that writing it felt like automatic writing, and that he meant it to evoke a child's sense of a book it cannot yet read. The source chain is Wikipedia, citing Stanley (2010) pp. 8–9. I found no primary record of the talk.
- **Stanley (2010), MSc dissertation, NC State.** Title: *To Read Images Not Words: Computer-Aided Analysis of the Handwriting in the Codex Seraphinianus*. The repository blocked automated access, so I have not verified its contents.
- **Melka & Stanley (2012), *Writing Systems Research* 4(2), doi:10.1080/17586801.2012.683052.** Title: "Performance of Seraphinian in reference to some statistical tests". They hand-transliterated a sample of about 200 words with 40 glyphs. Secondary sources say they concluded the script is "a highly individual form of handwriting" with no credible phonetic content. The abstract is paywalled (403), and **I could not verify their exact statistics.**
- **Ponzi (2023), Medium.** He reports character entropy and conditional entropy "far below any natural language", and says he sees no hidden message. The post blocked fetches (403), so I don't have exact numbers. Wagner argues that these values are mechanically deflated by the stroke alphabet and should not be quoted.
- **Wagner (2026), GitHub `jackson-wxyz/codex-seraphinianus-analysis` and blog post "The Book That Indexes Itself" (28 Aug 2026).** The analysis was written by Claude at Wagner's direction and is not peer-reviewed. Code is MIT-licensed, and the repo has 31 scripts. Findings:
  - **Core statistics on Ponzi's file:** type-token ratio 0.447, hapax share 0.82, Zipf exponent 0.86, Heaps β 0.86, character entropy H1/H2/H3 = 3.75/2.37/2.09. English at the same length gives TTR about 0.09, Zipf about 1.1 and Heaps about 0.6.
  - **Adjacent word reduplication** is 2.24× chance. Natural-language controls range from 0.00× to 0.45×, because natural languages suppress repetition. OCR noise can only lower this figure.
  - **No vocabulary shift at 91 section boundaries:** +4%, p ≈ 0.15. *Origin of Species*, corrupted to 18% CER, still shows a clear shift, so OCR noise does not explain the null.
  - **Index entries match later section headings** by image word-spotting: 37 of 48, order preserved, combined p ≈ 2.5×10⁻⁷. The word shapes are stable and are used as labels.
  - **54 portrait captions get 54 unrelated names.** Name similarity does not track picture similarity: Mantel r = −0.05, p = 0.78.
  - **Interpretation:** a consistent labelling and bookkeeping system sits on top of asemic body text.
- **Furini (2026), GitHub `fabiofurini/voynich-seraphinianus-lab`.** It uses the Codex as a "negative-ish control" for the Voynich manuscript and pins Ponzi's file by hash. Its roadmap lists "an independent, pre-registered transcription sample of the Seraphinianus" as priority 1. This repo is a *potential collaborator or competitor* for exactly that gap.
- **Methodological context.** Raghavendra (arXiv 2608.02999, Aug 2026) and Sproat (2014) show that entropy, Zipf and network statistics detect organisation, not language. Any new project needs controls with known structure but no language, such as SIGIL-style generators, gibberish corpora, and human "fake writing".

## 3. Cost of building a better transcription (Priority 3)

- **Text volume.** The 1981 edition has about 360 pages (the 2021 edition 416). Ponzi found running text on 303 scan pages. From his 359k stroke-characters and the 2–4 strokes-per-glyph ratio, I estimate **about 100–180k glyphs and about 45–55k words**. That adds about 10% for the headings, indexes and captions he skipped. This is an inference, not a count.
- **Glyph inventory.** Melka & Stanley needed 40 glyph types for 200 words. Ponzi uses 34 stroke symbols. The Wagner and Serafiniscript fonts trace a few dozen base shapes plus initial and final allographs. A realistic glyph-level inventory is about 30–60 base signs plus numerals (21 unit glyphs). Segmenting minim runs and ligatures is the hard, subjective part. The handwriting is joined and cursive, like knotted thread.
- **Segmentation.** Lines and word spaces are visually clear. Ponzi's OCR and Wagner's word-spotting both segment words automatically with good reliability. Segmentation *within* words is the problem.
- **Effort.**
  - A validated glyph-level sample of 20 pages (about 3k words) takes about 40–80 hours of manual work.
  - All headings, index entries and captions (about 1–2k words) take about 20–40 hours.
  - A full hand transcription would take many hundreds of hours.
  - A cheaper alternative is to write a deterministic stroke-to-glyph rewrite of Ponzi's file. Wagner has already documented the main mappings. Then validate it on a hand-checked sample.
- **Images.** No openly licensed scans exist. The archive.org `codexrotated` scan (4294×6069 px per page) is fetchable but unlicensed. Owning a physical copy and working from personal photographs is the defensible route. Derived data can be published, but not images or the full text.

## Recommendation

A quick statistical replication is possible now with Ponzi's file. The decisive asemic-versus-linguistic tests have been done, though: Wagner 2026 at word level, Melka & Stanley 2012 on a small hand sample. A project worth doing would need to add one of three things:

1. A glyph-level re-encoding with measured error.
2. Transcription of the reference apparatus the OCR skipped, plus semantic tests on it.
3. A pre-registered comparison against non-linguistic but structured controls.

Coordinate with Furini, who lists (1) as a roadmap item. Keep everything as code plus pinned upstream references, and redistribute nothing from the book.

## What I could not verify

- The exact statistics in Melka & Stanley 2012 (paywalled).
- Ponzi's exact entropy values (Medium returned 403).
- The contents of Stanley's 2010 dissertation (repository blocked bots).
- Derzhanski's 2004 page beyond its base-21 result (the page is dead and the Wayback copy was unreachable).
- The 2009 Oxford remarks, which rest on secondary sources only.
- The Reddit font post and any r/codexseraphinianus transcription threads, which I did not open.
- I found no Zenodo, Kaggle or Hugging Face dataset, but my search was not exhaustive.

## Bibliography

- Ponzi, M. (2023). *codex_seraphinianus_ocr* (data). https://github.com/marcoponzi/codex_seraphinianus_ocr. File: https://raw.githubusercontent.com/marcoponzi/codex_seraphinianus_ocr/6bc7c936462f0b3273511c4162ccfa42c11503b4/CS_OCR_TRANSLITERATION.txt
- Ponzi, M. (2023). "Neural-Network transliteration of the Codex Seraphinianus." https://medium.com/viridisgreen/neural-network-transliteration-of-the-codex-seraphinianus-37430bfa6c3d
- Wagner, J. / Claude (2026). *codex-seraphinianus-analysis*. https://github.com/jackson-wxyz/codex-seraphinianus-analysis ; blog post: https://jacksonw.xyz/Posts/the-book-that-indexes-itself/
- Furini, F. (2026). *Beyond the Signs: voynich-seraphinianus-lab*. https://github.com/fabiofurini/voynich-seraphinianus-lab
- Melka, T. S. & Stanley, J. (2012). "Performance of Seraphinian in reference to some statistical tests." *Writing Systems Research* 4(2). https://doi.org/10.1080/17586801.2012.683052
- Stanley, J. (2010). *To Read Images Not Words: Computer-Aided Analysis of the Handwriting in the Codex Seraphinianus*. MSc, NC State. https://repository.lib.ncsu.edu/items/2f692480-0d8c-49f0-814f-57cbb4fb4fc2
- Derzhanski, I. A. (2004). "Codex Seraphinianus: Some Observations." http://www.math.bas.bg/~iad/serafin.html (dead); https://web.archive.org/web/2016/http://www.math.bas.bg/~iad/serafin.html
- Wechsler, A. C. (1987). rec.arts.books thread. https://groups.google.com/g/rec.arts.books/c/iZjm-ndNW30
- Wikipedia, "Codex Seraphinianus." https://en.wikipedia.org/wiki/Codex_Seraphinianus ; "Luigi Serafini (artist)." https://en.wikipedia.org/wiki/Luigi_Serafini_(artist)
- Internet Archive scan "codexrotated" (unlicensed upload). https://archive.org/details/codexrotated
- Raghavendra, N. (2026). "On the Non-Specificity of Statistical Measures Used in Script Decipherment." arXiv:2608.02999. https://arxiv.org/abs/2608.02999
- Sproat, R. (2014). "A statistical comparison of written language and nonlinguistic symbol systems." *Language* 90(2).
- Lindemann, L. & Bowern, C. (2020). "Character entropy in modern and historical texts." arXiv:2010.14697. https://arxiv.org/abs/2010.14697
- Faucher, K. X. (2016). Codex Seraphinianus as asemic artifact. *Semiotic Review* 2. https://semioticreview.com/sr/index.php/srindex/article/download/22/136/722
- Serafiniscript font (Reddit). https://www.reddit.com/r/codexseraphinianus/comments/1g4qq6b/code_seraphinianus_font/ ; codex_io font: https://ghostglyph.itch.io/codex-io
