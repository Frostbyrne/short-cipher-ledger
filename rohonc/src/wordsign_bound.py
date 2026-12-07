"""Lower bound on the number of whole-word signs a reading of the Rohonc Codex needs.

For each language (alphabetic rendering, 1 sign per letter, no homophones or ligatures, which
were never favoured in the sweep) we vary t = number of the commonest words written with their
own single sign, on a fine grid, and record which t values match Rohonc on V, hapax and top10
(the inventory statistics; H2c is reported but not required, since it barely varies with t).
Matching uses the same 3-sd window criterion as robust_sweep.py and repeats each t with 5
random seeds; t is 'compatible' if at least 3 of the 5 seeds match.
Rohonc is taken in the 'collapse' treatment (numeral stroke runs neutralised), for both the
2014 open transcription and Kiraly & Tokai's.
"""
import os, sys, random, json
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from robust_sweep import families, collapse, windows, fit
from family_sweep import render
from fingerprint import rohonc_stream
from loadkt import stream

HERE = os.path.dirname(os.path.abspath(__file__))
KEYS = ['V', 'hapax', 'top10']
GRID = [0, 25, 50, 100, 150, 200, 300, 400, 600, 800, 1200, 1600, 2400, 3200]


def main():
    fam = families()
    out = {}
    for tname, seq in {'2014': collapse(rohonc_stream()), 'K&T': collapse(stream(drop_numerals=True))}.items():
        rng = random.Random(7)
        tw = windows(seq, rng, KEYS + ['H2c'])
        out[tname] = {'rohonc': tw, 'langs': {}}
        for fname, (words, *_rest) in fam.items():
            if 'Hindi' in fname: continue
            rows = []
            for t in GRID:
                ok = 0
                for s in range(5):
                    r2 = random.Random(1000 * t + s)
                    st0 = r2.randrange(max(1, len(words) - 40000))
                    m = windows(collapse(render(words[st0:st0 + 40000], 1, 0, t, r2)), r2, KEYS + ['H2c'])
                    ok += fit(tw, m, KEYS)[1] == len(KEYS)
                rows.append({'t': t, 'seeds_matching': ok, 'compatible': ok >= 3})
                print(f'[{tname}] {fname:38s} t={t:5d} matches {ok}/5', flush=True)
            comp = [r['t'] for r in rows if r['compatible']]
            out[tname]['langs'][fname] = {'rows': rows, 'min_t': min(comp) if comp else None, 'max_t': max(comp) if comp else None}
    json.dump(out, open(f'{HERE}/../results/wordsign_bound.json', 'w'), indent=1)
    for tn, v in out.items():
        for f, r in v['langs'].items(): print(tn, f, 'compatible word-sign counts:', r['min_t'], '-', r['max_t'])


if __name__ == '__main__':
    main()
