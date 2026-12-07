"""One experiment job = one cipher hypothesis H (cipher class x language) on Dorabella.

For H we produce, all at identical solver effort:
  real     : the Dorabella under every reading order and every transcription variant (K seeds)
  null_p   : plain shuffles of the reference transcription
  null_d   : doublet-preserving shuffles (same adjacent-pair multiset)
  planted  : held-out plaintext of the language, enciphered under H (with optional letter noise)

Two tests per H (see METHODS.md):
  detection : is real better than the nulls?           p_det = P(null >= real)
  exclusion : is real as good as text that really is H? p_exc = P(planted <= real)
A class is EXCLUDED at level a when p_exc < a; the test is only informative if
power = P(planted > null 99th pct) is high.
usage: exp.py --cls mono|homo|rotP --lang en --noise 0.0 --nnull 200 --nplant 200 --seeds 5
              --restarts 8 --iters 150000 --seed 1 --out results/x.json
"""
import argparse, json, random, subprocess, os, sys, time
sys.path.insert(0, os.path.dirname(__file__))
from shuffles import plain_shuffle, doublet_shuffle

HERE = os.path.dirname(os.path.abspath(__file__))
ORIENT = 'ABCDEFGH'
LINES = [29, 31, 27]


def gid(tok):  # geometric id
    return ORIENT.index(tok[0]) * 3 + int(tok[1]) - 1


def load_variants(conc_path):
    c = json.load(open(conc_path))
    T = c['transcriptions']
    v = {}
    for k, t in T.items():
        if '??' in t['tokens']:
            continue
        v[k] = [gid(x) for x in t['tokens']]
    return v


def reorder(seq, how):
    rows, i = [], 0
    for L in LINES:
        rows.append(seq[i:i + L]); i += L
    if how == 'id': return list(seq)
    if how == 'rev': return list(seq[::-1])
    if how == 'linerev': return [x for r in rows for x in r[::-1]]
    if how == 'boustro': return rows[0] + rows[1][::-1] + rows[2]
    if how == 'lines_bottom_up': return rows[2] + rows[1] + rows[0]
    raise ValueError(how)


ORDERS = ['id', 'rev', 'linerev', 'boustro', 'lines_bottom_up']


def plaintexts(lang, n, k, rng, noise, merge=True):
    s = open(f'{HERE}/../data/lm/{lang}.heldout.txt').read().replace(' ', '').replace('\n', '')
    out = []
    for _ in range(k):
        i = rng.randrange(len(s) - n)
        p = list(s[i:i + n])
        if merge:  # Elgar's notebook table has 24 cells: I/J and U/V share
            p = ['I' if c == 'J' else 'U' if c == 'V' else c for c in p]
        for j in range(n):
            if rng.random() < noise:
                p[j] = chr(65 + rng.randrange(26))
                if merge: p[j] = 'I' if p[j] == 'J' else 'U' if p[j] == 'V' else p[j]
        out.append(''.join(p))
    return out


def encipher(pt, cls, rng):
    letters = sorted(set('ABCDEFGHIJKLMNOPQRSTUVWXYZ') - set('JV'))
    syms = list(range(24)); rng.shuffle(syms)
    if cls == 'mono' or cls.startswith('rot') or cls.startswith('nih'):
        key = dict(zip(letters, syms))
        ct = [key[c] for c in pt]
        if cls.startswith('rot'):
            P = int(cls[3:]); sh = [rng.randrange(8) for _ in range(P)]
            ct = [(((g // 3) + sh[i % P]) % 8) * 3 + g % 3 for i, g in enumerate(ct)]
        if cls.startswith('nih'):
            P = int(cls[3:]); so = [rng.randrange(8) for _ in range(P)]; sa = [rng.randrange(3) for _ in range(P)]
            ct = [(((g // 3) + so[i % P]) % 8) * 3 + (g % 3 + sa[i % P]) % 3 for i, g in enumerate(ct)]
        return ct
    if cls == 'homo':
        used = sorted(set(pt), key=lambda c: -pt.count(c))
        if len(used) > 24: used = used[:24]
        homs = {c: [syms[i]] for i, c in enumerate(used)}
        rest = syms[len(used):]
        for i, s in enumerate(rest):  # extra symbols go to most frequent letters
            homs[used[i % max(1, min(6, len(used)))]].append(s)
        return [rng.choice(homs[c]) if c in homs else rng.choice(syms) for c in pt]
    raise ValueError(cls)


CHANNEL = 0.0


def solve(cts, lang, cls, restarts, iters, seed, order=5):
    lm = f'{HERE}/../data/lm/{lang}.{order}.bin'
    mode = cls
    inp = '\n'.join(' '.join(map(str, c)) for c in cts) + '\n'
    r = subprocess.run([f'{HERE}/sa', lm, str(order), mode, str(restarts), str(iters), str(seed), str(CHANNEL)],
                       input=inp, capture_output=True, text=True, check=True)
    res = []
    for line in r.stdout.strip('\n').split('\n'):
        sc, pt, key = line.split('\t')
        res.append({'score': float(sc), 'pt': pt, 'key': key})
    return res


def pre(seq, how):
    """symbol-level preprocessing applied to real cipher and to nulls (hypothesis: the letter is
    carried by the change between glyphs). diff: (turn of orientation, arcs); diffa: (turn, arc change)."""
    if how == 'none': return list(seq)
    out = []
    for x, y in zip(seq, seq[1:]):
        t = (y // 3 - x // 3) % 8
        aa = y % 3 if how == 'diff' else (y % 3 - x % 3) % 3
        out.append(t * 3 + aa)
    return out


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--cls', default='mono'); ap.add_argument('--lang', default='en')
    ap.add_argument('--noise', type=float, default=0.0)
    ap.add_argument('--nnull', type=int, default=200); ap.add_argument('--nplant', type=int, default=200)
    ap.add_argument('--seeds', type=int, default=5)
    ap.add_argument('--restarts', type=int, default=8); ap.add_argument('--iters', type=int, default=150000)
    ap.add_argument('--pre', default='none'); ap.add_argument('--channel', type=float, default=0.0); ap.add_argument('--seed', type=int, default=1); ap.add_argument('--out', required=True)
    ap.add_argument('--conc', default=f'{HERE}/../data/dorabella/concordance.json')
    a = ap.parse_args()
    global CHANNEL; CHANNEL = a.channel
    rng = random.Random(a.seed)
    V = load_variants(a.conc); ref = V['Hauer_2025']
    t0 = time.time()
    real = {}
    for o in ORDERS:
        cts = [pre(reorder(ref, o), a.pre)] * a.seeds
        real[f'Hauer_2025|{o}'] = solve(cts, a.lang, a.cls, a.restarts, a.iters, a.seed * 7919 + 1)
    for k, v in V.items():
        if k != 'Hauer_2025':
            real[f'{k}|id'] = solve([pre(v, a.pre)] * a.seeds, a.lang, a.cls, a.restarts, a.iters, a.seed * 7919 + 2)
    null_p = solve([pre(plain_shuffle(ref, rng), a.pre) for _ in range(a.nnull)], a.lang, a.cls, a.restarts, a.iters, a.seed * 7919 + 3)
    null_d = solve([pre(doublet_shuffle(ref, rng), a.pre) for _ in range(a.nnull)], a.lang, a.cls, a.restarts, a.iters, a.seed * 7919 + 4)
    pts = plaintexts(a.lang, len(ref) - (a.pre != 'none'), a.nplant, rng, a.noise)
    planted = solve([encipher(p, a.cls, rng) for p in pts], a.lang, a.cls, a.restarts, a.iters, a.seed * 7919 + 5)
    for p, r in zip(pts, planted):
        r['true'] = p
        r['acc'] = sum(x == y for x, y in zip(p, r['pt'])) / len(p)
    out = {'args': vars(a), 'secs': time.time() - t0, 'real': real,
           'null_plain': [r['score'] for r in null_p], 'null_doublet': [r['score'] for r in null_d],
           'planted': [{'score': r['score'], 'acc': r['acc']} for r in planted],
           'examples': {'planted': planted[:3], 'null_plain': null_p[:2]}}
    os.makedirs(os.path.dirname(os.path.abspath(a.out)), exist_ok=True)
    json.dump(out, open(a.out, 'w'))
    print(a.out, f'{time.time() - t0:.0f}s')


if __name__ == '__main__':
    main()
