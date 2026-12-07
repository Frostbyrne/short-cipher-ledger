"""Pre-registered SECONDARY analysis: per-khipu p-values (same statistic restricted to one khipu) for the
colour tests, with a Benjamini-Hochberg count at q = 0.05, plus how concentrated the excess is."""
import os, sys, json
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import cmi
HERE = os.path.dirname(os.path.abspath(__file__))
rows, _ = cmi.load()
rng = np.random.default_rng(31); out = {}
for ch, sc in [('colour', 'C'), ('colour', 'P'), ('att', 'P')]:
    S, X, Y, K, nS = cmi.prepare(rows, ch, sc)
    res = []
    for k in np.unique(K):
        m = K == k
        s_ids, s = np.unique(S[m], return_inverse=True)
        if len(s_ids) == 0: continue
        T, Tn, p = cmi.test(s, X[m], Y[m], len(s_ids), 1000, rng)
        res.append({'khipu': int(k), 'cords': int(m.sum()), 'excess': T - Tn, 'p': p})
    ps = sorted(r['p'] for r in res); n = len(ps)
    bh = max([i + 1 for i, p in enumerate(ps) if p <= 0.05 * (i + 1) / n], default=0)
    ex = sorted((r['excess'] for r in res), reverse=True); tot = sum(e for e in ex if e > 0)
    top5 = sum(ex[:5]) / tot if tot > 0 else float('nan')
    out[f'{ch}|{sc}'] = {'khipus': n, 'bh_significant': bh, 'share_positive_excess': sum(e > 0 for e in ex) / n,
                         'top5_share_of_positive_excess': top5, 'rows': res}
    print(f'{ch} [{sc}]: {n} khipus; BH-significant at q=0.05: {bh}; khipus with positive excess: {sum(e > 0 for e in ex)} ({sum(e > 0 for e in ex) / n:.0%}); top-5 khipus hold {top5:.0%} of positive excess', flush=True)
json.dump(out, open(f'{HERE}/../results/per_khipu.json', 'w'), indent=1)
