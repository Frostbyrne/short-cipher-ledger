"""EXPLORATORY: which colours carry larger/smaller numbers than their cord-group mates?
Level-1 intact pendants, strata = cord groups (C). Residual = value class minus stratum mean value class.
For each colour with >= 100 cords: mean residual and a 99% interval from 2,000 within-stratum permutations."""
import os, sys, json, sqlite3
import numpy as np
from collections import defaultdict
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import cmi
HERE = os.path.dirname(os.path.abspath(__file__))
rows, _ = cmi.load()
c = sqlite3.connect(f'file:{cmi.DB}?mode=ro', uri=True)
pcords = {p for (p,) in c.execute('select PCORD_ID from primary_cord')}
info = {cid: (pf, (t or '').strip()) for cid, pf, t in c.execute('select CORD_ID, PENDANT_FROM, TERMINATION from cord')}
desc = {k.strip(): v for k, v in c.execute('select AS_COLOR_CD, COLOR_DESCR from ascher_color_dc')}
sel = [r for r in rows if (info[r['cord']][0] == r['khipu'] or info[r['cord']][0] in pcords) and info[r['cord']][1] in ('K', 'U', 'D', 'TT')]
S, X, Y, K, nS = cmi.prepare(sel, 'colour', 'C')
# recover colour labels per row (prepare re-indexes per stratum), so rebuild labels in the same order
groups = defaultdict(list)
for r in sel:
    if r['colour'] is not None: groups[(r['khipu'], r['cluster'])].append(r)
lab = []
for g, lst in groups.items():
    if len(lst) < 2 or len({r['colour'] for r in lst}) < 2 or len({r['y'] for r in lst}) < 2: continue
    lab += [r['colour'] for r in lst]
lab = np.array(lab); assert len(lab) == len(S)
mean_s = np.bincount(S, weights=Y) / np.bincount(S)
resid = Y - mean_s[S]
rng = np.random.default_rng(5)
cols = [cname for cname in set(lab) if (lab == cname).sum() >= 100]
obs = {cname: float(resid[lab == cname].mean()) for cname in cols}
null = defaultdict(list)
for _ in range(2000):
    order = np.lexsort((rng.random(len(S)), S)); base = np.lexsort((np.arange(len(S)), S))
    lp = lab.copy(); lp[base] = lab[order]
    for cname in cols: null[cname].append(resid[lp == cname].mean())
out = []
for cname in sorted(cols, key=lambda k: obs[k]):
    lo, hi = np.percentile(null[cname], [0.5, 99.5])
    out.append({'colour': cname, 'descr': desc.get(cname, ''), 'n': int((lab == cname).sum()), 'mean_resid': obs[cname], 'null_99': [float(lo), float(hi)],
                'outside': bool(obs[cname] < lo or obs[cname] > hi)})
    print(f"{cname:5s} {desc.get(cname, '')[:22]:22s} n={int((lab == cname).sum()):5d} residual {obs[cname]:+.3f} value classes   null 99% [{lo:+.3f}, {hi:+.3f}] {'<-- outside' if out[-1]['outside'] else ''}")
json.dump(out, open(f'{HERE}/../results/colour_direction.json', 'w'), indent=1)
