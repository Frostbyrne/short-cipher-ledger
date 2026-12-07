#!/bin/sh
# Politely fetch Kiraly & Tokai's transcription from rechnitzer-kodex.hu for LOCAL analysis only.
# The site states no licence; it exists so that their claims can be verified. Do not redistribute.
set -e; D=${1:-data/kt}; mkdir -p $D/pages
UA="research-bot/0.1 (non-commercial statistical analysis; github.com/Frostbyrne/short-cipher-ledger)"
curl -s -A "$UA" https://rechnitzer-kodex.hu/api/GetPageList -o $D/pagelist.json; sleep 2
curl -s -A "$UA" "https://rechnitzer-kodex.hu/api/GetCharTable?orderBy=" -o $D/chartable.json; sleep 2
curl -s -A "$UA" https://rechnitzer-kodex.hu/api/GetDictionary/en -o $D/dict_en.json; sleep 2
for p in $(python3 -c "import json;print(' '.join(json.load(open('$D/pagelist.json'))))"); do
  [ -s $D/pages/$p.json ] && continue
  curl -s -A "$UA" "https://rechnitzer-kodex.hu/api/GetPage/$p" -o $D/pages/$p.json
  python3 -c "import json;json.load(open('$D/pages/$p.json'))" 2>/dev/null || { rm -f $D/pages/$p.json; sleep 30; }
  sleep 2
done
