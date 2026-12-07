"""Render README.md and docs/index.html from README.template.md + result files."""
import json, glob, os, re, markdown
R = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..')

NAMES = {
    'mono': 'Simple substitution', 'homo': 'Homophonic substitution',
}
LANG = {'en': 'English', 'fr': 'French', 'de': 'German', 'it': 'Italian', 'es': 'Spanish', 'la': 'Latin'}


def describe(a):
    c = a['cls']
    if c.startswith('rot'): d = f'Simple substitution + rotating orientation key, period {c[3:]}'
    elif c.startswith('nih'): d = f'Nihilist-style: substitution + periodic shift of orientation and arc count, period {c[3:]}'
    else: d = NAMES[c]
    if a.get('pre', 'none') == 'diff': d += ', letter carried by the turn between glyphs (+ arc count)'
    if a.get('pre', 'none') == 'diffa': d += ', letter carried by the turn and the arc change between glyphs'
    d += f" — {LANG[a['lang']]}"
    if a.get('noise', 0): d += f", {round(a['noise'] * 100)}% of letters misspelt"
    if a.get('channel', 0): d += ' (noise-aware solver)'
    if a.get('restarts', 0) >= 20: d += ' (3x search effort)'
    return d


def verdict(power, pexc, pworst):
    if power < 0.5: return 'untestable (power too low)'
    if pworst < 0.01: return '**excluded** (p < 0.01, all variants)'
    if pexc < 0.05 and pworst < 0.05: return '**excluded** (p < 0.05, all variants)'
    if pexc < 0.05: return 'excluded for the reference reading only'
    return 'not excluded'


def grid_table():
    rows = []
    for f in sorted(glob.glob(f'{R}/results/g*.json')):
        if f.endswith('structure.json'): continue
        rows += json.load(open(f))
    seen = {}
    for r in rows: seen[r['job']] = r
    out = ['| hypothesis (cipher class — plaintext language) | power | p (exclusion), reference reading | worst p over 10 readings/transcriptions | real vs doublet shuffles (p) | verdict |',
           '|---|---|---|---|---|---|']
    def key(r):
        a = r['args']; return (a['cls'][:3], int(a['cls'][3:]) if a['cls'][3:].isdigit() else 0, a.get('pre', 'none'), a['lang'] != 'en', a['lang'], a.get('noise', 0), a.get('channel', 0), a.get('restarts', 0))
    for r in sorted(seen.values(), key=key):
        h = r['real']['Hauer_2025|id']; worst = max(v['p_exc'] for v in r['real'].values())
        out.append(f"| {describe(r['args'])} | {r['power99']:.2f} | {h['p_exc']:.3f} | {worst:.3f} | {h['p_det_doublet']:.2f} | {verdict(r['power99'], h['p_exc'], worst)} |")
    return '\n'.join(out), len(seen)


def struct_table():
    s = json.load(open(f'{R}/results/structure.json'))
    lab = {'axis_share': 'same-axis neighbours (Cipher-Atelier)', 'halfturn': 'half-turn neighbours, same arc count (Hauer et al. 2021)',
           'halfturn_any': 'half-turn neighbours, any arc count', 'same_arc_flip': 'share of same-arc neighbour pairs that are half-turns (christophemarc)',
           'wv_cross': 'crossings between W={B,C,F,G} and V={A,D,E,H} (christophemarc posture blocks)', 'best_split': 'fewest crossings over all 35 four-four splits'}
    cols = [('shuffle', 'plain shuffles'), ('eng_random', 'English, random key'), ('eng_notebook', 'English, notebook table'),
            ('cond_halfturn', 'shuffles with the half-turn count fixed'), ('cond_axis', 'shuffles with the same-axis count fixed')]
    out = ['| statistic | observed | ' + ' | '.join(f'{c[1]}: mean (p)' for c in cols) + ' |', '|---' * (2 + len(cols)) + '|']
    for k, l in lab.items():
        o = s['observed']['Hauer_2025'][k]
        cells = []
        for c, _ in cols:
            p = s['p'][c][k]['Hauer_2025']
            ps = '<0.001' if p < 0.001 else f'{p:.3f}'
            cells.append(f"{s['mean'][c][k]:.1f} ({'**' if p < 0.01 else ''}{ps}{'**' if p < 0.01 else ''})" if k != 'same_arc_flip' else f"{s['mean'][c][k]:.2f} ({ps})")
        out.append(f"| {l} | {o if k != 'same_arc_flip' else round(o, 2)} | " + ' | '.join(cells) + ' |')
    return '\n'.join(out)


def unicity_table():
    u = json.load(open(f'{R}/results/unicity.json'))
    out = ['| cipher class | key entropy (bits) | unicity distance (letters) | text available |', '|---|---|---|---|']
    for k, v in u['classes'].items():
        have = 13 if 'Z13' in k and 'Z32' not in k else 32 if 'Z32' in k and 'Z13' not in k else '13 / 32' if 'Z13' in k else 87
        out.append(f"| {k} | {v['H_K_bits']:.0f} | {v['U_en_letters']:.0f} | {have} |")
    return '\n'.join(out)


def zfit_table():
    f = f'{R}/results/zodiac_fit.json'
    if not os.path.exists(f): return '(pending)'
    z = json.load(open(f))
    out = ['| cipher | strict fit (0 slips) | ≤ 1 slip | ≤ 2 slips |', '|---|---|---|---|']
    for c in ['z13', 'z32']:
        r = z[c]['rate_homophonic']
        fmt = lambda x: '< 5e-7' if x == 0 else f'{x:.1e}'
        out.append(f"| {c.upper()} | {fmt(r['0'] if '0' in r else r[0])} | {fmt(r['1'] if '1' in r else r[1])} | {fmt(r['2'] if '2' in r else r[2])} |")
    return '\n'.join(out)


t = open(f'{R}/README.template.md').read()
gt, n = grid_table()
t = t.replace('{{GRID_TABLE}}', gt).replace('{{N_HYP}}', str(n)).replace('{{STRUCT_TABLE}}', struct_table())
t = t.replace('{{UNICITY_TABLE}}', unicity_table()).replace('{{ZFIT_TABLE}}', zfit_table())
open(f'{R}/README.md', 'w').write(t)
h = re.sub(r'\]\(docs/', '](', t)
h = re.sub(r'\]\((?!http|#|checker)([^)]+)\)', lambda m: '](https://github.com/Frostbyrne/short-cipher-ledger/blob/master/' + m.group(1) + ')', h)
body = markdown.markdown(h, extensions=['tables', 'fenced_code'])
html = f'''<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>Short Cipher Ledger: Dorabella, Z13, Z32</title><link rel="stylesheet" href="style.css"></head><body><main>{body}</main></body></html>'''
open(f'{R}/docs/index.html', 'w').write(html)
print('rendered', n, 'hypotheses')
