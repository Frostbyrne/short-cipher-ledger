"""Implements PREREG.md: conditional information between cord channels (colour, attachment, knot
direction) and cord value class, within layout strata, with within-stratum permutation nulls and
planted-dependence power."""
import sqlite3, os, sys, json, random
import numpy as np
from collections import Counter, defaultdict

HERE = os.path.dirname(os.path.abspath(__file__))
DB = f'{HERE}/../data/okr/data/khipu.db'
EXCLUDE_KH = {'KH0483', 'KH0473', 'KH0456', 'KH0586', 'KH0362', 'KH0470'} | {f'KH{n:04d}' for n in range(682, 692)}


def load():
    c = sqlite3.connect(f'file:{DB}?mode=ro', uri=True)
    kh = {k: okr for k, okr in c.execute('select KHIPU_ID, OKR_NUM from khipu_main')}
    keep = {k for k, okr in kh.items() if okr not in EXCLUDE_KH}
    cords = {}
    for cid, kid, pf, clu, cord_ord, att in c.execute(
            'select CORD_ID, KHIPU_ID, PENDANT_FROM, CLUSTER_ID, CORD_ORDINAL, ATTACHMENT_TYPE from cord'):
        if kid not in keep: continue
        if pf in kh and pf != kid: continue          # level-1 cord pointing at another khipu
        cords[cid] = {'khipu': kid, 'cluster': clu, 'ord': cord_ord, 'att': (att or '').strip()}
    val = defaultdict(int); dirs = defaultdict(Counter); nk = Counter()
    for cid, vt, d in c.execute('select CORD_ID, knot_value_type, DIRECTION from knot'):
        if cid not in cords: continue               # orphan knots dropped
        nk[cid] += 1
        try: val[cid] += int(vt or 0)
        except ValueError: pass
        if d in ('S', 'Z'): dirs[cid][d] += 1
    col = {}
    for cid, cd in c.execute('select CORD_ID, COLOR_CD_1 from ascher_cord_color order by color_id'):
        if cid in cords and cid not in col and cd and cd.strip(): col[cid] = cd.strip()
    # position within cluster: rank by CORD_ORDINAL among cords of the same cluster
    bycl = defaultdict(list)
    for cid, r in cords.items(): bycl[(r['khipu'], r['cluster'])].append(cid)
    for k, lst in bycl.items():
        lst.sort(key=lambda x: (cords[x]['ord'] is None, cords[x]['ord'] or 0, x))
        for i, cid in enumerate(lst): cords[cid]['pos'] = i + 1
    rows = []
    for cid, r in cords.items():
        if nk[cid] == 0: continue
        v = val[cid]; y = 0 if v < 10 else 1 if v < 100 else 2 if v < 1000 else 3
        d = dirs[cid]
        dmaj = None if not d or d['S'] == d['Z'] else ('S' if d['S'] > d['Z'] else 'Z')
        rows.append({'cord': cid, 'khipu': r['khipu'], 'cluster': r['cluster'], 'pos': r['pos'], 'y': y,
                     'colour': col.get(cid), 'att': r['att'] if r['att'] in ('R', 'V') else None, 'dir': dmaj})
    return rows, len(keep)


def prepare(rows, channel, scheme):
    data = [r for r in rows if r[channel] is not None]
    key = (lambda r: (r['khipu'], r['cluster'])) if scheme == 'C' else (lambda r: (r['khipu'], r['pos']))
    groups = defaultdict(list)
    for r in data: groups[key(r)].append(r)
    S, X, Y, K = [], [], [], []
    sid = 0
    for g, lst in groups.items():
        if len(lst) < 2 or len({r[channel] for r in lst}) < 2 or len({r['y'] for r in lst}) < 2: continue
        xs = {v: i for i, v in enumerate(sorted({r[channel] for r in lst}))}
        for r in lst:
            S.append(sid); X.append(xs[r[channel]]); Y.append(r['y']); K.append(r['khipu'])
        sid += 1
    return np.array(S), np.array(X), np.array(Y), np.array(K), sid


def stat(S, X, Y, nS, nX):
    """sum over strata of n_s * plug-in MI(X;Y) in bits, vectorised."""
    nY = 4
    idx = (S * nX + X) * nY + Y
    j = np.bincount(idx, minlength=nS * nX * nY).reshape(nS, nX, nY).astype(float)
    n = j.sum((1, 2), keepdims=True)
    px = j.sum(2, keepdims=True); py = j.sum(1, keepdims=True)
    with np.errstate(divide='ignore', invalid='ignore'):
        t = j * np.log2(j * n / (px * py))
    return float(np.nansum(t))


def permute_within(S, X, rng):
    order = np.lexsort((rng.random(len(S)), S))     # random order within each stratum
    base = np.lexsort((np.arange(len(S)), S))       # original order within each stratum
    Xp = X.copy(); Xp[base] = X[order]
    return Xp


def test(S, X, Y, nS, nperm, rng):
    nX = int(X.max()) + 1
    T = stat(S, X, Y, nS, nX)
    null = np.array([stat(S, permute_within(S, X, rng), Y, nS, nX) for _ in range(nperm)])
    return T, float(null.mean()), float((1 + (null >= T).sum()) / (1 + nperm))


def plant(S, X, Y, eps, rng):
    """With prob eps per cord, set X from Y via a fixed random map of value classes onto the stratum's X levels."""
    Xp = X.copy()
    for s in np.unique(S):
        m = S == s; lv = np.unique(X[m])
        mp = {y: lv[int(rng.integers(len(lv)))] for y in range(4)}
        sel = np.where(m)[0][rng.random(m.sum()) < eps]
        Xp[sel] = [mp[y] for y in Y[sel]]
    return Xp


def main():
    rng = np.random.default_rng(1532)
    rows, nk = load()
    out = {'n_khipus_kept': nk, 'n_cords_with_knots': len(rows), 'tests': {}}
    print(f'khipus kept {nk}, knotted cords {len(rows)}', flush=True)
    alpha = 0.05 / 6
    for ch in ['colour', 'att', 'dir']:
        for sc in ['C', 'P']:
            S, X, Y, K, nS = prepare(rows, ch, sc)
            if nS == 0: continue
            T, Tn, p = test(S, X, Y, nS, 2000, rng)
            res = {'strata': nS, 'cords': int(len(S)), 'khipus': int(len(set(K))), 'T_bits': T, 'null_mean_bits': Tn,
                   'excess_bits': T - Tn, 'excess_bits_per_cord': (T - Tn) / len(S), 'p': p, 'significant': p < alpha}
            power = {}
            for eps in [0.02, 0.05, 0.1, 0.2]:
                hits = 0
                for _ in range(int(os.environ.get('NPLANT', 50))):
                    _, _, pp = test(S, plant(S, X, Y, eps, rng), Y, nS, int(os.environ.get('NPERM_PLANT', 500)), rng)
                    hits += pp < alpha
                power[eps] = hits / int(os.environ.get('NPLANT', 50))
            res['power'] = power
            mde = [e for e, pw in sorted(power.items()) if pw >= 0.8]
            res['mde'] = mde[0] if mde else None
            out['tests'][f'{ch}|{sc}'] = res
            print(f"{ch:6s} {sc}: strata {nS}, cords {len(S)}, khipus {len(set(K))}; excess {T - Tn:.1f} bits "
                  f"({(T - Tn) / len(S):.4f}/cord); p = {p:.4f} {'*' if p < alpha else ''}; power {power}; MDE {res['mde']}", flush=True)
            json.dump(out, open(f'{HERE}/../results/cmi.json', 'w'), indent=1)


if __name__ == '__main__':
    main()
