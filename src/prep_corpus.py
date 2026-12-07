"""Strip Gutenberg boilerplate, normalise to A-Z, split each file 90/10 into train/heldout."""
import sys, re, unicodedata, pathlib
root = pathlib.Path(sys.argv[1]); out = pathlib.Path(sys.argv[2]); out.mkdir(exist_ok=True)
def body(t):
    s = re.search(r'\*\*\* ?START OF.*?\*\*\*', t); e = re.search(r'\*\*\* ?END OF', t)
    return t[s.end() if s else 0: e.start() if e else len(t)]
def norm(t):
    t = unicodedata.normalize('NFKD', t).replace('ß','SS')
    t = ''.join(c for c in t if not unicodedata.combining(c)).upper()
    t = re.sub(r'[^A-Z]+', ' ', t)
    return re.sub(r' +', ' ', t).strip()
for lang in sorted(p.name for p in root.iterdir() if p.is_dir()):
    tr, ho = [], []
    for f in sorted((root/lang).glob('*.txt')):
        s = norm(body(f.read_text(errors='ignore')))
        k = int(len(s)*0.9); k = s.rfind(' ', 0, k)
        tr.append(s[:k]); ho.append(s[k+1:])
    (out/f'{lang}.train.txt').write_text('\n'.join(tr)); (out/f'{lang}.heldout.txt').write_text('\n'.join(ho))
    print(lang, sum(map(len,tr)), sum(map(len,ho)))
