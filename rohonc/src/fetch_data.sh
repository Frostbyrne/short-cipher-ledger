#!/bin/sh
# Fetch every input used by the Rohonc analyses (none is redistributed in this repository).
set -e; cd "$(dirname "$0")/.."
mkdir -p data/raw_2014 data/bible
curl -sL -o data/raw_2014/latest.txt "https://web.archive.org/web/20180421091607id_/http://quint.us/Roho/latest.txt"
for id in latVUC ronbl hin2017 hun; do
  mkdir -p data/bible/$id && curl -sL -o data/bible/$id.zip "https://ebible.org/Scriptures/${id}_readaloud.zip" && (cd data/bible/$id && unzip -qo ../$id.zip)
done
sh src/fetch_kt.sh data/kt
