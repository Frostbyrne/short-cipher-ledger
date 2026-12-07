"""Unicity distance U = H(K)/D for the cipher classes considered, using the measured
cross-entropy H of each 5-gram LM on held-out text (D = log2(26) - H, letters only)."""
import numpy as np, math, json, sys
HERE = __import__('os').path.dirname(__file__) or '.'
def lm_entropy(lang, n=5, maxlen=300000):
    lp = np.fromfile(f'{HERE}/../data/lm/{lang}.{n}.bin', dtype=np.float32)
    s = open(f'{HERE}/../data/lm/{lang}.heldout.txt').read().replace(' ', '').replace('\n', '')[:maxlen]
    a = np.frombuffer(s.encode(), np.uint8).astype(np.int64) - 65
    idx = np.zeros(len(a) - n + 1, np.int64)
    for j in range(n): idx = idx * 26 + a[j:len(a) - n + 1 + j]
    return float(-lp[idx].mean() * math.log2(10))
lg = math.lgamma
def log2fact(k): return lg(k + 1) / math.log(2)
def log2perm(n, k): return (lg(n + 1) - lg(n - k + 1)) / math.log(2)
res = {}
for L in ['en', 'fr', 'de', 'it', 'es', 'la']:
    H = lm_entropy(L); D = math.log2(26) - H
    res[L] = {'H_bits_per_letter': H, 'D': D}
H_en, D_en = res['en']['H_bits_per_letter'], res['en']['D']
classes = {
  # key entropies in bits
  'simple substitution, 20 used symbols (Dorabella)': log2perm(26, 20),
  'simple substitution + rotating orientation key, period P=3': log2perm(26, 24) * 0 + log2perm(26, 20) + 2 * 3,
  'simple substitution + rotating key P=6': log2perm(26, 20) + 5 * 3,
  'simple substitution + rotating key P=10': log2perm(26, 20) + 9 * 3,
  'simple substitution + columnar transposition, width 7': log2perm(26, 20) + log2fact(7),
  'homophonic, 20 symbols -> any letter': 20 * math.log2(26),
  'Z13: homophonic, 8 distinct symbols': 8 * math.log2(26),
  'Z32: homophonic, 29 distinct symbols': 29 * math.log2(26),
  'Z13/Z32: simple substitution (8 / 29 symbols, injective) [Z32 impossible: 29>26]': log2perm(26, 8),
}
out = {'languages': res, 'classes': {}}
for k, hk in classes.items():
    out['classes'][k] = {'H_K_bits': hk, 'U_en_letters': hk / D_en}
json.dump(out, open(f'{HERE}/../results/unicity.json', 'w'), indent=1)
for L, v in res.items(): print(f"{L}: H={v['H_bits_per_letter']:.3f} bits/letter, D={v['D']:.3f}")
for k, v in out['classes'].items(): print(f"{v['U_en_letters']:7.1f} letters  H(K)={v['H_K_bits']:6.1f}  {k}")
