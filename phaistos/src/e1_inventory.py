"""E1. Script class and sign inventory at the Disc's length.

For each reference corpus, draw 2,000 windows of consecutive words totalling 241 signs
(starting at a random word of a random document, continuing into following documents)
and record: number of sign types, Chao1 estimate, and Chao1 / true inventory of the corpus.
Alphabetic references use letters (English, Latin, from the ledger's held-out corpora).
Outputs results/e1_inventory.json and a table; the Disc's own values are 45 types, Chao1 50.1.
"""
import os, random, json, statistics as st
from collections import Counter
HERE = os.path.dirname(os.path.abspath(__file__))
N = 241


def load_units(name):
    docs = []
    for line in open(f'{HERE}/../data/units/{name}.txt'):
        docs.append([w.split() for w in line.strip().split(' | ') if w.strip()])
    return docs


def windows(docs, rng, k=2000):
    flat = [w for d in docs for w in d]
    out = []
    for _ in range(k):
        i = rng.randrange(len(flat)); seq = []
        while len(seq) < N:
            seq += flat[i % len(flat)]; i += 1
        out.append(seq[:N])
    return out


def letter_windows(lang, rng, k=2000):
    s = open(f'{HERE}/../../data/lm/{lang}.heldout.txt').read().replace(' ', '').replace('\n', '')
    return [list(s[i:i + N]) for i in (rng.randrange(len(s) - N) for _ in range(k))]


def chao1(seq):
    c = Counter(seq); f = Counter(c.values()); f1, f2 = f.get(1, 0), f.get(2, 0)
    return len(c) + (f1 * f1 / (2 * f2) if f2 else f1 * (f1 - 1) / 2)


def main():
    rng = random.Random(1908)
    refs = {}
    for name in ['linearb', 'lineara', 'cypriot']:
        docs = load_units(name)
        true_inv = len({s for d in docs for w in d for s in w})
        refs[f'{name} (syllabary, {true_inv} signs in corpus)'] = (windows(docs, rng), true_inv)
    for lang in ['en', 'la']:
        refs[f'{lang} letters (alphabet, 26)'] = (letter_windows(lang, rng), 26)
    res = {}
    print('| reference | true inventory | types in 241-sign windows: median (5–95%) | P(types ≥ 45) | P(types = 45 ± 3) | Chao1 median | Chao1 / true inventory, median (5–95%) |')
    print('|---|---|---|---|---|---|---|')
    for name, (W, inv) in refs.items():
        t = sorted(len(set(w)) for w in W); c = sorted(chao1(w) for w in W); r = sorted(x / inv for x in c)
        q = lambda xs, p: xs[int(p * (len(xs) - 1))]
        res[name] = {'true_inventory': inv, 'types_median': q(t, .5), 'types_5': q(t, .05), 'types_95': q(t, .95),
                     'p_ge_45': sum(x >= 45 for x in t) / len(t), 'p_45pm3': sum(42 <= x <= 48 for x in t) / len(t),
                     'chao1_median': q(c, .5), 'ratio_median': q(r, .5), 'ratio_5': q(r, .05), 'ratio_95': q(r, .95)}
        v = res[name]
        print(f"| {name} | {inv} | {v['types_median']} ({v['types_5']}–{v['types_95']}) | {v['p_ge_45']:.3f} | {v['p_45pm3']:.3f} | {v['chao1_median']:.1f} | {v['ratio_median']:.2f} ({v['ratio_5']:.2f}–{v['ratio_95']:.2f}) |")
    # calibrated inventory interval for the Disc: Disc Chao1 divided by the syllabaries' ratio quantiles
    syl = [r for n, (W, inv) in refs.items() if 'syllabary' in n for r in (chao1(w) / inv for w in W)]
    syl.sort(); d = 50.06
    lo, mid, hi = d / syl[int(.95 * (len(syl) - 1))], d / syl[len(syl) // 2], d / syl[int(.05 * (len(syl) - 1))]
    res['disc_calibrated_inventory'] = {'chao1': d, 'median': mid, 'interval_90': [lo, hi]}
    print(f'\nDisc: 45 types, Chao1 = {d:.1f}. Calibrated on syllabary windows, total inventory ≈ {mid:.0f} (90% interval {lo:.0f}–{hi:.0f}).')
    json.dump(res, open(f'{HERE}/../results/e1_inventory.json', 'w'), indent=1)


if __name__ == '__main__':
    os.makedirs(f'{HERE}/../results', exist_ok=True)
    main()
