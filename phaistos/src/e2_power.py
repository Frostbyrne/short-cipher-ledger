"""E2. Unknown-key power at n = 241: could a solver recover a syllabic substitution of the Disc's
length, if we knew the language and had its corpus?

For script L in {linearb, lineara}: documents split 80/20 (seeded). A 3-gram syllable LM is
trained on the 80% (build_lm_gen.py). From the held-out 20%:
  planted : 241-syllable windows of consecutive words, enciphered with a random injective key
            onto Disc-like sign ids, solved by sa_gen (simple substitution, same effort as below)
  null    : doublet-preserving shuffles of each planted ciphertext (same pairs, no language)
  disc    : the Phaistos Disc (241 legible signs, outside-in) and its doublet shuffles
Reports: solver accuracy on planted text (share of syllable tokens decoded correctly), power =
P(planted score > 99th pct of planted-shuffle null), and the Disc's score relative to both.
Exclusion logic as in the Dorabella grid: p_exc = P(planted score <= Disc score).
usage: e2_power.py L N_PLANT RESTARTS ITERS SEED
"""
import os, sys, random, json, subprocess
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'src'))
from shuffles import doublet_shuffle, plain_shuffle
from disc import signs as disc_signs
from e1_inventory import load_units

HERE = os.path.dirname(os.path.abspath(__file__))
N = 241


def build_lm(L, train_docs, tag):
    p = f'{HERE}/../data/units/{L}.{tag}.train.txt'
    with open(p, 'w') as f:
        for d in train_docs: f.write(' '.join(s for w in d for s in w) + '\n')
    types = len({s for d in train_docs for w in d for s in w})
    out = f'{HERE}/../data/units/{L}.{tag}'
    subprocess.run([sys.executable, '-I', f'{HERE}/build_lm_gen.py', p, str(types + 1), '3', out], check=True, capture_output=True)
    vocab = open(out + '.vocab').read().split('\n')[:-1]
    return out + '.bin', {u: i for i, u in enumerate(vocab)}


def relabel(seq):
    m = {}; return [m.setdefault(x, len(m)) for x in seq]


def solve(lm, cts, restarts, iters, seed):
    inp = '\n'.join(' '.join(map(str, c)) for c in cts) + '\n'
    r = subprocess.run([f'{HERE}/sa_gen', lm, '3', 'mono', str(restarts), str(iters), str(seed)],
                       input=inp, capture_output=True, text=True, check=True)
    res = []
    for line in r.stdout.strip('\n').split('\n'):
        sc, pt, key = line.split('\t')
        res.append((float(sc), [int(x) for x in pt.split()]))
    return res


def main():
    L, NP, R, IT, seed = sys.argv[1], int(sys.argv[2]), int(sys.argv[3]), int(sys.argv[4]), int(sys.argv[5])
    NULL = os.environ.get('E2_NULL', 'doublet'); shuf = plain_shuffle if NULL == 'plain' else doublet_shuffle
    rng = random.Random(seed)
    docs = load_units(L); rng.shuffle(docs)
    k = int(0.8 * len(docs)); train, held = docs[:k], docs[k:]
    lm, vid = build_lm(L, train, f's{seed}')
    other = len(vid) - 1
    flat = [w for d in held for w in d]
    planted, truth = [], []
    for _ in range(NP):
        i = rng.randrange(len(flat)); seq = []
        while len(seq) < N: seq += flat[i % len(flat)]; i += 1
        seq = seq[:N]; ids = [vid.get(s, other) for s in seq]
        truth.append(ids); planted.append(relabel(ids))
    ps = solve(lm, planted, R, IT, seed * 11 + 1)
    acc = [sum(a == b for a, b in zip(t, p[1])) / N for t, p in zip(truth, ps)]
    nulls = solve(lm, [relabel(shuf(c, rng)) for c in planted], R, IT, seed * 11 + 2)
    D = relabel(disc_signs())
    dreal = solve(lm, [D] * 4, R, IT, seed * 11 + 3)
    dnull = solve(lm, [relabel(shuf(D, rng)) for _ in range(NP)], R, IT, seed * 11 + 4)
    out = {'script': L, 'n_train_syllables': sum(len(w) for d in train for w in d), 'A': len(vid),
           'planted': [p[0] for p in ps], 'acc': acc, 'null': [x[0] for x in nulls],
           'disc': [x[0] for x in dreal], 'disc_null': [x[0] for x in dnull], 'args': sys.argv[1:]}
    out['null_kind'] = NULL
    json.dump(out, open(f'{HERE}/../results/e2_{L}_s{seed}{"_plain" if NULL == "plain" else ""}.json', 'w'))
    import statistics as st
    thr = sorted(out['null'])[int(.99 * (len(out['null']) - 1))]
    dbest = max(out['disc'])
    print(f"{L} [{NULL} null]: train syllables {out['n_train_syllables']}, A={out['A']}; solver accuracy median {st.median(acc):.2f}; "
          f"power(99%) {sum(x > thr for x in out['planted']) / NP:.2f}; planted median {st.median(out['planted']):.3f}, "
          f"null median {st.median(out['null']):.3f}; Disc best {dbest:.3f}, Disc-shuffle median {st.median(out['disc_null']):.3f}; "
          f"p_det(Disc vs its shuffles) {(1 + sum(x >= st.median(out['disc']) for x in out['disc_null'])) / (1 + NP):.3f}; "
          f"p_exc {(1 + sum(x <= dbest for x in out['planted'])) / (1 + NP):.3f}")


if __name__ == '__main__':
    main()
