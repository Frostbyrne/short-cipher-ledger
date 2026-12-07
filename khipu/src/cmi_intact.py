"""EXPLORATORY (not pre-registered) E4: damage control. Re-run the colour and attachment tests on cords
with intact ends only (termination K, U, D, TT), because dyed cords may break more often, losing knots and
value (a conservation effect that a colour-value association could reflect)."""
import os, sys, json, sqlite3
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import cmi
HERE = os.path.dirname(os.path.abspath(__file__))
rows, _ = cmi.load()
c = sqlite3.connect(f'file:{cmi.DB}?mode=ro', uri=True)
term = dict(c.execute('select CORD_ID, TERMINATION from cord'))
intact = [r for r in rows if (term.get(r['cord']) or '').strip() in ('K', 'U', 'D', 'TT')]
print(f'cords with knots: {len(rows)}; intact: {len(intact)}', flush=True)
rng = np.random.default_rng(91); res = {}
for ch in ['colour', 'att']:
    for sc in ['C', 'P']:
        S, X, Y, K, nS = cmi.prepare(intact, ch, sc)
        T, Tn, p = cmi.test(S, X, Y, nS, 2000, rng)
        res[f'{ch}|{sc}'] = {'strata': nS, 'cords': int(len(S)), 'khipus': int(len(set(K))), 'excess_bits_per_cord': (T - Tn) / len(S), 'p': p}
        print(f'E4 intact {ch} [{sc}]: strata {nS}, cords {len(S)}, khipus {len(set(K))}, excess {(T - Tn) / len(S):.4f} bits/cord, p = {p:.4f}', flush=True)
json.dump(res, open(f'{HERE}/../results/cmi_intact.json', 'w'), indent=1)
