# Zodiac cipher texts (Z13, Z32, Z408, Z340)

Plain-text copies of the four Zodiac ciphertexts and the two accepted plaintexts.
Every symbol is one ASCII character in **David Oranchak's transcription scheme**,
the one used by his zodiackillerciphers.com webtoy, his Cipher Explorer and the
AZdecrypt cipher files. In that scheme, upper case is a letter as written and lower
case is a mirrored letter. The exceptions are `z` (crosshair) and `t` (upside-down T).
`0` is Z13's circled glyph, `[` is the hooked upside-down T, `?` is the omega,
`|` is the plain bar, `8` is the filled triangle and `9` is the open triangle.
Rows are one per line, as written on the original sheets.

## Files

| file | content |
|---|---|
| `z13.txt` | Z13, 13 symbols, 8 distinct: `AENz0K0M0[NAM` (isomorph `abcdefegehcag`) |
| `z32.txt` | Z32, 2 rows (17 + 15), 32 symbols, 29 distinct. Repeats at 0-based positions 0=25 (`C`), 1=31 (`9`), 5=13 (`O`) |
| `z408.txt` | Z408 ciphertext, 24 rows x 17, 54 distinct symbols |
| `z408_plaintext.txt` | Z408 plaintext, aligned 1:1 with `z408.txt`, as the Hardens' worksheet reads it. Zodiac's misspellings are kept. The last 18 letters (positions 390-407) are the unexplained tail |
| `z408_plaintext_key_decoded.txt` | `z408.txt` decoded with the majority key. It differs from `z408_plaintext.txt` at 8 positions, Zodiac's encoding slips |
| `z340.txt` | Z340 ciphertext in written order, 20 rows x 17, 63 distinct symbols |
| `z340_plaintext.txt` | Z340 plaintext in **reading order**, letters only, exactly as enciphered (key decoding, so Zodiac's 8 encoding errors and his spelling are kept). Wrapped at 17 for readability only; it is NOT aligned with the grid |
| `z340_plaintext_corrected.txt` | Same, with the 8 encoding errors corrected as on Oranchak's "Solution to the 340" wiki page |
| `z340_plaintext_aligned.txt` | Plaintext letter under each ciphertext cell in written order. It IS aligned 1:1 with `z340.txt` |
| `z340_read_order.txt` | 340 0-based indices: `plaintext[k]` decrypts `z340[read_order[k]]`. Sections: rows 0-8 and 9-17 use the (1,2)-decimation, rows 18-19 are read straight, and the LIFEIS segment is untransposed (arXiv:2403.17350) |
| `variants/` | Alternative transcriptions run by winchxyz: `z13.circles_distinct` (`AENz0K{M}[NAM`), `z13.crosshair_null`, `z13.bracket_is_perp`, `z13.reversed`, `z32.triangles_merged`, `z32.bar_is_serif_I`, `z32.t2_is_perp`, `z32.bar_I_and_t2_perp`, `z32.tau_distinct`, plus both canonicals |

## Provenance

- **Immediate source:** `data/ciphers/{z13,z32,z408,z340}.json` and
  `data/ciphers/variants/*.txt` in https://github.com/winchxyz/zodiac-z13-z32
  (commit 283893b, 2026-10-07), extracted by script on 2026-12-06. The rows, the
  plaintext fields and the read order are copied unchanged.
- **winchxyz certification:** they checked each Z13 and Z32 glyph by eye against
  magnified scans: four images for Z13 (the best is a binarized 640x829 Commons
  scan) and three independent images for Z32, including the SFPD photo. They say
  no published source disagrees on Z13's symbols or their order.
- **Z408 and Z340 base transcriptions:** Oranchak,
  https://github.com/doranchak/zodiac-cipher-key-visualizer (`z408.txt`,
  `z340.txt`), cross-checked against the AZdecrypt cipher files.
- **Z408 plaintext:** Donald and Bettye Harden (1969), aligned as in Oranchak's
  annotated solution.
- **Z340 plaintext, read order and the 8 encoding errors:** Oranchak, Blake and
  Van Eycke (solved December 2020), arXiv:2403.17350.
- **Checks run on extraction (2026-12-06):**
  - Lengths and distinct counts are 13/8, 32/29, 408/54 and 340/63.
  - The Z340 key applied in `read_order` reproduces `z340_plaintext.txt` exactly (0 mismatches).
  - The Z408 key reproduces `z408_plaintext_key_decoded.txt` exactly.
  - Z340 is identical, character for character, to the independent copy in
    https://github.com/nibzard/zodiac (`data/z340.raw`, which came from Oranchak's
    wiki through the Wayback Machine).
  - Z408 differs from nibzard's copy at one position, 105 (0-based). There winchxyz
    uses `!` and the older file has `I`. This is a known transcription choice
    (Oranchak's annotated key, note 20). The repeat pattern changes at that one
    position only.
- **Other transcriptions are not compatible.** nibzard's older wiki files write
  Z13 as `AENz8K8M8tNAM`: the circle is `8` and `[` is `t`. That clashes with Z32's
  filled triangle `8` and with Z340's `t`. Do not mix transcription files across
  schemes when testing cross-cipher key reuse. The zkdecrypto files in
  doranchak/zodiac-killer-ciphers (`tools/zkd-lite/cipher/13.zodiac.mynameis.txt`,
  `32.zodiac.button.txt`) use a different, non-ASCII byte scheme.

## License and credit

- The transcription convention and the base transcriptions are David Oranchak's
  work. Credit him when you use these files.
- winchxyz releases its code under MIT. Its report, notes, documentation and
  result tables are CC BY 4.0 (Copyright (c) 2026 winchxyz), and the cipher files
  follow Oranchak's convention (see their NOTICE.md). Treat these copies as
  CC BY 4.0 with attribution to winchxyz and to Oranchak.
- The ciphertexts and plaintexts record public 1969-1970 documents. Credit the
  plaintexts to the Hardens (Z408) and to Oranchak, Blake and Van Eycke (Z340).
- doranchak/zodiac-killer-ciphers has no top-level license file, so nothing was
  copied from it.
- No scans or images are included.
