"""Implements PREREG2.md: A (out-of-sample pairwise prediction, calibration), B1-B3 (robustness),
C1-C2 (mechanism)."""
import os, sys, json, sqlite3, random, math
import numpy as np
from collections import defaultdict, Counter
from scipy.optimize import minimize_scalar
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import cmi

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = f'{HERE}/../results/prereg2.json'
rng = np.random.default_rng(2026)


def load_cords():
    rows, _ = cmi.load()
    c = sqlite3.connect(f'file:{cmi.DB}?mode=ro', uri=True)
    pcords = {p for (p,) in c.execute('select PCORD_ID from primary_cord')}
    info = {cid: (pf, (t or '').strip()) for cid, pf, t in c.execute('select CORD_ID, PENDANT_FROM, TERMINATION from cord')}
    meta = {k: ((p or '').strip().strip('"'), (cb or '').strip()) for k, p, cb in c.execute('select KHIPU_ID, PROVENANCE, CREATED_BY from khipu_main')}
    val = defaultdict(int); places = defaultdict(set)
    for cid, ty, vt in c.execute('select CORD_ID, TYPE_CODE, knot_value_type from knot'):
        try: v = int(vt or 0)
        except ValueError: continue
        val[cid] += v
        if ty == 'S' and v in (10, 100, 1000, 10000): places[cid].add(v)
        elif ty in ('L', 'E') or (ty == 'S' and v == 1): places[cid].add(1)
    lum = {}
    for code, r, g, b in c.execute('select AS_COLOR_CD, R_DEC, G_DEC, B_DEC from ascher_color_dc'):
        try: lum[code.strip()] = 0.299 * float(r) + 0.587 * float(g) + 0.114 * float(b)
        except (TypeError, ValueError): pass
    desc = {k.strip(): (v or '') for k, v in c.execute('select AS_COLOR_CD, COLOR_DESCR from ascher_color_dc')}
    out = []
    for r in rows:
        pf, term = info[r['cord']]
        if not ((pf == r['khipu'] or pf in pcords) and term in ('K', 'U', 'D', 'TT')): continue
        prov, rec = meta[r['khipu']]
        grp = prov if prov and prov.lower() != 'unknown' else 'rec:' + rec
        out.append(dict(r, value=val[r['cord']], v=math.log10(val[r['cord']] + 1), places=places[r['cord']],
                        prov=prov or 'unknown', group=grp, lum=lum.get(r['colour']) if r['colour'] else None))
    return out, desc


# ---------------- A ----------------
def folds_by_group(rows, k=5):
    cnt = Counter(r['group'] for r in rows)
    groups = list(cnt); random.Random(2026).shuffle(groups)
    load = [0] * k; fold = {}
    for g in groups:
        f = min(range(k), key=lambda i: load[i]); fold[g] = f; load[f] += cnt[g]
    return fold


def cord_groups(rows):
    g = defaultdict(list)
    for r in rows:
        if r['colour'] is not None: g[(r['khipu'], r['cluster'])].append(r)
    return {k: v for k, v in g.items() if len(v) >= 2}


def colour_scores(rows):
    res = defaultdict(list)
    for k, lst in cord_groups(rows).items():
        mu = np.mean([r['v'] for r in lst])
        for r in lst: res[r['colour']].append(r['v'] - mu)
    return {c: float(np.mean(x)) if len(x) >= 20 else 0.0 for c, x in res.items()}


def pairs(rows, m):
    """arrays over eligible-by-value pairs within cord groups: group id, i, j indices into a flat list."""
    G = cord_groups(rows)
    flat_m, flat_v, flat_g, flat_k, I, J = [], [], [], [], [], []
    for gi, (key, lst) in enumerate(G.items()):
        base = len(flat_m)
        for r in lst:
            flat_m.append(m.get(r['colour'], 0.0)); flat_v.append(r['value']); flat_g.append(gi); flat_k.append(r['khipu'])
        for a in range(len(lst)):
            for b in range(a + 1, len(lst)):
                if lst[a]['value'] != lst[b]['value']:
                    I.append(base + a); J.append(base + b)
    return (np.array(flat_m), np.array(flat_v), np.array(flat_g), np.array(flat_k), np.array(I, dtype=int), np.array(J, dtype=int))


def score_pairs(M, V, I, J):
    dm = M[I] - M[J]; dv = np.sign(V[I] - V[J]); elig = dm != 0
    correct = (np.sign(dm) == dv) & elig
    return correct, elig, np.abs(dm)


def permute_within(G, M, rng):
    order = np.lexsort((rng.random(len(G)), G)); base = np.lexsort((np.arange(len(G)), G))
    Mp = M.copy(); Mp[base] = M[order]; return Mp


def analysis_A(rows):
    fold = folds_by_group(rows)
    test_parts, train_beta_x, train_beta_y = [], [], []
    for f in range(5):
        tr = [r for r in rows if fold[r['group']] != f]; te = [r for r in rows if fold[r['group']] == f]
        m = colour_scores(tr)
        # calibration pairs on training data
        Mt, Vt, Gt, Kt, It, Jt = pairs(tr, m)
        ct, et, dmt = score_pairs(Mt, Vt, It, Jt)
        train_beta_x.append(dmt[et]); train_beta_y.append(ct[et].astype(float))
        M, V, G, K, I, J = pairs(te, m)
        test_parts.append((M, V, G + 10 ** 6 * f, K, I, J))
    # pool test folds into one index space
    off = 0; Ms, Vs, Gs, Ks, Is, Js = [], [], [], [], [], []
    for M, V, G, K, I, J in test_parts:
        Ms.append(M); Vs.append(V); Gs.append(G); Ks.append(K); Is.append(I + off); Js.append(J + off); off += len(M)
    M, V, G, K, I, J = map(np.concatenate, (Ms, Vs, Gs, Ks, Is, Js))
    correct, elig, dm = score_pairs(M, V, I, J)
    acc = correct.sum() / elig.sum()
    null = []
    for _ in range(2000):
        c2, e2, _ = score_pairs(permute_within(G, M, rng), V, I, J); null.append(c2.sum() / e2.sum())
    null = np.array(null); p = (1 + (null >= acc).sum()) / 2001
    # bootstrap CI over khipus
    kp = K[I]; ks = np.unique(kp[elig])
    cc = {k: 0 for k in ks}; ee = {k: 0 for k in ks}
    for k, cr, el in zip(kp, correct, elig):
        if el: cc[k] += cr; ee[k] += 1
    ksl = list(ks); boots = []
    for _ in range(2000):
        s = rng.choice(len(ksl), len(ksl)); boots.append(sum(cc[ksl[i]] for i in s) / max(1, sum(ee[ksl[i]] for i in s)))
    lo, hi = np.percentile(boots, [2.5, 97.5])
    # calibration
    x = np.concatenate(train_beta_x); y = np.concatenate(train_beta_y)
    nll = lambda b: -np.mean(y * np.log(1 / (1 + np.exp(-b * x)) + 1e-12) + (1 - y) * np.log(1 - 1 / (1 + np.exp(-b * x)) + 1e-12))
    beta = minimize_scalar(nll, bounds=(0, 50), method='bounded').x
    pt = 1 / (1 + np.exp(-beta * dm[elig])); yt = correct[elig].astype(float)
    brier = float(np.mean((pt - yt) ** 2))
    qs = np.quantile(pt, [0, .2, .4, .6, .8, 1]); rel = []
    for a, b in zip(qs[:-1], qs[1:]):
        sel = (pt >= a) & (pt <= b)
        if sel.sum(): rel.append({'pred_mean': float(pt[sel].mean()), 'observed': float(yt[sel].mean()), 'n': int(sel.sum())})
    return {'pairs': int(elig.sum()), 'khipus': int(len(ks)), 'accuracy': float(acc), 'ci95': [float(lo), float(hi)],
            'p': float(p), 'null_mean': float(null.mean()), 'beta': float(beta), 'brier': brier, 'brier_coin': 0.25, 'reliability': rel,
            'n_groups_per_fold': Counter(fold.values())}


# ---------------- B ----------------
def analysis_B(rows):
    res = {}
    S, X, Y, K, nS = cmi.prepare(rows, 'colour', 'C')
    T, Tn, p = cmi.test(S, X, Y, nS, 2000, rng); res['all'] = {'excess_per_cord': (T - Tn) / len(S), 'p': p, 'cords': int(len(S))}
    kh_by_prov = defaultdict(set)
    for r in rows: kh_by_prov[r['prov']].add(r['khipu'])
    big = [pv for pv, ks in kh_by_prov.items() if len(ks) >= 10]
    res['B1'] = {}
    for pv in big:
        sub = [r for r in rows if r['prov'] != pv]
        S, X, Y, K, nS = cmi.prepare(sub, 'colour', 'C')
        T, Tn, p = cmi.test(S, X, Y, nS, 2000, rng)
        res['B1'][pv] = {'khipus_dropped': len(kh_by_prov[pv]), 'excess_per_cord': (T - Tn) / len(S), 'p': p, 'cords': int(len(S))}
        print(f'  B1 without {pv!r} ({len(kh_by_prov[pv])} khipus): excess {(T - Tn) / len(S):.4f}, p = {p:.4f}', flush=True)
    lumv = [r['lum'] for r in rows if r['lum'] is not None]
    qs = np.quantile(lumv, [.2, .4, .6, .8])
    coarse = [dict(r, colour=None if r['lum'] is None else f'L{int(np.searchsorted(qs, r["lum"]))}') for r in rows]
    S, X, Y, K, nS = cmi.prepare(coarse, 'colour', 'C')
    T, Tn, p = cmi.test(S, X, Y, nS, 2000, rng)
    res['B2'] = {'excess_per_cord': (T - Tn) / len(S), 'p': p, 'cords': int(len(S))}
    print(f'  B2 coarse lightness classes: excess {(T - Tn) / len(S):.4f}, p = {p:.4f}', flush=True)
    prev = {'registered colour C': 0.0005, 'registered colour P': 0.0005, 'E4 colour C': 0.0005, 'E4 colour P': 0.0005,
            'E5 colour C': 0.0005, 'E5 colour P': 0.0005}
    allp = dict(prev); allp.update({f'B1 without {k}': v['p'] for k, v in res['B1'].items()}); allp['B2 coarse'] = res['B2']['p']
    items = sorted(allp.items(), key=lambda kv: kv[1]); n = len(items); surv = []; stop = False
    for i, (k, pv) in enumerate(items):
        if not stop and pv <= 0.05 / (n - i): surv.append(k)
        else: stop = True
    res['B3'] = {'tests': n, 'surviving_holm_0.05': len(surv), 'surviving': surv}
    return res


# ---------------- C ----------------
def analysis_C(rows, desc):
    G = cord_groups(rows)
    flat = [r for lst in G.values() for r in lst]
    gid = np.array([i for i, lst in enumerate(G.values()) for _ in lst])
    feats = {'log10 value': np.array([r['v'] for r in flat])}
    for pl, nm in ((1, 'units'), (10, 'tens'), (100, 'hundreds'), (1000, 'thousands')):
        feats[f'has {nm}'] = np.array([float(pl in r['places']) for r in flat])
    lab = np.array([r['colour'] for r in flat])
    cols = [c for c, n in Counter(lab).items() if n >= 100]
    res = {}
    resid = {}
    for f, arr in feats.items():
        mu = np.bincount(gid, weights=arr) / np.bincount(gid); resid[f] = arr - mu[gid]
    nulls = {(c, f): [] for c in cols for f in feats}
    for _ in range(2000):
        lp = permute_within(gid, lab, rng)
        for c in cols:
            sel = lp == c
            for f in feats: nulls[(c, f)].append(resid[f][sel].mean())
    for c in cols:
        sel = lab == c
        res[c] = {'descr': desc.get(c, ''), 'n': int(sel.sum())}
        for f in feats:
            o = float(resid[f][sel].mean()); lo, hi = np.percentile(nulls[(c, f)], [0.5, 99.5])
            res[c][f] = {'resid': o, 'band99': [float(lo), float(hi)], 'outside': bool(o < lo or o > hi)}
    # C2 consistency across khipus: white vs brown-family
    brown = {c for c, d in desc.items() if 'brown' in d.lower()}
    per_k = defaultdict(lambda: [0, 0, []])
    for key, lst in G.items():
        w = [r['v'] for r in lst if r['colour'] == 'W']; b = [r['v'] for r in lst if r['colour'] in brown]
        if w and b:
            pk = per_k[key[0]]; pk[0] += len(w); pk[1] += len(b); pk[2].append(np.mean(w) - np.mean(b))
    signs = [np.sign(np.mean(d)) for k, (nw, nb, d) in per_k.items() if nw >= 5 and nb >= 5 and np.mean(d) != 0]
    pos = int(sum(s > 0 for s in signs)); n = len(signs)
    from scipy.stats import binomtest
    c2 = {'khipus': n, 'white_larger': pos, 'p_sign_test': float(binomtest(pos, n, 0.5).pvalue) if n else None}
    return res, c2


def main():
    rows, desc = load_cords()
    print(f'intact level-1 knotted pendants: {len(rows)}', flush=True)
    out = {}
    out['A'] = analysis_A(rows)
    a = out['A']
    print(f"A: pairs {a['pairs']} from {a['khipus']} held-out khipus; accuracy {a['accuracy']:.4f} (95% CI {a['ci95'][0]:.3f}-{a['ci95'][1]:.3f}), "
          f"null mean {a['null_mean']:.4f}, p = {a['p']:.4f}; Brier {a['brier']:.4f} vs 0.25; reliability {a['reliability']}", flush=True)
    json.dump(out, open(OUT, 'w'), indent=1, default=str)
    out['B'] = analysis_B(rows)
    print(f"B3 Holm: {out['B']['B3']['surviving_holm_0.05']} of {out['B']['B3']['tests']} colour tests survive", flush=True)
    json.dump(out, open(OUT, 'w'), indent=1, default=str)
    out['C1'], out['C2'] = analysis_C(rows, desc)
    print('C2:', out['C2'], flush=True)
    for c, v in sorted(out['C1'].items(), key=lambda kv: kv[1]['log10 value']['resid']):
        print(f"  C1 {c:4s} {v['descr'][:24]:24s} n={v['n']:5d} " + ' '.join(f"{f}:{v[f]['resid']:+.3f}{'*' if v[f]['outside'] else ''}" for f in ['log10 value', 'has units', 'has tens', 'has hundreds', 'has thousands']), flush=True)
    json.dump(out, open(OUT, 'w'), indent=1, default=str)


if __name__ == '__main__':
    main()
