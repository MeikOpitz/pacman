# Nachrechnung

Im entpackten Test-Ordner mit Python 3, NumPy und pandas ausführen. Dazu wird das ursprüngliche Prüfpaket im Nachbarordner benötigt. Die Skripte laden Quelltextteile der mitgelieferten Fassung per exec. Nur mit überprüftem Paket ausführen. Die Ausgabe in clean ist die Hauptanalyse. A.csv und B.csv direkt im Test-Ordner enthalten die alte Zuordnung.

```bash
P="$PWD/../Voynich_Pruefpaket/03_Skriptpaket"
git clone https://github.com/christos-c/bible-corpus.git bible
git -C bible checkout 44e5fca1bfb369a5da2ee23ebc6f421c88489c5c
git clone https://github.com/cltk/lat_text_latin_library.git latin
git -C latin checkout 76229acaf02efd1964ac32009408a90b6f279758
mkdir -p clean
for g in A B; do
 python experiment.py "$P" "$g"
 python corrected.py "$P" "$g" > "${g}clean.txt"
done
python summary.py > summary.txt
(cd clean && python ../summary.py > summary.txt)
python original.py "$P" > original.txt
python strict.py "$P" > strict.txt
python lengths.py "$P" > lengths.txt
python checks.py "$P" bible/bibles > checks.txt
python local.py "$P" > local.txt
python latin.py "$P" latin > latin.txt
```

summary.txt zählt am Schluss je Messgröße in Spaltenreihenfolge, in wie vielen der sechs Blöcke der reale Wert in der simulierten Spannweite liegt. length ist die mittlere Zeilenlänge, single zählt Einmalformen pro Token, new den Anteil unbekannter Tokens, unique_pairs verschiedene Paare geteilt durch alle Paare. checks.txt nennt bei Ketten N, k, Wiederholungen bei 2k und bei 16/20/24/28/32 Zeichen. latin.txt und lengths.txt lassen die 16 weg. local.txt nennt für rechts ähnlich, rechts gleich, links ähnlich und links gleich die summierten mittleren Differenzen je Zeile und einseitige p-Werte. Die Vorprüfung ist separat archiviert.
