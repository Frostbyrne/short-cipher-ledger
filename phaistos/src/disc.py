"""Phaistos Disc text (Evans numbering), from hp4k1h5/phaistos-disc (MIT), outside-in order.
Sign 46 in that file is the oblique stroke ('virgule') under the last sign of some groups: it is
kept as a group attribute, not as a sign. '??' is an illegible sign."""
import json, os
from collections import Counter
HERE = os.path.dirname(os.path.abspath(__file__))
def groups():
    d = json.load(open(f'{HERE}/../data/hp4k1h5_phaistos-disc_outside-in.json'))
    out = []
    for side in ('side_a', 'side_b'):
        for g in d[side]:
            out.append({'side': side[-1].upper(), 'signs': [s for s in g if s != '46'], 'virgule': '46' in g})
    return out
def signs(keep_illegible=False):
    return [s for g in groups() for s in g['signs'] if keep_illegible or s != '??']
if __name__ == '__main__':
    G = groups(); S = signs(); c = Counter(S)
    print('groups', len(G), 'A', sum(g['side'] == 'A' for g in G), 'B', sum(g['side'] == 'B' for g in G))
    print('tokens', len(S), 'with illegible', len(signs(True)), 'types', len(c), 'virgules', sum(g['virgule'] for g in G))
    spec = Counter(c.values()); print('frequency spectrum (count: number of signs)', sorted(spec.items()))
    n1, n2 = spec.get(1, 0), spec.get(2, 0)
    print('Chao1 inventory estimate', len(c) + n1 * n1 / (2 * n2) if n2 else None, '| Good-Turing unseen mass', n1 / len(S))
    print('top signs', c.most_common(8))
    print('group lengths', Counter(len(g['signs']) for g in G))
