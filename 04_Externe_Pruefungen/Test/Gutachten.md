# Gutachten zum Voynich-Prüfpaket von Meik

**Empfehlung – vor Veröffentlichung grundlegend überarbeiten.** Als empirische Arbeit über die Position von Zeichenfolgen ist das Projekt interessant. Die Schätzung 85:15 hat keine statistische Grundlage. Es fehlen definierte Alternativhypothesen, Vorwahrscheinlichkeiten und Wahrscheinlichkeiten der Daten unter diesen Hypothesen. Die 154 Runden nutzen wiederholt dasselbe Material. Sie liefern keine 154 unabhängigen Bestätigungen.

## Der stärkste Befund

In ZL3b bezeichnet „Token“ hier eine bereinigte Zeichenfolge zwischen sicheren Trennstellen. Currier A und B sind Textgruppen. Die Lautwerte von EVA-Zeichen sind unbekannt. Das Wort „Lautregel“ setzt die Deutung bereits voraus.

**Vorschlag für den Ergebnisteil**

> In den untersuchten Absatzzeilen der ZL3b-Umschrift hängt die Häufigkeit eines anlautenden EVA-q von der Endung des vorhergehenden Tokens ab. In Currier B folgt innerhalb einer Zeile auf -y in 2.919 von 8.886 Fällen ein q (32,85 %), auf -n, -r, -l oder -s in 676 von 8.967 Fällen (7,54 %). An fortlaufenden Zeilenumbrüchen derselben Seite sind die Anteile ähnlich (134/786 bzw. 107/648, also 17,05 % bzw. 16,51 %). Auch in Currier A schwächt sich der Unterschied ab. Dieser Befund beschreibt die Position von Zeichen in der Umschrift. Er lässt offen, wie der Text entstand und ob er sprachlichen Inhalt trägt.

### Direkter Vergleich statt zweier getrennter Signifikanztests

Zusatztest mit denselben Folgezeilen für beide Bedingungen. Nur Fortsetzungen mit mindestens zwei erhaltenen Tokens. Pro Bedingung wurde die Differenz der q-Anteile nach -y und nach -n/r/l/s berechnet. Die letzte Spalte zeigt die Differenz dieser Differenzen in Prozentpunkten. 5.000 Bootstrap-Stichproben auf Ebene der Seitenkennungen, Perzentilintervalle.

|Gruppe und Behandlung unsicherer Leerzeichen|innerhalb|über Umbruch|Rückgang [95 %]|
|---|---:|---:|---:|
|A zusammengezogen|8,90|0,06|8,85 [3,56 bis 14,07]|
|A getrennt|8,73|0,02|8,71 [3,41 bis 14,14]|
|B zusammengezogen|25,89|0,54|25,36 [21,52 bis 29,37]|
|B getrennt|25,74|0,64|25,10 [21,14 bis 28,89]|

Die kleinere Auswahl erklärt Abweichungen zum Ergebnisteil. A umfasst 115, B 89 Seitenkennungen. Das Intervall für den Umbrucheffekt selbst reicht bei B von −2,05 bis +2,99 Punkten, bei A von −4,82 bis +4,80. Kleine Effekte bleiben möglich. Der Test ist explorativ, weil q und die Endungsgruppen aus der Vorarbeit stammen. Benachbarte Seiten können abhängig sein. Als Replikation bieten sich ganze Lagen als Blöcke und eine zweite Umschrift an. Der Parser entfernt unlesbare Tokens und kann dadurch künstliche Nachbarschaften erzeugen. Zusätzlich nur unmittelbar lesbare Originalpaare prüfen.

**Befunde 1 und 3.** zeile.py reproduziert A 0,124/−0,002 und B 0,227/0,007 Bit. Gemessen wird letztes Zeichen gegen bis zu zwei Folgezeichen. Fünf globale Mischungen der Folgeseite der Paare ergeben die Korrektur. Mit 1.999 Mischungen erhalte ich A 0,1240/0,0002 und B 0,2267/0,0046. Einseitige Permutations-p-Werte am Umbruch 0,479 und 0,301. Mit der im Methodentext beschriebenen zeileninternen Tokenmischung erhalte ich innerhalb A 0,106 und B 0,210 Bit (je 499 Mischungen, p=0,002). Der Befund bleibt erhalten. Der negative korrigierte Wert entsteht durch Subtraktion. Die 17.853 Vergleichspositionen bei „sa“ in B berücksichtigen nur Vorgängerendungen mit mindestens 300 Vorkommen und schließen Zeilenenden ein. Insgesamt liegen 18.656 Binnenpaare vor. Die Formulierung „an jeder Zeile“ ist durch Gruppenmittel nicht gedeckt. Auch bedeutungstragende Texte können in syntaktischen oder metrischen Zeilen organisiert sein.

## Was die weiteren Tests leisten

**2 – Zusatznutzen des Vorgängertokens.** Die Originalfunktion ergibt A −0,294 bei 13 und B −1,351 bei 26 ausgewählten Präfixen. Gemessen wird die Änderung einer relativen Vorhersageverbesserung in Prozentpunkten zwischen zwei geglätteten Modellen. Ziel ist eine binäre Präfixvariante. Negative Werte können durch seltene Vorgänger und die Glättung entstehen. Der Test erfasst weder die gesamte Nachbarverteilung noch unmittelbar Grammatik oder Bedeutung. Auch ein bedeutungsvoller Text mit unabhängig gewählten Schreibvarianten könnte hier null erreichen.

Die 39 archivierten Werte in wpB.json stimmen einzeln exakt. Beim angegebenen Git-Stand erfüllen 63 XML-Dateien die Kriterien von wp_B.py, Minimum +2,25 (Tuareg-PART). Die Auswahl der 39 ist damit ungeklärt. Die Stichprobe zielt auf B mit 21.072 Tokens, A hat nur 9.841. Ganze Verse führen zu leichten Überschreitungen. Die Zahl der Dateien ist keine Zahl unabhängiger Sprachen.

In sandhi.py erfasst der Ausdruck für seg auch segmentation und damit XML-Metadaten bis zum Ende des ersten Verses. [a-z] zerlegt zudem manche Wörter. Nach XML-Parsing und Unicode-Buchstabenerkennung bei weiter entfernter Diakritik erfüllen 59 der 63 erneut geprüften Dateien die Mindestzahl von fünf Präfixen. Alle 59 bleiben positiv, Minimum +2,37. Das ist ein belastbarer Unterschied in dieser Aufgabe. Die übrigen Korpusdateien wurden für diese Sensitivitätsanalyse nicht neu ausgewählt. Für die Endfassung Präfixe ausschließlich im Trainingsanteil auswählen, nach Seiten bzw. Kapiteln trennen, Glättung intern wählen, A separat abgleichen und nichtbiblische Texte vergleichbarer Gattung hinzufügen. Die Ausnahmen in wp_B.py protokollieren. Gälisch und Manx liegen im abgerufenen Repository bereits vor. Die zusätzlichen festen Pfade im Skript können den Lauf abbrechen.

**4 – identische Nachbarn.** Exakte Erwartung je Zeile der Länge n ist die Summe von c(c−1)/n über die Tokenhäufigkeiten c. Das folgt durch Summieren der Paarwahrscheinlichkeiten an n−1 Stellen. A 75 beobachtet gegenüber 65,21 erwartet, Faktor 1,150 [0,942 bis 1,362]. B 164 gegenüber 149,54, Faktor 1,097 [0,933 bis 1,269]. 10.000 Seiten-Bootstraps. Bei Trennung unsicherer Leerzeichen sinken die Faktoren auf 1,068 und 0,983. Damit ist eine starke Unterrepräsentation unter diesem Nullmodell wenig plausibel. Exakte Gleichheit ist offen. Die Mischung hält den Zeilenwortschatz fest und kann eine Vermeidung bereits bei dessen Auswahl nicht erkennen. Sie zerstört auch die Randstruktur. Ein weiterer Test sollte die Randpositionen festhalten. Verse und physische Zeilen sind verschiedene Einheiten. Schon Indonesisch widerlegt „jeder natürliche Text“. Bei Ewe fällt der Faktor von 1,117 auf 0,222 nach Parserwechsel, bei Indonesisch bleibt er hoch (1,55). Bindestriche trennen etwa laki-laki in zwei Tokens. Sprachspezifische Tokenisierung dokumentieren.

**5 – lange Ketten.** Runde 141 wählt k je Text adaptiv und zählt bei 2k. Die 0 und 4 sind damit keine Zählung aller wiederkehrenden Wendungen. Überlappende Treffer können viele Positionen für eine einzige Formel liefern. k, tatsächliche Textlänge, unabhängige Fundstellen und Kurven über feste Längen berichten. Das Protokoll nennt nur 40.000 Zeichen für das Kauderwelsch. Bibelwiederholungen sind kein allgemeiner Sprachstandard.

**6 und 7 – Bilder.** kat2.py reproduziert −0,0128 bei Nullmedian −0,0067. Der einseitige Wert 0,98 aus 200 zyklischen Verschiebungen zählt Werte mindestens so groß wie den beobachteten. Er ist keine Wahrscheinlichkeit für fehlenden Bildbezug. Gemessen wird Ähnlichkeit nach grober Bildkategorie. Ein einzigartiger Pflanzenname kann perfekt zur Illustration passen und im Fließtext nie erscheinen. Eine Prüfung braucht unabhängig annotierte wiederkehrende Motive, vergleichbare Kontrollseiten und ausreichend Überschneidung zwischen Bildarten je Hand und Lage. kategorie.py trennt unsichere Leerzeichen anders als zeile.py.

**8 – der Faktor 1,8.** Bei B sinkt die rohe empirische gegenseitige Information von 6,056 auf 0,722 Bit, bei A von 7,064 auf 1,121. Nach jeweils eigener Mischkorrektur werden daraus B 0,145 und 0,255 sowie A 0,075 und 0,136. Beide Rohwerte sind bei vielen seltenen Kategorien stark verzerrt. Eine deterministische Reduktion kann nach der Datenverarbeitungsungleichung die tatsächliche gegenseitige Information nicht erhöhen. Der Quotient zweier unterschiedlich korrigierter Schätzer erlaubt keine Aussage, dass die Mitte bedeutungslos ist. Stattdessen auf zurückgehaltenen Seiten prüfen, ob Mittenglyphen bei gleichen Rändern die Vorhersage verbessern.

## Modellvergleich und Priorität

Runde 151 und maschine.py zeigen, dass REAL aus TE berechnet wird und zehn Zielgrößen die Parameterwahl bestimmen. Auch die Zeilenlängen kommen aus TE. Diese Hälfte dient der Validierung. Andere Kennwerte auf denselben Seiten sind ergänzende Diagnosen. T≈126 gegenüber 193 ist ein beschreibender Vergleich. Die Summe korrelierter quadrierter z-Werte ist keine kalibrierte Modellwahrscheinlichkeit. Das Protokoll nennt selbst z≈−8 bei p/f und 1,05 gegenüber 1,43 bei fast gleichen Nachbarn. Die Aussage „alle harten Befunde“ streichen. Außerdem stehen in Runde 151 für das Original 0,07 Bit über Umbrüche, in der Tabelle ≈0. metrics.py verbindet sogar aufeinanderfolgende Listen ohne Seiten- oder Absatzprüfung. Stichproben und Definitionen explizit trennen.

Für einen fairen Vergleich ganze Lagen vorab zurückhalten, allen Modellen dieselben Informationen und vergleichbaren Abstimmungsaufwand geben, mit und ohne vorgegebene Zeilenlängen testen und Streuung über Zufallsstarts berichten. Das Verfahren demonstriert eine mögliche Nachbildung unter Nutzung vorhandenen Wortmaterials. Historische Verwendung oder Überlegenheit über sämtliche publizierten Modelle folgt daraus nicht.

### Literatur und Quellen

- [Rozanova und Temerev, arXiv:2608.17096](https://arxiv.org/pdf/2608.17096), Volltext geprüft. Tabelle 4 behandelt Randkopplung, Tabelle 5 bereits fortlaufende Umbrüche (normalisierter Index −0,036). S. 13 nennt einen Restwert 0,013 am Umbruch. Dies ist ein anderer Index als die Bitwerte hier. Einen allgemeinen Erstanspruch zum Zeilenneustart streichen. Als mögliche Erweiterung bleibt der direkte A/B-Kontrast für q mit alternativer Segmentierung. Priorität dafür ist offen.
- Über das Literaturverzeichnis des Volltexts abgeglichen, ohne separate Originalprüfung: [E. M. Smith und M. Ponzi (2019), Glyph combinations across word breaks in the Voynich manuscript, Cryptologia 43(6), 466–485](https://doi.org/10.1080/01611194.2019.1596998). [Timm und Schinner (2020), 44(1), 1–19](https://doi.org/10.1080/01611194.2019.1596999). [Lisa Fagin Davis (2020), Manuscript Studies 5(1), 164–180](https://doi.org/10.1353/mns.2020.0011). [Gaskell und Bowern (2022), CEUR 3313, Paper 4](https://ceur-ws.org/Vol-3313/paper4.pdf). Currier im Seminarband von M. E. D’Imperio, S. 20–27 und 45–65. Für Zeilenfunktionen zusätzlich Vogt (2012) und Steckley & Steckley (2024) abgleichen.
- Vor Einreichung die Autorenzuordnung „Markelov“ zum Repository amarcus/voynich, die Publikationsdaten der übrigen Modelle und die Nutzungsrechte der Transkriptionen einzeln belegen. Ein Repository-Link allein klärt die Urheberschaft nicht.

## Prüfgrenzen und Nachrechnung

Gezielte Gegenprüfung der Hauptthesen. Keine vollständige Wiederholung aller 154 Runden, der 51-Sprachen-Vollversion, der Bildzuordnungen am Scan, der langen Ketten oder der Modelloptimierung. Keine unabhängige Zweittranskription und keine vollständige Prioritätsrecherche. Die beigefügten Skripte laden Teile des mitgelieferten Python-Codes. Nur mit dem geprüften Paket ausführen. Erforderlich sind Python 3, NumPy und das entpackte Paket. ZL3b SHA-256 8384ef2572444d076a9dfb22bb069808e331546832e0b456a4507adb376e7657.

```bash
git clone https://github.com/christos-c/bible-corpus.git bible
git -C bible checkout 44e5fca1bfb369a5da2ee23ebc6f421c88489c5c
P=Voynich_Pruefpaket/03_Skriptpaket
python audit.py "$P" > audit.txt
python lokal.py "$P" > lokal.txt
python bild.py "$P" > bild.txt
python audit.py "$P" bible/bibles > vergleich.txt
python robust.py "$P" bible/bibles > robust.txt
python xmlcheck.py "$P" bible/bibles > xml.txt
```

vergleich.txt enthält Datei, Präfixzahl, Endungswert, +Wort und Wiederholungen (beobachtet, erwartet, Faktor). xml.txt enthält Datei, Tokenzahl, Präfixzahl, Endungswert, +Wort und Faktor. robust.txt enthält zunächst die drei q-Kontraste mit Intervallen, danach Wiederholungsfaktoren für Verse und Neunerblöcke.
