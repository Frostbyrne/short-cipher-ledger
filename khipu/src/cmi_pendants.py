"""EXPLORATORY (not pre-registered) E5: cord-level control. Colour and attachment tests restricted to
level-1 pendants (cords hanging from the primary cord: PENDANT_FROM is the khipu id or a primary-cord id),
so subsidiaries, which differ in colour and carry smaller numbers, cannot drive the result. Intact ends only."""
import os, sys, json, sqlite3
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import cmi
HERE = os.path.dirname(os.path.abspath(__file__))
rows, _ = cmi.load()
c = sqlite3.connect(f'file:{cmi.DB}?mode=ro', uri=True)
pcords = {p for (p,) in c.execute('select PCORD_ID from primary_cord')}
info = {cid: (pf, (t or '').strip()) for cid, pf, t in c.execute('select CORD_ID, PENDANT_FROM, TERMINATION from cord')}
sel = [r for r in rows if (info[r['cord']][0] == r['khipu'] or info[r['cord']][0] in pcords) and info[r['cord']][1] in ('K', 'U', 'D', 'TT')]
print(f'level-1 intact knotted pendants: {len(sel)} of {len(rows)}', flush=True)
rng = np.random.default_rng(93); res = {}
for ch in ['colour', 'att']:
    for sc in ['C', 'P']:
        S, X, Y, K, nS = cmi.prepare(sel, ch, sc)
        T, Tn, p = cmi.test(S, X, Y, nS, 2000, rng)
        res[f'{ch}|{sc}'] = {'strata': nS, 'cords': int(len(S)), 'khipus': int(len(set(K))), 'excess_bits_per_cord': (T - Tn) / len(S), 'p': p}
        print(f'E5 pendants {ch} [{sc}]: strata {nS}, cords {len(S)}, khipus {len(set(K))}, excess {(T - Tn) / len(S):.4f} bits/cord, p = {p:.4f}', flush=True)
json.dump(res, open(f'{HERE}/../results/cmi_pendants.json', 'w'), indent=1)
