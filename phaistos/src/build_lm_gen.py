"""Unit-level n-gram LM for arbitrary alphabets (syllabograms etc.).
Input: a text file with whitespace-separated unit tokens (lines = documents/sequences).
The A-1 commonest units get their own id; all others share id A-1 ('other').
Output: <out>.bin  = int32 A, int32 n, then float32 log10 P table of size A^n (row-major),
        interpolated absolute-discount smoothing (D=0.75), as in ../../src/build_lm.py;
        <out>.vocab = one unit per line in id order.
usage: build_lm_gen.py units.txt A n out
"""
import sys, numpy as np
from collections import Counter
path, A, n, out = sys.argv[1], int(sys.argv[2]), int(sys.argv[3]), sys.argv[4]
seqs = [l.split() for l in open(path, encoding='utf-8') if l.strip()]
c = Counter(u for s in seqs for u in s)
vocab = [u for u, _ in c.most_common(A - 1)] + ['<other>']
vid = {u: i for i, u in enumerate(vocab[:-1])}
a = np.array([vid.get(u, A - 1) for s in seqs for u in s], dtype=np.int64)
D = 0.75
p = np.bincount(a, minlength=A).astype(np.float64) + 1; p /= p.sum()
for k in range(2, n + 1):
    idx = np.zeros(len(a) - k + 1, dtype=np.int64)
    for j in range(k): idx = idx * A + a[j:len(a) - k + 1 + j]
    cnt = np.bincount(idx, minlength=A ** k).astype(np.float64).reshape(-1, A)
    tot = cnt.sum(1, keepdims=True); types = (cnt > 0).sum(1, keepdims=True)
    lam = np.where(tot > 0, D * types / np.maximum(tot, 1), 1.0)
    lower = np.tile(p.reshape(-1, A), (A, 1))
    p = (np.maximum(cnt - D, 0) / np.maximum(tot, 1) + lam * lower).reshape(-1)
with open(out + '.bin', 'wb') as f:
    np.array([A, n], dtype=np.int32).tofile(f)
    np.log10(p).astype(np.float32).tofile(f)
open(out + '.vocab', 'w', encoding='utf-8').write('\n'.join(vocab) + '\n')
print(out, 'A', A, 'n', n, 'tokens', len(a), 'coverage of named units', float((a < A - 1).mean()))
