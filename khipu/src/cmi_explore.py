"""EXPLORATORY (not pre-registered): knot-type control for the knot-direction test.

Single knots (tens/hundreds/...) are tied S 26% of the time, long knots (units) 52%. A cord's majority
direction therefore depends on its mix of knot types, which depends on its value: a mechanical link.
Here direction is measured within one knot type at a time:
  E1  X = majority direction of the cord's SINGLE knots; cords with value >= 10 (classes 10-99, 100-999, >=1000)
  E2  X = majority direction of the cord's LONG knots; all value classes
  E3  X = majority direction of SINGLE knots, Y = number of decimal places occupied by single knots (1, 2, 3+)
Same strata (C: cord group, P: homologous position), statistic and within-stratum null as PREREG.md.
"""
import os, sys, json, sqlite3
import numpy as np
from collections import Counter, defaultdict
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import cmi

HERE = os.path.dirname(os.path.abspath(__file__))


def rows_by_type():
    rows, _ = cmi.load()
    byid = {r['cord']: r for r in rows}
    c = sqlite3.connect(f'file:{cmi.DB}?mode=ro', uri=True)
    d = defaultdict(lambda: defaultdict(Counter)); places = defaultdict(set)
    for cid, ty, dr, vt in c.execute('select CORD_ID, TYPE_CODE, DIRECTION, knot_value_type from knot'):
        if cid not in byid: continue
        if dr in ('S', 'Z') and ty in ('S', 'L'): d[cid][ty][dr] += 1
        if ty == 'S':
            try: places[cid].add(int(vt))
            except (TypeError, ValueError): pass
    out = []
    for cid, r in byid.items():
        r = dict(r)
        for ty, key in (('S', 'dirS'), ('L', 'dirL')):
            m = d[cid][ty]
            r[key] = None if not m or m['S'] == m['Z'] else ('S' if m['S'] > m['Z'] else 'Z')
        r['nplaces'] = min(len(places[cid]), 3)
        out.append(r)
    return out


def main():
    rng = np.random.default_rng(77)
    R = rows_by_type()
    res = {}
    specs = {'E1 single-knot direction vs value class (value>=10)': ('dirS', lambda r: r['y'] >= 1, 'y'),
             'E2 long-knot direction vs value class': ('dirL', lambda r: True, 'y'),
             'E3 single-knot direction vs number of decimal places': ('dirS', lambda r: r['nplaces'] >= 1, 'nplaces')}
    for name, (ch, filt, ykey) in specs.items():
        rows = [dict(r, y=r[ykey]) for r in R if filt(r)]
        for sc in ['C', 'P']:
            S, X, Y, K, nS = cmi.prepare(rows, ch, sc)
            if nS == 0: res[f'{name}|{sc}'] = None; continue
            T, Tn, p = cmi.test(S, X, Y, nS, 2000, rng)
            res[f'{name}|{sc}'] = {'strata': nS, 'cords': int(len(S)), 'khipus': int(len(set(K))),
                                   'excess_bits_per_cord': (T - Tn) / len(S), 'p': p}
            print(f'{name} [{sc}]: strata {nS}, cords {len(S)}, khipus {len(set(K))}, excess {(T - Tn) / len(S):.4f} bits/cord, p = {p:.4f}', flush=True)
    json.dump(res, open(f'{HERE}/../results/cmi_explore.json', 'w'), indent=1)


if __name__ == '__main__':
    main()
