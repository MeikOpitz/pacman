#!/usr/bin/env bash
# Richtet die Ordnerstruktur ein, die die Skripte erwarten, und passt die Pfade an.
# Aufruf: bash einrichten.sh /pfad/zum/arbeitsordner
set -e
Z="${1:?Bitte Zielordner angeben}"; Z="$(mkdir -p "$Z" && cd "$Z" && pwd)"
HIER="$(cd "$(dirname "$0")" && pwd)"
cp -r "$HIER"/skripte/* "$Z"/
mkdir -p "$Z/work" "$Z/dl2" "$Z/dl5" "$Z/dl6" "$Z/dl7" "$Z/dl9" "$Z/dl10" "$Z/vdata"
klone(){ [ -d "$2" ] || git clone "$1" "$2"; (cd "$2" && git checkout -q "$3" 2>/dev/null || true); }
klone https://github.com/lrozanova/voynich-units.git   "$Z/dl2/voynich-units"   956a7c4f
klone https://github.com/christos-c/bible-corpus.git   "$Z/dl5/bible-corpus"    44e5fca1bfb3
klone https://github.com/greshko/naibbe-cipher.git     "$Z/dl6/naibbe-cipher"   5145f526b527
klone https://github.com/amarcus/voynich               "$Z/dl7/markelov"        ddf6521b0d6d
klone https://github.com/danielgaskell/voynich.git     "$Z/dl9/voynich"         d076a7d081f3
klone https://github.com/chirila/Voynich-public.git    "$Z/vdata/Voynich-public" decc4caa6515
klone https://github.com/cltk/lat_text_latin_library.git "$Z/dl10/lat_text_latin_library" 76229acaf02e
# Kauderwelsch-Dateien wie im Original unter dl9/gib erwarten
mkdir -p "$Z/dl9/gib"; find "$Z/dl9/voynich" -iname 'Gibberish*.txt' -exec cp {} "$Z/dl9/gib/" \; 2>/dev/null || true
echo "Hinweis: Gälisch/Manx-Teilbibeln (dl8/Gaelic-PART.xml, Manx-PART.xml) bitte separat ablegen; ohne sie werden diese Sprachen übersprungen bzw. fehlen."
# Pfade ersetzen
grep -rl "/home/claude" "$Z" --include=*.py | xargs sed -i "s#/home/claude#$Z#g"
# Umschriften werden nicht mitgeliefert, sondern aus den Quell-Repositories erzeugt:
#  ZL3b liegt nach dem Klonen unter dl2/voynich-units/data/voynich-units/ZL3b.txt (Prüfsumme siehe README)
sha256sum "$Z/dl2/voynich-units/data/voynich-units/ZL3b.txt"
#  Takahashi-Zeilen (lines.json) aus Voynich-public erzeugen
(cd "$Z/work" && python3 prep.py)
#  Test-/Trainingsteil für Runden 145-151 erzeugen (realtest.json, realtrain.json)
(cd "$Z/work6" && python3 endkampf_mk.py plain >/dev/null) || echo "Hinweis: endkampf_mk.py benötigt das Markelov-Repository (dl7/markelov)"
echo "Fertig. Arbeitsordner: $Z"
