"""Null-model generators for short ciphertexts.

plain_shuffle      : uniform random permutation (keeps symbol counts only)
doublet_shuffle    : uniform random sequence with exactly the same multiset of adjacent
                     pairs and the same first/last symbol (Altschul & Erickson 1985),
                     sampled exactly via a uniformly random arborescence (Wilson's
                     algorithm on the transition multigraph) + random edge orders.
"""
import random
from collections import defaultdict


def plain_shuffle(seq, rng):
    s = list(seq)
    rng.shuffle(s)
    return s


def doublet_shuffle(seq, rng):
    seq = list(seq)
    if len(seq) < 3:
        return seq
    out = defaultdict(list)
    for a, b in zip(seq, seq[1:]):
        out[a].append(b)
    end = seq[-1]
    verts = set(seq)
    # Wilson's algorithm: uniform spanning arborescence oriented toward `end`,
    # where each vertex's tree edge is drawn from its out-edge multiset.
    in_tree = {end: True}
    nxt = {}
    for v in verts:
        if v in in_tree:
            continue
        u = v
        while u not in in_tree:
            nxt[u] = rng.choice(out[u])
            u = nxt[u]
        u = v
        while u not in in_tree:
            in_tree[u] = True
            u = nxt[u]
    # remove one copy of each tree edge, shuffle remaining, tree edge goes last
    order = {}
    for v, targets in out.items():
        t = list(targets)
        if v != end:
            t.remove(nxt[v])
            rng.shuffle(t)
            t.append(nxt[v])
        else:
            rng.shuffle(t)
        order[v] = t
    ptr = defaultdict(int)
    res = [seq[0]]
    u = seq[0]
    for _ in range(len(seq) - 1):
        w = order[u][ptr[u]]
        ptr[u] += 1
        res.append(w)
        u = w
    assert len(res) == len(seq)
    return res


def pairs(seq):
    from collections import Counter
    return Counter(zip(seq, seq[1:]))


if __name__ == '__main__':
    rng = random.Random(1)
    s = list('ABRACADABRAXYZZYABBA')
    for _ in range(5):
        t = doublet_shuffle(s, rng)
        assert pairs(t) == pairs(s) and t[0] == s[0] and t[-1] == s[-1]
        print(''.join(t))
    # uniformity check on a tiny example: count distinct outcomes
    from collections import Counter
    c = Counter(''.join(doublet_shuffle(list('ABABBAAB'), rng)) for _ in range(20000))
    print(len(c), sorted(c.values())[:3], sorted(c.values())[-3:])
