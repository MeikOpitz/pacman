# Reproduktion

Python 3 mit NumPy und pandas. Im Verzeichnis Tiefe ausführen. Die Skripte laden Quelltextteile der mitgelieferten Dateien. Die Vergleichsarchive bleiben im jeweiligen Repository. Die interaktive Datei Abstand.html benötigt keine Netzwerkverbindung.

```bash
git clone https://github.com/danielgaskell/voynich.git gaskell
git -C gaskell checkout d076a7d081f35098fa405928239595afd2e75927
git clone https://github.com/christos-c/bible-corpus.git bible
git -C bible checkout 44e5fca1bfb369a5da2ee23ebc6f421c88489c5c
git clone https://github.com/cltk/lat_text_latin_library.git latin
git -C latin checkout 76229acaf02efd1964ac32009408a90b6f279758
P=../Voynich_Pruefpaket/03_Skriptpaket
for f in absatz beispiel profil gleich stress extern innen takt spiegel spiegelvergleich fundorte muster permutation gruppen fix datenbild; do
 python "$f.py" "$P" latin gaskell/data bible/bibles > "$f.txt"
done
```

profil wertet pro Seite bzw. Datei aus, stress gewichtet alle Blöcke gleich. gleich ist eine zusätzliche Stichprobe mit maximal 120 Blöcken je Datei bzw. Voynich-Gruppe, bei Fantasietexten aus mehreren Dateien. spiegelvergleich verwendet Seiten als fortlaufende Folgen, muster vergleicht innerhalb von Zeilen. fundorte gibt den Originalwortlaut aus und prüft ergänzend eine Mischung um jeweils ein einzelnes festes Doppelwort. gruppen vergleicht feste Ränder, bewegliche Gruppen sowie Gruppen mit festen Randgruppen. Bei fix gibt die erste Spalte die zusätzliche Bedingung feststehender Doppelungen an. In absatz folgen die Fensterlängen 3, 5 und 8 je Variante aufeinander, sofern mindestens drei Gruppen geeignet sind. datenbild schreibt die Grafik und die Zahlen aus anzahl.txt in die Standardausgabe. Die Quelldateien der Vergleichstexte werden als UTF-8 mit Ersetzung ungültiger Zeichen gelesen. Unicode-Buchstaben und kombinierende Zeichen bleiben erhalten. Die Tokenisierung ist eine Näherung.
