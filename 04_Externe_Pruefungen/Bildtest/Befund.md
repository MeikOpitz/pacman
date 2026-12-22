# Bild und Absatz in Beinecke MS 408

**Arbeitshypothese.** Der Schreiber könnte in kurzen Einträgen gearbeitet haben. Dabei könnte eine eben geschriebene Zeile die nächste beeinflusst haben, bis ein neuer Eintrag begann. Das ist mit inhaltlich verbundenen Sätzen ebenso vereinbar wie mit einem visuellen Rückgriff auf das unmittelbar Geschriebene. Ein anhaltender Wortschatz über mehrere Zeilen wäre für die These eines gemeinsamen Themas interessanter.

## Bildvergleich

[Digitalisat und Metadaten von Yale](https://collections.library.yale.edu/catalog/2002046). Gesichtet wurden die 45 Pflanzenseiten f1v bis f24v ohne das fehlende Blatt 12 sowie f103r, f104v, f105r, f112r und f116r in verkleinerten Ansichten. Keine vollständige paläografische Lesung. Bildmerkmale vor der Berechnung in merkmale.txt eingetragen. Blau steht für auffällige blaue obere Pflanzenteile, Feinwurzel für ein Bündel dünner Wurzelstriche, Rosette für eine kompakte, zentral organisierte Blattmasse. Die Einteilung ist subjektiv, keine botanische Artbestimmung. Die Bilder erlauben keine sichere Unterscheidung von Pigment, Verblassung und Durchscheinen. Es gab keinen zweiten Beurteiler.

Frage für je eine zurückgehaltene Lage aus A, B, C bei Currier A und Hand 1. Ähnelt der Wortschatz einer Seite den Seiten mit dem betreffenden Merkmal in den anderen beiden Lagen stärker als denen ohne? Logarithmische Häufigkeiten, inverse Seitenhäufigkeit aus allen 45 Seiten ohne Bildetiketten, Kosinusähnlichkeit. Rangvergleich der Differenz beider Ähnlichkeitsmittel, AUC über drei Lagen gleich gewichtet. 0,5 entspricht zufälliger Rangfolge. Einseitige Tests mit 9.999 Mischungen der Bildmerkmale innerhalb jeder Lage.

|Merkmal|ZL3b AUC|p|Takahashi AUC|p|
|---|---:|---:|---:|---:|
|Blau|0,454|0,636|0,501|0,495|
|Feine Wurzeln|0,632|0,205|0,633|0,203|
|Rosette|0,537|0,431|0,470|0,563|

Kein überzeugender übertragbarer Zusammenhang. Der Wurzelbefund ist höchstens ein Kandidat für neue Bilder. Die Umschriften beziehen sich auf dieselben Seiten. Beide sind deshalb keine unabhängigen Bestätigungen. Ein Kräuterbuch kann Anwendungen statt sichtbarer Merkmale beschreiben. Dieser Test prüft keine konkreten Pflanzennamen.

## Startformen in den mit I=S bezeichneten Abschnitten

25 Seiten, f58r/v und 23 Seiten von f103r bis f116r, 292 Absatzgruppen nach ZL3b einschließlich möglicher Seitenfortsetzungen. Keine Gleichsetzung jedes Absatzes mit einem Stern. [f103r im Original](https://collections.library.yale.edu/iiif/2/1006254/full/1500,/0/default.jpg). In den Zeilen 1 und 52 steht als erste Form jeweils EVA pchedal. Die Absätze 1 und 18 haben nach Entfernung des Anfangs die Formen chedy, loty, qokedy, qokeey und shdy gemeinsam. EVA ist eine Umschrift ohne gesicherten Lautwert.

Für Absätze ab vier erhaltenen Tokens wurden die ersten Formen ausgeschlossen und der Schnitt der restlichen Wortmengen durch die geometrisch gemittelte Mengengröße geteilt. Nur zehn Absatzpaare derselben Seite beginnen gleich. Mittlere Ähnlichkeit 0,100 gegenüber 0,087 bei zufällig auf derselben Seite verteilten Anfängen (9.999 Permutationen, p=0,233). Bei getrennten unsicheren Leerstellen 14 Paare und p=0,216. Zu wenig für eine Lesung als Titel. Als grobe Gegenprobe liefern die fünf lateinischen Apicius-Dateien bei langen Textzeilen als Einträgen 0,318 gegenüber 0,180. Andere Segmentierung, Sprache und Gruppengröße verhindern einen direkten Größenvergleich.

## Wo das Signal sitzt

Nach Weglassen des ersten und letzten Tokens jeder Zeile und mit mindestens zwei verbleibenden Tokens wurde für jedes Zeilenpaar der Anteil identischer Kombinationen unter allen möglichen Paarungen der beiden Zeilen berechnet. Pro Seite und Bedingung wurde zuerst gemittelt, anschließend über Seiten. Die Zeilen stammen aus der ZL-P-Umschrift. Es handelt sich um wiederkehrende Schreibformen, keine zugewiesenen Bedeutungen.

|Zeilenabstand|gleicher Absatz|verschiedene Absätze|Seiten mit höherem Wert im Absatz|
|---|---:|---:|---:|
|1|0,736 %|0,431 %|22 von 25|
|2|0,718 %|0,626 %|14 von 25|
|1, unsichere Stellen getrennt|0,806 %|0,596 %|19 von 25|
|2, unsichere Stellen getrennt|0,778 %|0,677 %|15 von 25|

Eine zweite Auswertung vergleicht dieselbe mittlere Zeile mit der gleich weit entfernten Zeile davor und danach, wenn genau eine der beiden im selben Absatz steht. Mit normierter Mengenüberschneidung beträgt der mittlere Vorteil bei Abstand eins 0,0209 (Seitenbootstrap 95 % von 0,0081 bis 0,0323), bei Abstand zwei −0,0018 (−0,0106 bis 0,0080). Werden nur die ersten drei inneren Tokens jeder ausreichend langen Zeile verglichen, bleiben bei Abstand eins nur 12 von 25 Seiten mit positivem Unterschied. Das verändert Position, Auswahl und Teststärke zugleich. Absatzschlusszeilen sind häufig kurz. Eine reine Themenwirkung lässt sich nicht isolieren. Kein Beleg für Inhaltslosigkeit.

## Wie sich die Hypothese schärfen lässt

Eine unabhängige Bildannotation sollte konkrete wiederkehrende Gegenstände und ihre räumlich zugehörigen Beschriftungen erfassen, bevor jemand die Texte prüft. Für Absätze wären gleich lange, positionsgleiche Ausschnitte in vergleichbaren historischen Rezeptbüchern mit echten Zeilenumbrüchen und in menschlichem Pseudotext die geeignete Vergleichsgruppe. Entscheidend wäre ein über die unmittelbare Nachbarschaft hinausreichender Bezug, der auch bei kontrollierter Zeilenlänge und wechselnder Hand wiederkehrt. Ein isoliert passender Name genügt dafür nicht.

## Nachrechnung

Python 3 und NumPy. In diesem Ordner mit dem entpackten Prüfpaket im Nachbarordner ausführen. Für die zusätzliche lateinische Gegenprobe dient das Repository cltk/lat_text_latin_library auf Stand 76229acaf02efd1964ac32009408a90b6f279758. Die übrigen Skripte benötigen nur das Prüfpaket. Die Bildkennungen stehen in yale.json, die Bildmerkmale in merkmale.txt. fetch.py lädt die Pflanzenansichten. Die Übergabe enthält keine Scans.

```bash
P=../Voynich_Pruefpaket/03_Skriptpaket
OPENBLAS_NUM_THREADS=1 python bilder.py "$P"
python eintraege.py "$P" /pfad/zu/lat_text_latin_library
python kontrolle.py "$P"
python rate.py "$P"
python drei.py "$P"
```

Die maßgeblichen Permutationswerte für Absatzanfänge liefert kontrolle.py. eintraege.py enthält zusätzlich eine vereinfachte Zufallsziehung und den Seitenbootstrap. Dessen vier Spalten sind Abstand 1 und 2 mit allen Tokens, dann Abstand 1 und 2 ohne Randtokens. Die Untersuchungen sind explorativ und nicht für Mehrfachtests korrigiert.
