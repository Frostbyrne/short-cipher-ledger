"""Robustness + calibration for the script-family exclusion test (see family_sweep.py).

Treatments, applied identically to Rohonc and to every planted rendering:
  raw        as transcribed
  collapse   runs of an identical sign collapsed to one token (neutralises numeral strokes
             such as I I I and any doubling habit; the repeat statistic is then 0 for all)
  nostroke   (Rohonc only) stroke-like signs (candidate numerals) removed before collapsing;
             planted texts get collapse only
Statistics: V, hapax, top10, H2c, rep (rep dropped under collapse/nostroke).
Criterion: a family member fits a statistic if Rohonc's 5k-window mean is within 3 sd of the
member's (sd = max of the two window spreads). A family is EXCLUDED under a treatment if no
member fits all statistics.
Calibration (specificity of the criterion): for each family's closest member, a rendering of a
disjoint stretch of the same language is scored against it as if it were the unknown text; it
should pass, otherwise the criterion is too strict and the exclusion is not trustworthy.
"""
import os, sys, random, itertools, json, re, statistics as st
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from fingerprint import stats, rohonc_stream, bible_text, gutenberg_text, letters, akshara_seq
from family_sweep import render

HERE = os.path.dirname(os.path.abspath(__file__))
STROKES = {'I', 'II', 'III', 'X2'}   # 2014 codes for upright strokes; caveat in README


def collapse(seq):
    out = []
    for t in seq:
        if not out or out[-1] != t: out.append(t)
    return out


def windows(seq, rng, keys, W=5000, n=20):
    res = []
    for _ in range(n):
        i = rng.randrange(max(1, len(seq) - W)); res.append(stats(seq[i:i + W]))
    return {k: (st.mean(r[k] for r in res), st.pstdev(r[k] for r in res)) for k in keys}


def fit(a, b, keys):
    f = {k: abs(a[k][0] - b[k][0]) <= 3 * max(a[k][1], b[k][1], 1e-9) for k in keys}
    return f, sum(f.values())


def run(targets, fams, rng, label):
    out = {}
    for fname, (words, H, B, T) in fams.items():
        half = len(words) // 2
        A, Bw = words[:half], words[half:]
        a0 = rng.randrange(max(1, len(A) - 40000)); A = A[a0:a0 + 40000]
        b0 = rng.randrange(max(1, len(Bw) - 40000)); Bw = Bw[b0:b0 + 40000]
        out[fname] = {}
        for tname, (tseq, keys) in targets.items():
            tw = windows(tseq, rng, keys)
            best = None
            for h, b, t in itertools.product(H, B, T):
                s = render(A, h, b, t, rng)
                if tname != 'raw': s = collapse(s)
                mw = windows(s, rng, keys)
                f, nf = fit(tw, mw, keys)
                z = sum(min(abs(tw[k][0] - mw[k][0]) / max(tw[k][1], mw[k][1], 1e-9), 50) for k in keys)
                if best is None or (nf, -z) > (best['n_fit'], -best['z']):
                    best = {'h': h, 'b': b, 't': t, 'n_fit': nf, 'fits': f, 'z': z, 'model': mw, 'target': tw}
            s2 = render(Bw, best['h'], best['b'], best['t'], rng)
            s1 = render(A, best['h'], best['b'], best['t'], rng)
            if tname != 'raw': s1, s2 = collapse(s1), collapse(s2)
            _, cal = fit(windows(s2, rng, keys), windows(s1, rng, keys), keys)
            best['calibration_pass'] = cal == len(keys)
            best['excluded'] = best['n_fit'] < len(keys)
            out[fname][tname] = best
            print(f"[{label}] {fname:38s} {tname:9s} best h={best['h']} b={best['b']} t={best['t']} matched {best['n_fit']}/{len(keys)} "
                  f"failed={[k for k, v in best['fits'].items() if not v]} calibration_pass={best['calibration_pass']}", flush=True)
    return out


def families():
    hu = [list(w) for w in letters(bible_text('hun') + gutenberg_text([42286, 40088]), 'hu')]
    ro = [list(w) for w in letters(bible_text('ronbl'), 'ro')]
    la = [list(w) for w in letters(bible_text('latVUC'), 'la')]
    hi = [a for a in (akshara_seq(w) for w in re.findall(r'[ऀ-ॿ]+', bible_text('hin2017'))) if a]
    T = [0, 50, 200, 800, 2000]
    return {'Hungarian, alphabetic (Nyiri)': (hu, [1, 2, 4, 8, 16], [0, 20, 100, 300], T),
            'Romanian, alphabetic (Enachiuc)': (ro, [1, 2, 4, 8, 16], [0, 20, 100, 300], T),
            'Latin, alphabetic (Enachiuc variant)': (la, [1, 2, 4, 8, 16], [0, 20, 100, 300], T),
            'Hindi, Brahmi-type abugida (Singh)': (hi, [1, 2, 4], [0], T)}


def main():
    rng = random.Random(1593)
    R = rohonc_stream()
    targets = {'raw': (R, ['V', 'hapax', 'top10', 'H2c', 'rep']),
               'collapse': (collapse(R), ['V', 'hapax', 'top10', 'H2c']),
               'nostroke': (collapse([t for t in R if t not in STROKES]), ['V', 'hapax', 'top10', 'H2c'])}
    out = run(targets, families(), rng, '2014')
    json.dump(out, open(f'{HERE}/../results/robust_sweep_2014.json', 'w'), indent=1)


if __name__ == '__main__':
    main()
