"""Load Kiraly & Tokai's transcription (rechnitzer-kodex.hu API cache in data/kt/pages/).

Not redistributed: data/kt/ is gitignored; src/fetch_kt.sh re-fetches politely (>=2 s/request).
Main-text blocks only. Editorial markup (the sign table's 'nontext' code points, plus the
U+F000-U+F8FF editorial range) is stripped. Tokens are single PUA glyphs; words are K&T's own
segmentation. drop_numerals removes every word that the K&T dictionary tags as a numeral.
"""
import json, os, glob, re
HERE = os.path.dirname(os.path.abspath(__file__))
D = f'{HERE}/../data/kt'


def nontext_codepoints():
    c = json.load(open(f'{D}/chartable.json'))
    nt = set()
    def walk(x):
        if isinstance(x, dict):
            if x.get('nontext') == '1':
                for k in ('v1_4', 'k_v5', 'v2_0', 'k_v6'):
                    v = x.get(k)
                    if v and re.fullmatch(r'[0-9A-Fa-f]{4}', v): nt.add(chr(int(v, 16)))
            for v in x.values(): walk(v)
        elif isinstance(x, list):
            for v in x: walk(v)
    walk(c)
    return nt


def numeral_words(path=None):
    path = path or f'{D}/dict_en.json'
    if not os.path.exists(path): return set()
    out = set()
    for e in json.load(open(path)):
        parts = e.get('entry', [])
        if any(p.get('style') == 'meta' and 'numeral' in p.get('text', '') for p in parts):
            if e.get('code'): out.add(e['code'])
            for p in parts:
                if p.get('style') == 'rohonc' and p.get('text', '').strip(): out.add(p['text'].strip())
    return out


def is_glyph(ch):
    o = ord(ch)
    return 0xE000 <= o <= 0xEFFF


def load(drop_numerals=False):
    order = json.load(open(f'{D}/pagelist.json'))
    nt = nontext_codepoints(); nums = numeral_words() if drop_numerals else set()
    lines = []
    for folio in order:
        p = f'{D}/pages/{folio}.json'
        if not os.path.exists(p): continue
        for blk in json.load(open(p)):
            if blk.get('blocktype') != 'main': continue
            for row in blk.get('rows', []):
                words = []
                for w in row.get('text', '').split():
                    g = ''.join(ch for ch in w if is_glyph(ch) and ch not in nt)
                    if not g or g in nums: continue
                    words.append(g)
                lines.append({'folio': folio, 'row': row.get('rownumber'), 'words': words})
    return lines


def stream(drop_numerals=False):
    return [ch for l in load(drop_numerals) for w in l['words'] for ch in w]


if __name__ == '__main__':
    from collections import Counter
    L = load(); s = [ch for l in L for w in l['words'] for ch in w]
    c = Counter(s)
    print('folios', len({l['folio'] for l in L}), 'lines', len(L), 'words', sum(len(l['words']) for l in L),
          'glyphs', len(s), 'types', len(c), 'hapax', sum(v == 1 for v in c.values()))
    print('numeral words in dictionary:', len(numeral_words()), '| glyphs after dropping numeral words:', len(stream(True)))
