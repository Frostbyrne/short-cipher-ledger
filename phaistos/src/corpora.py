"""Extract syllabic word sequences from Aegean corpora (data files only; nothing from pyaegean is executed).

Linear B: DAMOS (CC BY-NC-SA 4.0), via pyaegean's release asset damos-corpus.json.
Linear A: lineara.xyz (via pyaegean's bundled inscriptions.json).
Cypriot syllabary: IG XV 1 (CC BY 4.0), via pyaegean's bundled ig_inscriptions.json.
A word is kept if it is a hyphenated sequence of syllabograms (logograms in capitals for Linear B,
numerals, dividers and damaged signs are dropped; words with damage marks are dropped whole).
Output data/units/<script>.txt : one document per line, words separated by ' | ', syllables by ' '.
"""
import json, re, os, unicodedata
HERE = os.path.dirname(os.path.abspath(__file__))
D = f'{HERE}/../data/aegean_dl'
OUT = f'{HERE}/../data/units'


def norm_syl(s):
    s = unicodedata.normalize('NFKC', s)   # subscripts -> digits (RA₂ -> RA2)
    return s.lower()


def linear_b():
    docs = json.load(open(f'{D}/linearb/damos-corpus.json'))['documents']
    out = []
    for d in docs:
        words = []
        for tok in re.split(r'\s+', d.get('content') or ''):
            tok = tok.strip(",.'")
            if re.fullmatch(r'[a-z][a-z0-9]*(?:-[a-z][a-z0-9]*)+|[a-z]{1,3}[0-9]?', tok) and not re.search(r'[\[\]⟦⟧?]', tok):
                syl = tok.split('-')
                if all(re.fullmatch(r'[a-z]{0,2}[aeiou][0-9]?', s) for s in syl):
                    words.append(syl)
        if words: out.append(words)
    return out


def linear_a():
    docs = json.load(open(f'{D}/lineara/inscriptions.json'))
    out = []
    for d in docs:
        words = []
        for w in d.get('words', []):
            w = norm_syl(w)
            if re.fullmatch(r'[a-z][a-z0-9]*(?:-[a-z][a-z0-9]*)*', w) and '-' in w:
                words.append(w.split('-'))
        if words: out.append(words)
    return out


def cypriot():
    docs = json.load(open(f'{D}/cypriot/ig_inscriptions.json'))
    out = []
    for d in docs:
        words = []
        for line in d.get('lines', []):
            for seg in line:
                for w in re.split(r'[\s|·:]+', seg):
                    w = unicodedata.normalize('NFD', w)
                    w = ''.join(ch for ch in w if not unicodedata.combining(ch)).lower()
                    if re.fullmatch(r'[a-z]{1,3}(?:-[a-z]{1,3})+', w):
                        words.append(w.split('-'))
        if words: out.append(words)
    return out


if __name__ == '__main__':
    os.makedirs(OUT, exist_ok=True)
    from collections import Counter
    for name, f in [('linearb', linear_b), ('lineara', linear_a), ('cypriot', cypriot)]:
        docs = f()
        with open(f'{OUT}/{name}.txt', 'w') as fh:
            for words in docs:
                fh.write(' | '.join(' '.join(w) for w in words) + '\n')
        syl = [s for d in docs for w in d for s in w]
        c = Counter(syl)
        print(f'{name}: documents {len(docs)}, words {sum(len(d) for d in docs)}, syllables {len(syl)}, types {len(c)}, top {c.most_common(8)}')
