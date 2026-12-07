"""Build letters-only n-gram log10-prob table (float32, 26^n, row-major) with
interpolated absolute-discount smoothing. Usage: build_lm.py train.txt n out.bin [--reverse]"""
import sys, numpy as np
txt, n, out = sys.argv[1], int(sys.argv[2]), sys.argv[3]
s = open(txt).read().replace(' ', '').replace('\n', '')
if '--reverse' in sys.argv: s = s[::-1]
a = np.frombuffer(s.encode(), dtype=np.uint8).astype(np.int64) - 65
assert a.min() >= 0 and a.max() < 26
D = 0.75
p = np.bincount(a, minlength=26).astype(np.float64) + 1; p /= p.sum()
for k in range(2, n + 1):
    idx = np.zeros(len(a) - k + 1, dtype=np.int64)
    for j in range(k): idx = idx * 26 + a[j:len(a) - k + 1 + j]
    c = np.bincount(idx, minlength=26 ** k).astype(np.float64).reshape(-1, 26)
    tot = c.sum(1, keepdims=True); types = (c > 0).sum(1, keepdims=True)
    lam = np.where(tot > 0, D * types / np.maximum(tot, 1), 1.0)
    lower = np.tile(p.reshape(-1, 26), (26, 1))
    p = (np.maximum(c - D, 0) / np.maximum(tot, 1) + lam * lower).reshape(-1)
    del c, idx, lower
np.log10(p).astype(np.float32).tofile(out)
print(out, n, len(a), 'sumcheck', float((10**np.log10(p).reshape(-1,26)).sum(1).mean()))
