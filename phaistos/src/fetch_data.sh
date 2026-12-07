#!/bin/sh
# Data files only (no third-party code is installed or executed). Not redistributed here.
set -e; cd "$(dirname "$0")/.."; D=data/aegean_dl; mkdir -p $D/lineara $D/cypriot $D/linearb data
R=https://raw.githubusercontent.com/ryanpavlicek/pyaegean/main/src/aegean/data/bundled
curl -sL -o $D/lineara/inscriptions.json $R/lineara/inscriptions.json        # lineara.xyz via pyaegean
curl -sL -o $D/cypriot/ig_inscriptions.json $R/cypriot/ig_inscriptions.json  # IG XV 1, CC BY 4.0
curl -sL -o $D/linearb/damos-corpus.json https://github.com/ryanpavlicek/pyaegean/releases/download/damos-corpus-v2/damos-corpus.json  # DAMOS, CC BY-NC-SA 4.0
curl -sL -o data/hp4k1h5_phaistos-disc_outside-in.json https://raw.githubusercontent.com/hp4k1h5/phaistos-disc/main/src/phaistos_disc/data/phaistos-disc_outside-in.json
