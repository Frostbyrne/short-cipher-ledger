"""Assignment-free script-type fingerprint: Rohonc vs planted texts under each script model.

A decipherment hypothesis "script model M, language L" predicts that the Rohonc sign stream is
L written with M under SOME sign assignment. Sign-level statistics that do not depend on which
shape stands for which value must then match those of L written with M. We compare, at equal
token counts (default 60,000 tokens, the readable size of the 2014 transcription, and on
20 random contiguous windows of 5,000 tokens for spread):
  V        number of sign types
  hapax    share of types seen once
  top10    share of tokens covered by the 10 commonest signs
  H1       unigram entropy (bits)
  H2c      conditional entropy H(X_t | X_{t-1}) (bits), plug-in on equal-size samples
  rep      share of adjacent identical sign pairs
Script models (letters normalised to the language's alphabet, punctuation and spaces dropped,
since the Rohonc transcription has no word division):
  alpha      one sign per letter
  alpha_h3   one sign per letter, each letter with up to 3 homophones chosen at random, plus the
             20 commonest letter bigrams as ligature signs (a generous alphabetic reading)
  syll       one sign per orthographic syllable (consonant cluster + vowel cluster)
  akshara    (Hindi only) one sign per Devanagari akshara, conjuncts included (Brahmi-type abugida)
  word       one sign per word (logographic)
"""
import os, re, sys, math, random, glob, json, unicodedata
from collections import Counter
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from load2014 import load

HERE = os.path.dirname(os.path.abspath(__file__))
D = f'{HERE}/../data'


def stats(seq):
    c = Counter(seq); n = len(seq)
    V = len(c)
    H1 = -sum(v / n * math.log2(v / n) for v in c.values())
    bc = Counter(zip(seq, seq[1:])); m = n - 1
    H12 = -sum(v / m * math.log2(v / m) for v in bc.values())
    return {'V': V, 'hapax': sum(1 for v in c.values() if v == 1) / V,
            'top10': sum(v for _, v in c.most_common(10)) / n, 'H1': H1, 'H2c': H12 - H1,
            'rep': sum(a == b for a, b in zip(seq, seq[1:])) / m}


def rohonc_stream():
    L = load()
    seq = []
    for l in L:
        seq += [t for t in l['toks'] if t]   # unreadable glyphs dropped
    return seq


def bible_text(tid):
    out = []
    for f in sorted(glob.glob(f'{D}/bible/{tid}/*_read.txt')):
        if re.search(r'_000_000_000_', f): continue
        out.append(open(f, encoding='utf-8-sig').read())
    return '\n'.join(out)


def gutenberg_text(ids):
    import urllib.request
    os.makedirs(f'{D}/gut', exist_ok=True); out = []
    for i in ids:
        p = f'{D}/gut/{i}.txt'
        if not os.path.exists(p):
            urllib.request.urlretrieve(f'https://www.gutenberg.org/cache/epub/{i}/pg{i}.txt', p)
        t = open(p, encoding='utf-8', errors='ignore').read()
        s = re.search(r'\*\*\* ?START OF.*?\*\*\*', t); e = re.search(r'\*\*\* ?END OF', t)
        out.append(t[s.end() if s else 0: e.start() if e else len(t)])
    return '\n'.join(out)


VOW = {'la': 'aeiouy', 'ro': 'aeiouăâî', 'hu': 'aeiouáéíóöőúüű'}


def letters(text, lang):
    text = text.lower()
    keep = set('abcdefghijklmnopqrstuvwxyz') | set(VOW[lang])
    if lang == 'la': text = text.replace('æ', 'ae').replace('œ', 'oe')
    if lang == 'ro': text = text.replace('ş', 'ș').replace('ţ', 'ț'); keep |= {'ș', 'ț'}
    words = re.findall(r'\w+', text)
    words = [''.join(ch for ch in w if ch in keep) for w in words]
    return [w for w in words if w]


def model_seq(words, lang, model, rng):
    if model == 'word': return list(words)
    if model == 'alpha': return [ch for w in words for ch in w]
    if model == 'alpha_h3':
        flat = [ch for w in words for ch in w]
        big = [b for b, _ in Counter(zip(flat, flat[1:])).most_common(20)]
        bigs = set(big); out = []; i = 0
        homs = {}
        while i < len(flat):
            if i + 1 < len(flat) and (flat[i], flat[i + 1]) in bigs and rng.random() < 0.5:
                out.append(flat[i] + flat[i + 1]); i += 2; continue
            ch = flat[i]; k = homs.setdefault(ch, 1 + rng.randrange(3))
            out.append(f'{ch}{rng.randrange(k)}'); i += 1
        return out
    if model == 'syll':
        v = VOW[lang]; out = []
        for w in words:
            out += re.findall(rf'[^{v}]*[{v}]+(?:[^{v}]+$)?|[^{v}]+$', w)
        return out
    raise ValueError(model)


def akshara_seq(text):
    # Devanagari: (C virama)* C (matra)? (anusvara|chandrabindu|visarga|nukta)*  | V (marks)*
    C = '[क-हक़-य़]'; N = '़?'; VIR = '्'
    M = '[ा-ौॢॣ]'; S = '[ऀ-ः]'
    pat = re.compile(rf'(?:{C}{N}{VIR})*{C}{N}{M}?{S}*|[ऄ-औॠॡ]{S}*')
    return pat.findall(text)


def summarize(name, seq, N, W, rng):
    seq = seq[:N] if len(seq) >= N else seq
    full = stats(seq)
    wins = []
    for _ in range(20):
        i = rng.randrange(max(1, len(seq) - W)); wins.append(stats(seq[i:i + W]))
    agg = {k: (sum(w[k] for w in wins) / len(wins), min(w[k] for w in wins), max(w[k] for w in wins)) for k in full}
    return {'name': name, 'n': len(seq), 'full': full, 'win': agg}


def main(N=60000, W=5000):
    rng = random.Random(1570)
    R = rohonc_stream()
    res = [summarize('Rohonc (2014 transcription)', R, N, W, rng)]
    # reading direction control: reversed lines give identical unigram stats, H2c may differ
    texts = {'la': letters(bible_text('latVUC'), 'la'), 'ro': letters(bible_text('ronbl'), 'ro'),
             'hu': letters(bible_text('hun') + gutenberg_text([42286, 40088]), 'hu')}
    for lang, words in texts.items():
        for model in ['alpha', 'alpha_h3', 'syll', 'word']:
            s = model_seq(words, lang, model, rng)
            # random contiguous start so we use a representative stretch
            st = rng.randrange(max(1, len(s) - N)); s = s[st:st + N]
            res.append(summarize(f'{lang} / {model}', s, N, W, rng))
    hi = akshara_seq(bible_text('hin2017'))
    st = rng.randrange(max(1, len(hi) - N))
    res.append(summarize('hi / akshara (Brahmi-type abugida)', hi[st:st + N], N, W, rng))
    hi_letters = [ch for ch in bible_text('hin2017') if 'ऀ' <= ch <= 'ॿ']
    res.append(summarize('hi / alpha (Devanagari code points)', hi_letters[:N], N, W, rng))
    json.dump(res, open(f'{HERE}/../results/fingerprint.json', 'w'), indent=1)
    keys = ['V', 'hapax', 'top10', 'H1', 'H2c', 'rep']
    print('| text / script model | tokens | ' + ' | '.join(keys) + ' | V in 5k windows (min-max) | H2c in 5k windows (min-max) |')
    print('|---' * (4 + len(keys)) + '|')
    for r in res:
        f = r['full']; w = r['win']
        print(f"| {r['name']} | {r['n']} | " + ' | '.join(f'{f[k]:.3g}' for k in keys) +
              f" | {w['V'][1]:.0f}-{w['V'][2]:.0f} | {w['H2c'][1]:.2f}-{w['H2c'][2]:.2f} |")


if __name__ == '__main__':
    main()
