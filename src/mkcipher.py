import random, sys
def windows(lang, n, k, seed, root='../data/lm'):
    s = open(f'{root}/{lang}.heldout.txt').read().replace(' ','').replace('\n','')
    r = random.Random(seed); out=[]
    for _ in range(k):
        i = r.randrange(len(s)-n); out.append(s[i:i+n])
    return out
def mono_encrypt(pt, seed):
    r = random.Random(seed); syms = list(range(26)); r.shuffle(syms)
    # relabel symbols to 0..S-1 by first appearance
    m = {}; ct=[]
    for ch in pt:
        c = syms[ord(ch)-65]
        if c not in m: m[c]=len(m)
        ct.append(m[c])
    return ct
if __name__=='__main__':
    lang, n, k, seed = sys.argv[1], int(sys.argv[2]), int(sys.argv[3]), int(sys.argv[4])
    for j,pt in enumerate(windows(lang,n,k,seed)):
        print(' '.join(map(str,mono_encrypt(pt, seed*1000+j))), pt, sep='\t')
