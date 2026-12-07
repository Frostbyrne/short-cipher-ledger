import sys,re
t=open(sys.argv[1],encoding='utf-8').read()
def side(label):
    i=t.index("'''"+label); j=t.index("====",i)
    out=[]; 
    for ch in t[i:j]:
        o=ord(ch)
        if 0x101D0<=o<=0x101FC: out.append(str(o-0x101D0+1).zfill(2))
        elif o==0x101FD: out[-1]+='/'
        elif ch=='⍰': out.append('??')
        elif ch in '|¦': out.append('|')
    s=' '.join(out); groups=[g.split() for g in s.split('|') if g.strip()]
    return groups
for lab in ['Side A','Side B']:
    g=side(lab); print(lab,len(g),'groups',sum(len(x) for x in g),'signs')
    for k,x in enumerate(g,1): print(f"{lab[-1]}{k}: {' '.join(x)}")
from collections import Counter
allg=side('Side A')[:31]+side('Side B')
c=Counter(s.rstrip('/') for g in allg for s in g if s!='??')
print('tokens',sum(c.values()),'types',len(c),'strokes',sum(s.endswith('/') for g in allg for s in g))
print(sorted(c.items(),key=lambda x:-x[1]))
fs=Counter(c.values()); print('freq-of-freq',sorted(fs.items(),reverse=True))
