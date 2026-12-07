"""Merge grid shards and compute, per hypothesis:
  power99   = P(planted score > 99th percentile of doublet null)  (can the test see a real message?)
  p_det_*   = (1 + #null >= real) / (1 + N)       real = median over seeds
  p_exc     = (1 + #planted <= real) / (1 + M)    small => hypothesis excluded
  acc_med   = median letter accuracy of the solver on planted texts
usage: analyze.py results/raw/<tag> > results/<tag>.md   (also writes <tag>.json)
"""
import json, sys, glob, os, statistics as st
from collections import defaultdict

root = sys.argv[1]
by = defaultdict(list)
for f in glob.glob(f'{root}/**/*.json', recursive=True):
    name = os.path.basename(f).rsplit('.s', 1)[0]
    by[name].append(json.load(open(f)))


def pct(xs, q):
    xs = sorted(xs); return xs[min(len(xs) - 1, int(q * len(xs)))]


rows = []
for name, shards in sorted(by.items()):
    np_ = [x for s in shards for x in s['null_plain']]
    nd = [x for s in shards for x in s['null_doublet']]
    pl = [x for s in shards for x in s['planted']]
    ps = [x['score'] for x in pl]
    real = defaultdict(list)
    for s in shards:
        for k, v in s['real'].items():
            real[k] += [r['score'] for r in v]
    thr = pct(nd, 0.99)
    row = {'job': name, 'args': shards[0]['args'], 'n_null': len(nd), 'n_planted': len(pl),
           'power99': sum(x > thr for x in ps) / len(ps),
           'acc_med': st.median(x['acc'] for x in pl),
           'planted_med': st.median(ps), 'null_d_med': st.median(nd), 'null_p_med': st.median(np_),
           'real': {}}
    for k, v in sorted(real.items()):
        m = st.median(v)
        row['real'][k] = {'median': m, 'max': max(v), 'n': len(v),
                          'p_det_plain': (1 + sum(x >= m for x in np_)) / (1 + len(np_)),
                          'p_det_doublet': (1 + sum(x >= m for x in nd)) / (1 + len(nd)),
                          'p_exc': (1 + sum(x <= max(v) for x in ps)) / (1 + len(ps))}
    rows.append(row)

json.dump(rows, open(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'results', os.path.basename(root.rstrip('/')) + '.json'), 'w'), indent=1)
print('| hypothesis | power (99%) | solver acc. | planted med | null(doublet) med | real med | p_det plain | p_det doublet | p_exc (real max vs planted) | worst variant p_exc |')
print('|---|---|---|---|---|---|---|---|---|---|')
for r in rows:
    h = r['real']['Hauer_2025|id']
    worst = max(v['p_exc'] for v in r['real'].values())
    print(f"| {r['job']} | {r['power99']:.2f} | {r['acc_med']:.2f} | {r['planted_med']:.3f} | {r['null_d_med']:.3f} | {h['median']:.3f} | "
          f"{h['p_det_plain']:.3f} | {h['p_det_doublet']:.3f} | {h['p_exc']:.4f} | {worst:.4f} |")
print()
print('Per reading order / transcription (p_det_doublet, p_exc):')
for r in rows:
    print(f"- **{r['job']}**: " + '; '.join(f"{k.replace('|', ' ')} {v['p_det_doublet']:.2f}/{v['p_exc']:.3f}" for k, v in r['real'].items()))
