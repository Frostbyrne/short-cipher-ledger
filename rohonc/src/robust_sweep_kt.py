"""Same family sweep and calibration as robust_sweep.py, on Kiraly & Tokai's independent transcription."""
import os, sys, random, json
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from robust_sweep import run, families, collapse
from loadkt import stream
HERE = os.path.dirname(os.path.abspath(__file__))
rng = random.Random(1571)
K = stream(); Kn = stream(drop_numerals=True)
targets = {'raw': (K, ['V', 'hapax', 'top10', 'H2c', 'rep']),
           'collapse': (collapse(K), ['V', 'hapax', 'top10', 'H2c']),
           'nonumeral': (collapse(Kn), ['V', 'hapax', 'top10', 'H2c'])}
json.dump(run(targets, families(), rng, 'K&T'), open(f'{HERE}/../results/robust_sweep_kt.json', 'w'), indent=1)
