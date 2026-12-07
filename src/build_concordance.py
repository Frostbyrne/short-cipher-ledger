"""Build a concordance of published Dorabella transcriptions in one encoding.
Glyph = orientation letter + arc count. Orientation = direction the semicircle OPENS:
A=east (epsilon), B=south-east, C=south (m-like), D=south-west, E=west (3-like),
F=north-west, G=north (w-like), H=north-east.  (Same convention as Hauer et al. 2021/2025.)"""
import json, csv, sys, collections
PA = sys.argv[1]; OUT = sys.argv[2]
T = {}
cm = json.load(open(f'{PA}/christophemarc_Dorabella_Cipher/data/transcriptions.json'))['transcriptions']
for k in ('Hauer_2025', 'Hartmeier_2017', 'Pelling_2012'):
    T[k] = {'tokens': cm[k]['tokens'], 'source': cm[k]['source'], 'via': 'christophemarc_Dorabella_Cipher/data/transcriptions.json'}
# Schmeh: arbitrary labels -> map through best bijection with Hauer
sch = cm['Schmeh_2018']['tokens']
pairs = collections.Counter(zip(sch, T['Hauer_2025']['tokens']))
m = {}
for (a, b), c in pairs.most_common():
    if a not in m and b not in m.values(): m[a] = b
T['Schmeh_2018'] = {'tokens': [m.get(x, '??') for x in sch], 'source': cm['Schmeh_2018']['source'],
                    'via': 'christophemarc JSON; arbitrary labels mapped to geometry by maximum-agreement bijection with Hauer_2025'}
# cjager13 CSV (direction 1..8, G=1)
dmap = {1:'G',2:'H',3:'A',4:'B',5:'C',6:'D',7:'E',8:'F'}
rows = list(csv.DictReader(open(f'{PA}/cjager13_Dorabella-cipher-tests/Dorabella_transcription.csv')))
def cj(code): return dmap[int(code[1])] + code[0]
T['cjager13_2026'] = {'tokens': [cj(r['code']) for r in rows], 'source': 'cjager13/Dorabella-cipher-tests Dorabella_transcription.csv',
    'alternates': {int(r['position']): cj(r['alternate_code']) for r in rows if r['alternate_code']}}
# bugfishtm compass
comp = {'e':'A','se':'B','s':'C','sw':'D','w':'E','nw':'F','n':'G','ne':'H'}
import re
js = open(f'{PA}/bugfishtm_cipher-dorabella/docs/assets/data.js').read()
d = json.loads(js[js.index('{'): js.rindex('}')+1])
for k in ('primary', 'corrected'):
    toks = [comp[t[1:]] + t[0] for t in d['readings'][k].split()]
    T['bugfishtm_2026_' + k] = {'tokens': toks, 'source': 'bugfishtm/cipher-dorabella docs/assets/data.js readings.' + k}
T['bugfishtm_2026_primary']['alternates'] = {int(p)+1: [comp[t[1:]] + t[0] for t in v] for p, v in d['ambiguous'].items()}
for k, v in T.items(): assert len(v['tokens']) == 87, (k, len(v['tokens']))
base = T['Hauer_2025']['tokens']
pos_var = collections.defaultdict(dict)
for k, v in T.items():
    for i, (a, b) in enumerate(zip(base, v['tokens'])):
        if a != b: pos_var[i+1][k] = b
conc = {'convention': __doc__, 'lines': [29, 31, 27], 'reference': 'Hauer_2025',
        'transcriptions': T,
        'disputed_positions': {p: {'Hauer_2025': base[p-1], **pos_var[p]} for p in sorted(pos_var)}}
json.dump(conc, open(OUT, 'w'), indent=1)
print('disputed positions vs Hauer_2025:')
for p in sorted(pos_var): print(p, base[p-1], pos_var[p])
for k, v in T.items(): print(k, sum(a != b for a, b in zip(base, v['tokens'])), 'diffs')
