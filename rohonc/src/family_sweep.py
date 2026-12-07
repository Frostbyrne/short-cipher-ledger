"""Can ANY member of a script-model family reproduce Rohonc's sign statistics?

The script fingerprint (fingerprint.py) compares Rohonc with one rendering per model.
A claimant can always add homophones, ligatures or abbreviations, so here each model is a
family with free parameters, swept on a grid, and every member is scored against Rohonc on
the same 5,000-token windows:

  alphabet family (Nyiri: Hungarian; Enachiuc: Vulgar Latin/Romanian, also tested in Latin):
      h   max homophones per letter        (1, 2, 4, 8, 16)
      b   number of bigram ligature signs  (0, 20, 100, 300)
      t   number of whole-word abbreviation signs for the commonest words (0, 50, 200, 800)
  akshara family (Singh: Brahmi-type abugida, Hindi):
      h   homophones per akshara  (1, 2, 4)
      t   word-abbreviation signs (0, 50, 200, 800)

Per member we draw 20 windows of 5,000 signs and compute V, hapax share, top-10 share,
H2c (conditional entropy) and immediate-repeat rate; Rohonc gets the same 20-window spread.
A member "fits" a statistic if Rohonc's window mean lies inside the member's window range
widened by its own spread (mean +/- 3 sd); a member is a candidate only if it fits ALL five.
Output: results/family_sweep.json and a table of the closest members per hypothesis.
"""
import os, sys, random, itertools, json, statistics as st
from collections import Counter
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from fingerprint import stats, rohonc_stream, bible_text, gutenberg_text, letters, akshara_seq

HERE = os.path.dirname(os.path.abspath(__file__))
KEYS = ['V', 'hapax', 'top10', 'H2c', 'rep']


def render(units_by_word, h, b, t, rng):
    """units_by_word: list of words, each a list of base units (letters or aksharas)."""
    flat_words = [''.join(w) if isinstance(w[0], str) else w for w in units_by_word]
    wc = Counter(tuple(w) for w in units_by_word)
    abbrev = {w for w, _ in wc.most_common(t)} if t else set()
    allu = [u for w in units_by_word for u in w]
    lig = {p for p, _ in Counter(zip(allu, allu[1:])).most_common(b)} if b else set()
    homs = {}
    out = []
    for w in units_by_word:
        tw = tuple(w)
        if tw in abbrev:
            out.append('W:' + '|'.join(w)); continue
        i = 0
        while i < len(w):
            if i + 1 < len(w) and (w[i], w[i + 1]) in lig and rng.random() < 0.6:
                out.append('L:' + w[i] + w[i + 1]); i += 2; continue
            u = w[i]; k = homs.setdefault(u, 1 + rng.randrange(h))
            out.append(f'{u}#{rng.randrange(k)}'); i += 1
    return out


def windows(seq, rng, W=5000, n=20):
    res = []
    for _ in range(n):
        i = rng.randrange(max(1, len(seq) - W)); res.append(stats(seq[i:i + W]))
    return {k: (st.mean(r[k] for r in res), st.pstdev(r[k] for r in res)) for k in KEYS}


def main():
    rng = random.Random(1538)
    R = rohonc_stream()
    rw = windows(R, rng)
    hyps = {}
    hu = [list(w) for w in letters(bible_text('hun') + gutenberg_text([42286, 40088]), 'hu')]
    ro = [list(w) for w in letters(bible_text('ronbl'), 'ro')]
    la = [list(w) for w in letters(bible_text('latVUC'), 'la')]
    import re
    hi_words = []
    for wtxt in re.findall(r'[ऀ-ॿ]+', bible_text('hin2017')):
        a = akshara_seq(wtxt)
        if a: hi_words.append(a)
    hyps['Nyiri: Hungarian, alphabetic'] = (hu, [1, 2, 4, 8, 16], [0, 20, 100, 300], [0, 50, 200, 800])
    hyps['Enachiuc: Romanian, alphabetic'] = (ro, [1, 2, 4, 8, 16], [0, 20, 100, 300], [0, 50, 200, 800])
    hyps['Enachiuc variant: Latin (Vulgate), alphabetic'] = (la, [1, 2, 4, 8, 16], [0, 20, 100, 300], [0, 50, 200, 800])
    hyps['Singh: Hindi, Brahmi-type abugida'] = (hi_words, [1, 2, 4], [0], [0, 50, 200, 800])
    out = {'rohonc': rw, 'hyps': {}}
    for name, (words, H, B, T) in hyps.items():
        st0 = rng.randrange(max(1, len(words) - 40000)); words = words[st0:st0 + 40000]
        rows = []
        for h, b, t in itertools.product(H, B, T):
            seq = render(words, h, b, t, rng)
            mw = windows(seq, rng)
            fits = {k: abs(rw[k][0] - mw[k][0]) <= 3 * max(mw[k][1], rw[k][1], 1e-9) for k in KEYS}
            z = {k: (rw[k][0] - mw[k][0]) / max(mw[k][1], rw[k][1], 1e-9) for k in KEYS}
            rows.append({'h': h, 'b': b, 't': t, 'model': mw, 'fits': fits, 'n_fit': sum(fits.values()),
                         'z': z, 'dist': sum(min(abs(v), 50) for v in z.values())})
        rows.sort(key=lambda r: (-r['n_fit'], r['dist']))
        out['hyps'][name] = rows
        best = rows[0]
        print(f"\n## {name}: {len(rows)} members, max statistics matched = {best['n_fit']}/5, members matching all 5: {sum(r['n_fit'] == 5 for r in rows)}")
        print('| h | ligatures | abbreviations | ' + ' | '.join(f'{k} (Rohonc {rw[k][0]:.3g})' for k in KEYS) + ' | matched |')
        print('|---' * (4 + len(KEYS)) + '|')
        for r in rows[:4]:
            print(f"| {r['h']} | {r['b']} | {r['t']} | " + ' | '.join(f"{r['model'][k][0]:.3g}{'' if r['fits'][k] else ' ✗'}" for k in KEYS) + f" | {r['n_fit']}/5 |")
    json.dump(out, open(f'{HERE}/../results/family_sweep.json', 'w'), indent=1)


if __name__ == '__main__':
    main()
