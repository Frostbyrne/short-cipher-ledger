"""Independent replication of published 'positive structure' findings for Dorabella.

S1 halfturn      : # adjacent pairs with same arc count and orientation differing by 180 deg
                   (Hauer et al. 2021: 13 observed vs ~3.6 expected; cjager13 2026 p=0.001)
S1b halfturn_any : # adjacent pairs with orientation differing by 180 deg (any arcs)
S2 wv_cross      : # adjacent pairs crossing W={B,C,F,G} / V={A,D,E,H}
                   (christophemarc 2026: 18 of 86, Z=-4.76, 0/1000 English ciphers)
S2b best_split   : min crossings over all 35 balanced 4|4 orientation splits (post-hoc choice)
S3 same_arc_flip : among adjacent pairs with equal arc count, fraction that are 180-deg flips
                   (christophemarc: 13/27)

Reference distributions (all with 87 glyphs):
  shuffle      plain shuffles of the cipher
  eng_random   held-out English, simple substitution with uniformly random key into the 24 glyphs
  eng_notebook held-out English under the conventional notebook table (triples ABC..XYZ ->
               orientations A..H, arcs 1-3 by position in triple; I=J, U=V)
  cond_axis    shuffles keeping the number of same-axis neighbour pairs (Cipher-Atelier's habit)
  cond_halfturn  for S2/S2b: shuffles constrained to keep the S1b count (MCMC swaps), i.e.
               "is W/V stickiness more than the half-turn habit already implies?"
Writes results/structure.json and prints a table.
"""
import json, random, itertools, os, sys
sys.path.insert(0, os.path.dirname(__file__))
from exp import load_variants, plaintexts

HERE = os.path.dirname(os.path.abspath(__file__))
W = {1, 2, 5, 6}  # B C F G as orientation indices
SPLITS = [set(c) for c in itertools.combinations(range(8), 4) if 0 in c]  # 35


def o(g): return g // 3
def a(g): return g % 3


def stats(seq):
    pr = list(zip(seq, seq[1:]))
    ht = sum(a(x) == a(y) and (o(x) - o(y)) % 8 == 4 for x, y in pr)
    hta = sum((o(x) - o(y)) % 8 == 4 for x, y in pr)
    same = [(x, y) for x, y in pr if a(x) == a(y) and x != y]
    flip = sum((o(x) - o(y)) % 8 == 4 for x, y in same) / max(1, len(same))
    wv = sum((o(x) in W) != (o(y) in W) for x, y in pr)
    best = min(sum((o(x) in S) != (o(y) in S) for x, y in pr) for S in SPLITS)
    axis = sum((o(x) - o(y)) % 4 == 0 for x, y in pr)
    return {'axis_share': axis, 'halfturn': ht, 'halfturn_any': hta, 'same_arc_flip': flip, 'wv_cross': wv, 'best_split': best}


def notebook_key():
    trip = ['ABC', 'DEF', 'GHI', 'KLM', 'NOP', 'QRS', 'TUW', 'XYZ']
    k = {}
    for oi, t in enumerate(trip):
        for ai, ch in enumerate(t):
            k[ch] = oi * 3 + ai
    k['J'] = k['I']; k['V'] = k['U']
    return k


def cond_shuffle(seq, target, rng, sweeps=4000, kind='half'):
    """random permutation of seq with the chosen neighbour statistic == target, via swap MCMC
    (incremental: a swap changes at most 4 neighbour pairs)"""
    s = list(seq); rng.shuffle(s); n = len(s)
    m, r = (8, 4) if kind == 'half' else (4, 0)
    f = lambda x, y: ((x // 3 - y // 3) % m == r)
    cur = sum(f(x, y) for x, y in zip(s, s[1:]))
    def local(i, j):
        idx = {k for k in (i - 1, i, j - 1, j) if 0 <= k < n - 1}
        return sum(f(s[k], s[k + 1]) for k in idx)
    def step(accept):
        nonlocal cur
        i, j = rng.randrange(n), rng.randrange(n)
        if i == j or s[i] == s[j]: return
        before = local(i, j); s[i], s[j] = s[j], s[i]; new = cur - before + local(i, j)
        if accept(new): cur = new
        else: s[i], s[j] = s[j], s[i]
    for _ in range(sweeps):
        step(lambda new: abs(new - target) <= abs(cur - target))
    for _ in range(sweeps):
        step(lambda new: new == target)
    return s if cur == target else None


def main(N=2000):
    rng = random.Random(2026)
    V = load_variants(f'{HERE}/../data/dorabella/concordance.json')
    ref = V['Hauer_2025']
    obs = {k: stats(v) for k, v in V.items()}
    letters = sorted(set('ABCDEFGHIJKLMNOPQRSTUVWXYZ') - set('JV'))
    nb = notebook_key()
    dist = {'shuffle': [], 'eng_random': [], 'eng_notebook': [], 'cond_halfturn': [], 'cond_axis': []}
    for pt in plaintexts('en', 87, N, rng, 0.0):
        syms = list(range(24)); rng.shuffle(syms); key = dict(zip(letters, syms))
        dist['eng_random'].append(stats([key[c] for c in pt]))
        dist['eng_notebook'].append(stats([nb[c] for c in pt]))
    for _ in range(N):
        dist['shuffle'].append(stats(rng.sample(ref, len(ref))))
    tgt = obs['Hauer_2025']['halfturn_any']
    while len(dist['cond_halfturn']) < N:
        s = cond_shuffle(ref, tgt, rng)
        if s: dist['cond_halfturn'].append(stats(s))
    tga = obs['Hauer_2025']['axis_share']
    while len(dist['cond_axis']) < N:
        s = cond_shuffle(ref, tga, rng, kind='axis')
        if s: dist['cond_axis'].append(stats(s))
    # one-sided p: halfturn/flip high is anomalous; crossings low is anomalous
    hi = {'axis_share', 'halfturn', 'halfturn_any', 'same_arc_flip'}
    res = {'observed': obs, 'p': {}, 'mean': {}}
    for dn, D in dist.items():
        res['p'][dn] = {}; res['mean'][dn] = {}
        for stt in obs['Hauer_2025']:
            xs = [d[stt] for d in D]
            res['mean'][dn][stt] = sum(xs) / len(xs)
            res['p'][dn][stt] = {}
            for vk, ov in obs.items():
                v = ov[stt]
                c = sum(x >= v for x in xs) if stt in hi else sum(x <= v for x in xs)
                res['p'][dn][stt][vk] = (1 + c) / (1 + len(xs))
    json.dump(res, open(f'{HERE}/../results/structure.json', 'w'), indent=1)
    st = list(obs['Hauer_2025'])
    print('| statistic | observed (Hauer) | ' + ' | '.join(f'{d}: mean / p' for d in dist) + ' | p range over transcriptions (eng_random) |')
    print('|---' * (3 + len(dist)) + '|')
    for s in st:
        cells = [f"{res['mean'][d][s]:.2f} / {res['p'][d][s]['Hauer_2025']:.4f}" for d in dist]
        pr = res['p']['eng_random'][s].values()
        print(f"| {s} | {obs['Hauer_2025'][s]:.3g} | " + ' | '.join(cells) + f" | {min(pr):.4f}-{max(pr):.4f} |")


if __name__ == '__main__':
    main(int(sys.argv[1]) if len(sys.argv) > 1 else 2000)
