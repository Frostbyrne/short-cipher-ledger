import re,sys,collections
OW=sys.argv[1]; sys.argv=[sys.argv[0],"/home/frost/short-ciphers/phaistos/research/raw/wp_en.wiki"]
exec(open('/home/frost/short-ciphers/phaistos/research/scripts/parse_wp.py').read().split("for lab in")[0])
A=side('Side A')[:31]; B=side('Side B')
lines=open(OW).read().splitlines()
i=[k for k,l in enumerate(lines) if 'Interpretation of Phaistos Disk - SIDE A' in l][0]
words=[];sides=[]
for l in lines[i:]:
    l=l.strip()
    if 'SIDE B' in l: sides.append(words); words=[]
    if l in('PD-A','PD-B'): break
    if re.fullmatch(r"[A-Z0-9?_\[\]]+(-[A-Z0-9?_\[\]]+)+",l): words.append(l)
sides.append(words)
m=collections.defaultdict(collections.Counter); bad=[]
for grp,ws,lab in((A,sides[0],'A'),(B,sides[1],'B')):
    print(lab,len(grp),len(ws))
    for k,(g,w) in enumerate(zip(grp,ws),1):
        syl=[s.strip('_[]?') for s in w.split('-')]
        if len(syl)!=len(g): bad.append((lab+str(k),g,w)); continue
        for s,v in zip(g,syl): m[s.rstrip('/')][v]+=1
for s in sorted(m): print(s,dict(m[s]))
print('misaligned',bad)
print('stroke diffs (group, WP-stroke, Owens-underscore):')
for grp,ws,lab in((A,sides[0],'A'),(B,sides[1],'B')):
    for k,(g,w) in enumerate(zip(grp,ws),1):
        a=g[-1].endswith('/'); b=w.endswith('_') or w.endswith('_]')
        if a!=b: print(lab+str(k),a,b,w)
