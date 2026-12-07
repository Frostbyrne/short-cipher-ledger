import re,sys,json
sys.argv=[sys.argv[0],"/home/frost/short-ciphers/phaistos/research/raw/wp_en.wiki"]
exec(open('/home/frost/short-ciphers/phaistos/research/scripts/parse_wp.py').read().split("for lab in")[0])
A=side('Side A')[:31]; B=side('Side B')
h=open('/home/frost/short-ciphers/phaistos/research/raw/omnika919.html').read()
toks=re.findall(r"(?:[0-9?]{1,2}-)+[0-9?]{1,2}/?",h)
i=toks.index('02-12-13-01-18/'); r=[t.replace('?','??').split('-') for t in toks[i:i+61]]
r=[[x if x!='??' else '??' for x in g] for g in r]
wp=A+B; labs=[f"A{k}" for k in range(1,32)]+[f"B{k}" for k in range(1,31)]
for l,g1,g2 in zip(labs,wp,r):
    if g1!=g2: print('DIFF',l,g1,g2)
json.dump({'source':'en.wikipedia Phaistos_Disc Unicode transcription (rev. fetched 2026-12-07); Evans numbers; "/"=oblique stroke on preceding sign; "??"=illegible A8; reading order: clockwise, rim to centre, side A first',
 'A':[' '.join(g) for g in A],'B':[' '.join(g) for g in B],
 'variants':{'A24':'stroke absent in Ridderstad 2010 and Owens 2022 (Wikipedia: high-res images show a crack)','A8_last':'illegible; Godart: 03 or 20 (less likely 08, 44); Owens reads 20 (NE) + stroke'}},
 open('/home/frost/short-ciphers/phaistos/research/canonical_text_wp.json','w'),indent=1)
