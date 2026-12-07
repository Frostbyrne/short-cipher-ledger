"""How cheap is a 'fit' to Z13 / Z32?

For a ciphertext C (Oranchak transcription) a plaintext P of the same length is
  homophonic-consistent if equal symbols carry equal letters, and
  simple-consistent   if, in addition, distinct symbols carry distinct letters.
slips(P) = minimum number of letter positions that must change to make P consistent
(computed exactly for the homophonic case: per symbol class, positions not equal to the
class's majority letter; for the simple case: plus a greedy count of letter collisions).

We report, from 2,000,000 random windows of held-out English letters:
  rate(k) = fraction of windows with slips <= k
and the slip count of each candidate plaintext. A candidate with s slips is unremarkable if
rate(s) * (number of plausible English strings of that length) >> 1.
"""
import random, sys, json, os
from collections import Counter, defaultdict
HERE = os.path.dirname(os.path.abspath(__file__))


def load(name):
    return ''.join(open(f'{HERE}/../data/zodiac/{name}.txt').read().split())


def classes(ct):
    d = defaultdict(list)
    for i, c in enumerate(ct): d[c].append(i)
    return [v for v in d.values() if len(v) > 1], list(d.values())


def slips_homo(p, multi):
    s = 0
    for pos in multi:
        cnt = Counter(p[i] for i in pos)
        s += len(pos) - cnt.most_common(1)[0][1]
    return s


def slips_simple(p, multi, allc):
    s = slips_homo(p, multi)
    # letters used by more than one symbol class (after majority repair)
    owner = Counter(Counter(p[i] for i in pos).most_common(1)[0][0] for pos in allc)
    return s + sum(v - 1 for v in owner.values() if v > 1)


def main(N=2_000_000):
    rng = random.Random(13)
    txt = open(f'{HERE}/../data/lm/en.heldout.txt').read().replace(' ', '').replace('\n', '')
    out = {}
    for name in ['z13', 'z32']:
        ct = load(name); n = len(ct); multi, allc = classes(ct)
        hh, hs = Counter(), Counter()
        for _ in range(N):
            i = rng.randrange(len(txt) - n); p = txt[i:i + n]
            hh[slips_homo(p, multi)] += 1; hs[min(slips_simple(p, multi, allc), 9)] += 1
        cum = lambda h: {k: sum(v for kk, v in h.items() if kk <= k) / N for k in range(0, 6)}
        out[name] = {'n': n, 'distinct': len(allc), 'repeat_classes': multi,
                     'rate_homophonic': cum(hh), 'rate_simple': cum(hs)}
        print(name, 'homophonic', {k: f'{v:.2e}' for k, v in out[name]['rate_homophonic'].items()})
        print(name, 'simple    ', {k: f'{v:.2e}' for k, v in out[name]['rate_simple'].items()})
    cands = {  # post-audit / unaudited proposals that give a full same-length plaintext
        'z32': {'nibzard 2026 dominant reading': 'ORSANFRANCALIFPLEASERUSHTOEDITOR',
                'maddiedreese 2026 (in its own route order)': 'THREEANDTHREEEIGHTHSRADIANSSIXIN',
                'dstampher 2026 primary (DMW 2019 phrase)': 'INTHREEANDTHREEEIGHTHSRADIANSTEN'},
        'z13': {'Nightlightsea 2026': 'AONEKMANYMANY'[:13]},
    }
    for name, cs in cands.items():
        ct = load(name); multi, allc = classes(ct)
        for k, p in cs.items():
            if len(p) != len(ct):
                print(name, k, 'length', len(p), '!=', len(ct)); continue
            out.setdefault('candidates', {})[f'{name}: {k}'] = {
                'plaintext': p, 'slips_homophonic': slips_homo(p, multi), 'slips_simple': slips_simple(p, multi, allc)}
    json.dump(out, open(f'{HERE}/../results/zodiac_fit.json', 'w'), indent=1)
    for k, v in out.get('candidates', {}).items(): print(k, v)


if __name__ == '__main__':
    main(int(sys.argv[1]) if len(sys.argv) > 1 else 2_000_000)
