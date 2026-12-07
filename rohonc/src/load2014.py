"""Parse the anonymous 2014 open Rohonc transcription (rev 2.5)."""
import re, collections, sys, os
HERE = os.path.dirname(os.path.abspath(__file__))
def load(path=f'{HERE}/../data/raw_2014/latest.txt', keep_uncertain=True):
    lines = []
    for raw in open(path, encoding='ascii', errors='replace'):
        raw = raw.strip()
        if not raw or raw.startswith(';'): continue
        m = re.match(r'(\d+):\s*([LR])(\d+):\s*(.*)$', raw)
        if not m: continue
        page, side, row, body = int(m.group(1)), m.group(2), int(m.group(3)), m.group(4)
        dmg_start, dmg_end = body.startswith('[?]'), body.endswith('[?]')
        toks = []
        for t in body.replace('[?]', ' ').split():
            if t in ('?', '#'): toks.append(None); continue
            unc = t.endswith('?'); t = t.rstrip('?')
            if unc and not keep_uncertain: toks.append(None); continue
            toks.append(t)
        lines.append({'page': page, 'side': side, 'row': row, 'toks': toks, 'damaged': (dmg_start, dmg_end)})
    return lines
if __name__ == '__main__':
    L = load()
    toks = [t for l in L for t in l['toks']]
    good = [t for t in toks if t]
    c = collections.Counter(good)
    print('pages', len({(l['page'], l['side']) for l in L}), 'lines', len(L), 'tokens', len(toks), 'readable', len(good), 'types', len(c))
    print('top 40:', c.most_common(40))
    print('hapax', sum(1 for v in c.values() if v == 1))
    print('mean line length', len(toks) / len(L))
    print('special tokens', [k for k in c if not re.match(r'^[A-Z0-9]+$', k)][:30])
