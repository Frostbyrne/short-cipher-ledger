"""Fairness check for the Singh (Brahmi-type) hypothesis: signs = Devanagari COMPONENTS
(consonants, independent vowels, vowel signs, virama, nasal marks as separate signs), the
granularity a transcriber would get if matras were drawn as separate glyphs. Same family
sweep (homophones x word-sign abbreviations), same treatments, both transcriptions."""
import os, sys, random, json, re
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from robust_sweep import run, collapse
from fingerprint import rohonc_stream, bible_text
from loadkt import stream
HERE = os.path.dirname(os.path.abspath(__file__))
words = [list(w) for w in re.findall(r'[ऀ-ॿ]+', bible_text('hin2017'))]
fam = {'Hindi, Devanagari components (Singh, split-matra variant)': (words, [1, 2, 4], [0, 20, 100, 300], [0, 50, 200, 800, 2000])}
out = {}
for label, R, Rn in [('2014', rohonc_stream(), None), ('K&T', stream(), stream(drop_numerals=True))]:
    rng = random.Random(2004)
    t = {'raw': (R, ['V', 'hapax', 'top10', 'H2c', 'rep']), 'collapse': (collapse(R), ['V', 'hapax', 'top10', 'H2c'])}
    if Rn: t['nonumeral'] = (collapse(Rn), ['V', 'hapax', 'top10', 'H2c'])
    out[label] = run(t, fam, rng, label)
json.dump(out, open(f'{HERE}/../results/singh_components.json', 'w'), indent=1)
