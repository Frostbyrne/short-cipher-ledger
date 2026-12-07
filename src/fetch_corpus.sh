#!/bin/sh
# Rebuild the training/held-out corpora from Project Gutenberg (ids fixed for reproducibility).
set -e
D=${1:-data/corpus}; mkdir -p $D/en $D/fr $D/de $D/it $D/es $D/la
get(){ curl -sL -A "Mozilla/5.0" -o $D/$1/g$2.txt "https://www.gutenberg.org/cache/epub/$2/pg$2.txt"; sleep 1; }
for i in 1342 98 1400 766 730 2701 158 161 768 145 4300 5200 1661 2852 174 345 84 11 76 2097 1260 135 36 74 120; do get en $i; done
for i in 17489 4650 13951 5097; do get fr $i; done
for i in 2229 6498 7205 5323; do get de $i; done
for i in 1000 3747; do get it $i; done
for i in 2000 17073; do get es $i; done
for i in 218 227 23306; do get la $i; done
python3 src/prep_corpus.py $D data/lm
for L in en fr de it es la; do python3 src/build_lm.py data/lm/$L.train.txt 5 data/lm/$L.5.bin; done
