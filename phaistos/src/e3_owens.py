"""E3. Matched-null test of Owens' Minoan key (values derived from Owens 2022 in research/prior_art.md),
with power analysis.

Statistic: mean log10 P under a 3-gram Linear A syllable LM of the Disc decoded with the key.
Null: the same values permuted among the same signs (10,000 permutations), which keeps the key's
value inventory and frequencies of use and tests only the assignment. Units are mapped to Linear A
conventions (RJA->ra2, RAI->ra3, TJA->ta2; unknown -> 'other').
Power: held-out Linear A windows of 241 syllables, 'enciphered' with a random sign labelling, then
decoded with the TRUE key in which a fraction (1-f) of signs have their values scrambled among
themselves; the same permutation test is applied. Power(f) = P(p < 0.05).
The LM is trained on the 80% training split of Linear A documents (seeded); a second run uses all
of Linear A for the Disc (the Disc is not in the corpus, so this is not circular for the LM; the key
itself may have been chosen partly to fit Linear A vocabulary, which inflates any apparent fit).
"""
import os, sys, random, json, subprocess
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from disc import signs as disc_signs
from e1_inventory import load_units
from e2_power import build_lm

HERE = os.path.dirname(os.path.abspath(__file__))
OWENS = dict(zip(
    '01 02 03 04 05 06 07 08 09 10 11 12 13 14 15 16 18 19 20 21 22 23 24 25 26 27 28 29 30 31 32 33 34 35 36 37 38 39 40 41 43 44 45'.split(),
    'je i u nwa pu de ti no pe zu twe qe pa ta so ze rju da ne swi zo na e dwa rja wi jo au qi ku ra sa pi te ni rai ka re tu si tja mi di'.split()))
CONV = {'rja': 'ra2', 'rai': 'ra3', 'tja': 'ta2'}
OOV_SHARE = 12 / 43


def load_lm(path):
    with open(path, 'rb') as f:
        A, n = np.fromfile(f, dtype=np.int32, count=2)
        lp = np.fromfile(f, dtype=np.float32)
    return int(A), int(n), lp


def score(ids, A, lp):
    a = np.asarray(ids)
    idx = (a[:-2] * A + a[1:-1]) * A + a[2:]
    return float(lp[idx].mean())


def perm_p(sign_seq, key, vid, other, A, lp, rng, nperm=10000):
    signs = sorted(key)
    vals = [vid.get(CONV.get(key[s], key[s]), other) for s in signs]
    pos = {s: i for i, s in enumerate(signs)}
    seq_idx = np.array([pos.get(s, -1) for s in sign_seq])
    def sc(v):
        v = np.append(np.asarray(v), other)        # index -1 -> other (unvalued signs)
        return score(v[seq_idx], A, lp)
    obs = sc(vals)
    v = np.array(vals); ge = 0
    for _ in range(nperm):
        ge += sc(rng.permutation(v)) >= obs
    return obs, (1 + ge) / (1 + nperm)


def main(seed=5, nplant=int(os.environ.get("NPLANT", 200)), nperm=int(os.environ.get("NPERM", 2000))):
    rng = np.random.default_rng(seed); prng = random.Random(seed)
    docs = load_units('lineara'); prng.shuffle(docs)
    k = int(0.8 * len(docs)); train, held = docs[:k], docs[k:]
    res = {}
    for tag, tdocs in [('train80', train), ('all', docs)]:
        lmp, vid = build_lm('lineara', tdocs, f'e3{tag}')
        A, n, lp = load_lm(lmp); other = len(vid) - 1
        miss = sorted({v for v in OWENS.values() if CONV.get(v, v) not in vid})
        obs, p = perm_p(disc_signs(), OWENS, vid, other, A, lp, rng, nperm=10000)
        res[f'disc_{tag}'] = {'score': obs, 'p': p, 'values_not_in_lm_vocab': miss}
        print(f'Owens key on the Disc, LM={tag}: score {obs:.3f}, permutation p = {p:.4f}; values absent from Linear A LM vocabulary: {miss}')
        if tag != 'train80': continue
        flat = [w for d in held for w in d]
        power = {}
        for f in [1.0, 0.8, 0.6, 0.4, 0.2]:
            hits = 0
            for _ in range(nplant):
                i = prng.randrange(len(flat)); seq = []
                while len(seq) < 241: seq += flat[i % len(flat)]; i += 1
                seq = seq[:241]
                units = sorted(set(seq)); lab = {u: f's{j}' for j, u in enumerate(units)}
                ct = [lab[u] for u in seq]
                key = {lab[u]: u for u in units}
                bad = [s for s in key if prng.random() > f]
                vals = [key[s] for s in bad]; prng.shuffle(vals)
                for s, v in zip(bad, vals): key[s] = v
                # match the Disc test: Owens leaves 12 of 43 values outside the Linear A vocabulary,
                # so the same share of planted signs is mapped to an out-of-vocabulary value
                for s in key:
                    if prng.random() < OOV_SHARE: key[s] = '<oov>'
                _, pp = perm_p(ct, key, vid, other, A, lp, rng, nperm=nperm)
                hits += pp < 0.05
            power[f] = hits / nplant
            print(f'  power at {int(f * 100)}% of signs correct: {power[f]:.2f}', flush=True)
        res['power'] = power
    json.dump(res, open(f'{HERE}/../results/e3_owens.json', 'w'), indent=1)


if __name__ == '__main__':
    main()
