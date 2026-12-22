# Voynich-Manuskript – Zusammenfassung der Forschung

Dec 22, 2026 · @Meik

## 1. Kurzfassung

*Fassung 4 (22.12.2026), überarbeitet nach vier externen Prüfungen und einer eigenen Schlussdurchsicht. Alle Änderungen stehen in Abschnitt 6.*

Zwischen dem 20. und 22. Dezember 2026 haben wir die Umschrift des Voynich-Manuskripts (Yale, Beinecke MS 408) in 157 dokumentierten Runden untersucht (die letzten drei arbeiten externe Prüfungen ein). Eine Übersetzung haben wir nicht gefunden. Die Runden nutzen wiederholt dasselbe Material; sie sind keine unabhängigen Bestätigungen. Belastbar sind vor allem Beschreibungen, **wie Zeichen in der Umschrift verteilt sind**.

**Belastbare Ergebnisse:**

1. **Endung steuert Anfang:** Innerhalb einer Zeile hängt der Anfang eines Tokens von der Endung des vorigen ab. Beispiel Currier B, strenge Auszählung: Auf ein Token mit Endung -y folgt in 34,8 % der Fälle eines mit q (2.580 von 7.412), nach -n, -r, -l oder -s in 8,0 % (593 von 7.404); in der Takahashi-Umschrift 32,0 % gegen 6,9 %. Ob das eine Lautregel ist, bleibt offen, denn die Lautwerte der Zeichen sind unbekannt.
2. **Am Zeilenumbruch fehlt dieser Zusammenhang:** Über fortlaufende Zeilenumbrüche derselben Seite liegen die q-Anteile nach -y und nach -n/r/l/s fast gleich (B, strenge Auszählung: 17,7 % gegen 17,4 %; Takahashi 14,5 % gegen 14,0 %). Der Rückgang des Unterschieds beträgt in B 25 Prozentpunkte (95 %-Intervall 21–29), in A 9 Punkte (4–14). Rozanova & Temerev (2026) messen am Umbruch bereits einen Wert knapp unter dem Unabhängigkeitswert (anderer Index); unser direkter q-Vergleich in zwei Umschriften ergänzt das.
3. **Das ganze Vorgängertoken bringt in unserer Vorhersageaufgabe nichts zusätzlich zu seiner Endung** (nach korrigierter Seitenzuordnung B −1,37, A −0,39; Takahashi B −1,15, A −1,21), während alle 59 auswertbaren Bibeltexte positiv liegen (Minimum +2,4). Der Test misst eine binäre Präfixvariante, nicht Grammatik oder Bedeutung im Ganzen.
4. **Schwache Vermeidung gleicher Nachbarn:** Unmittelbare Wiederholungen nehmen gegenüber Abstand 2–5 kaum ab (Δ zwischen −0,10 und +0,01 Prozentpunkten je nach Umschrift und Gruppe), während alle 71 bedeutungstragenden Vergleichstexte von Gaskell & Bowern deutlich negativ liegen (Mittel −1,1 bis −1,8). Das Ergebnis hängt aber von der Behandlung unsicherer Leerzeichen ab (ZL B bis −0,20); „gar keine Vermeidung“ ist zu stark.
5. Ein **Schreibverfahren** ohne vorgegebenen Inhalt (Wörter aus einem Vorrat wählen, abwandeln, aus nahen Zeilen abschreiben, an die vorige Endung anpassen, Zeilenrandregeln) bildet den q-Zusammenhang im Mittel nach. **Als Gesamterklärung ist es in dieser Fassung gescheitert:** Auf zurückgehaltenen Lagen erzeugt es systematisch zu wenige gleiche und fast gleiche Nachbarn und zu viele Zeilenenden auf -m (Folgeprüfung, Abschnitt 4).

**Einschätzung:** Die Befunde beschreiben eine zeilengebundene Regelmäßigkeit zwischen Wortende und Wortanfang und eine im Vergleich schwache Wiederholungsvermeidung. Sie sind mit einem regelhaft erzeugten Text ebenso vereinbar wie mit einer Schrift oder Verschlüsselung mit Inhalt; entscheiden lässt sich das damit nicht. Wir zeigen selbst eine Verschlüsselung mit echtem lateinischem Inhalt, die Befund 1 erfüllt (Naibbe-S). Eine Zahl wie „85:15“ geben wir nicht mehr an: Ohne festgelegte Alternativhypothesen und Wahrscheinlichkeiten hat sie keine statistische Grundlage.

**Möglicher eigener Beitrag** (Priorität noch zu klären): der direkte A/B-Vergleich des q-Kontrasts innerhalb der Zeile und am Umbruch mit Seiten-Bootstrap; der +Wort-Vergleich mit Bibeltexten; die Chiffre Naibbe-S als Nachweis, dass Befund 1 mit Inhalt vereinbar ist; das nachgebaute Schreibverfahren als dokumentiertes Negativergebnis.

## 2. Daten und Methoden

**Voynich-Text.** Grundlage ist die Umschrift im EVA-Alphabet (European Voynich Alphabet), hauptsächlich die Zandbergen-Landini-Transkription ZL3b im IVTFF-Format. Darin sind sichere Leerzeichen („.“) und unsichere Leerzeichen („,“) getrennt markiert, ebenso Seitenangaben: Bildart, Sprache nach Currier (A/B), Schreiber nach Lisa Fagin Davis und Lage. Ergänzend: die Takahashi-Umschrift und die Bildscans der Yale-Bibliothek (IIIF), um einzelne Stellen am Original zu prüfen.

**Vergleichstexte.**

- Bibeltexte aus dem frei verfügbaren bible-corpus (Christodouloupoulos & Steedman), je nach Test 39 bis 63 Dateien; Dateien sind keine unabhängigen Sprachen.
- Lateinische Listen- und Fachtexte aus der Latin Library: Apicius, Plinius’ Inhaltsverzeichnis, Notitia dignitatum, Hydatius, Isidor, Cato, Columella; Caesar als normale Prosa.
- Künstliche Texte: Timm-Schinner-Generator, die Naibbe-Chiffre (Greshko), das Abschreibmodell aus dem Repository amarcus/voynich („Markelov“), von Menschen frei erfundenes Kauderwelsch und die bedeutungstragenden Vergleichstexte von Gaskell & Bowern (2022).

**Die wichtigsten Messgrößen, einfach erklärt.**

- **Kopplung an der Wortgrenze:** Wie viel verrät die Endung eines Worts über den Anfang des nächsten (in Bit)? Abgezogen wird der Wert bei zufälliger Neuzuordnung der Wortpaare (zeile.py) bzw. bei Mischung innerhalb der Zeile (Kontrolle im Gutachten); Befund 1 nennt beide.
- **„Endung erklärt“ und „+Wort“:** Viele Voynich-Wörter gibt es mit und ohne Vorsilbe (qokedy/okedy). Wir sagen voraus, ob die Vorsilbe steht: einmal nur aus der Endung des vorigen Worts, einmal aus dem ganzen vorigen Wort. „+Wort“ ist, was das ganze Wort zusätzlich bringt (in % besserer Vorhersage, 5-fach kreuzvalidiert). In Sprachen ist es deutlich positiv, weil Bedeutung und Grammatik mitwirken.
- **Gleiche Nachbarn ×:** Wie oft stehen zwei gleiche Wörter direkt nebeneinander, geteilt durch die bei Zufallsreihenfolge erwartete Zahl? 1,0 heißt „wie Zufall“, unter 1 heißt „vermieden“. Der Faktor allein kann absolute Unterschiede verdecken. Ergänzend das Abstandsmaß Δ: Anteil gleicher Paare bei Abstand 1 minus Mittel bei Abstand 2–5 (negativ = vermieden).
- **Lange Ketten:** Wie oft kehrt eine lange Zeichenfolge wieder (Text ohne Leerzeichen, Länge je Text gleich geeicht)? Als Argument inzwischen zurückgezogen (Befund 5).
- **Zeilenrand-Effekte:** Wie verschieden sind Wortanfänge am Zeilenanfang und Wortenden am Zeilenende vom Rest der Zeile?
- **Markelovs 19 Kennwerte:** Das Bewertungssystem aus Markelovs Abschreibmodell (Wortlänge, Wiederholungen, Ähnlichkeit zur Zeile darüber, Zeilenränder u. a.); Gesamtabweichung T = Summe der quadrierten z-Werte, kleiner ist besser.

**Vorgehen.** Jede Idee wurde als nummerierte Runde mit Frage, Vorgehen, Ergebnis und Bewertung protokolliert (157 Runden). Ein unabhängiger Prüfbericht zu den Runden 1–118 wurde eingearbeitet (Runde 123), Fehler wurden in den Runden selbst korrigiert und vermerkt.

## 3. Die zentralen Befunde

### Befund 1: Die Endung steuert den Anfang des nächsten Tokens (Runden 119–122, 127, 132)

„Token“ meint hier eine bereinigte Zeichenfolge zwischen sicheren Trennstellen der ZL3b-Umschrift. In Currier B folgt innerhalb einer Zeile auf -y in 2.919 von 8.886 Fällen ein Token mit q (32,9 %), auf -n, -r, -l oder -s in 676 von 8.967 Fällen (7,5 %); in A 16,4 % gegen 7,5 % (ursprüngliche Seitenzuordnung; strenge Fassung und zweite Umschrift siehe Befund 3). Die gemischt-korrigierte Information zwischen letztem Zeichen und den ersten zwei Zeichen des Folgetokens beträgt innerhalb der Zeile B 0,227 und A 0,124 Bit. Mit zeileninterner Tokenmischung (wie in Abschnitt 2 beschrieben, 499 Mischungen) sind es B 0,210 und A 0,106 Bit (p = 0,002). Die Endungs- und Anfangsklassen ordnen sich weitgehend eindimensional (y, o gegen r, n, s). Wir hatten das als „Lautregel“ und Hiatus-Vermeidung gedeutet. Weil die Lautwerte der EVA-Zeichen unbekannt sind, ist das eine Deutung, kein Befund. Menschliches Kauderwelsch zeigte in einer früheren Messung mit anderem Maß kaum Kopplung (0,013 Bit gegen 0,12–0,16 Bit im Manuskript, Runde 126); diese Messung ist extern nicht nachgeprüft.

### Befund 2: Das ganze Vorgängertoken bringt nichts über seine Endung hinaus (Runden 120–122, 139)

Aufgabe: Vorhersage, ob ein Token mit einer bestimmten Vorsilbe steht (z. B. qokedy statt okedy). „+Wort“ ist die Veränderung der relativen Vorhersageverbesserung in Prozentpunkten, wenn statt der Endung das ganze Vorgängertoken genutzt wird. Voynich B −1,4 (26 Präfixe), A −0,3 (13). In einer Nachprüfung mit sauberem XML-Parsing liegen alle 59 Bibeltexte mit mindestens fünf Präfixen positiv (Minimum +2,4); unsere erste Auswertung hatte einen Parserfehler (Metadaten im ersten Vers) und wählte 39 von 63 möglichen Dateien. Grenzen: Negative Werte können durch seltene Vorgänger und die Glättung entstehen; Präfixe wurden nicht getrennt auf einem Trainingsteil ausgewählt; A hat weniger Text als die Vergleiche. Der Test erfasst eine binäre Präfixvariante, nicht Grammatik oder Bedeutung insgesamt. Auch ein bedeutungstragender Text mit unabhängig gewählten Schreibvarianten könnte hier null erreichen.

### Befund 3: Am Zeilenumbruch verschwindet der Zusammenhang (Runde 144, Gutachten-Zusatztest)

Über fortlaufende Zeilenumbrüche derselben Seite: Information B 0,0046 Bit (Permutations-p 0,30), A 0,0002 (p 0,48). q-Anteile nach -y gegenüber -n/r/l/s: B 17,0 % gegen 16,5 % (134/786, 107/648), A 15,2 % gegen 15,2 %. Direkter Vergleich auf denselben Folgezeilen, Seiten-Bootstrap (5.000): Der Unterschied der q-Anteile fällt in B um 25,4 Prozentpunkte (95 % 21,5–29,4), in A um 8,8 (3,6–14,1); das Ergebnis hängt nicht von der Behandlung unsicherer Leerzeichen ab. Der Umbrucheffekt selbst liegt in B zwischen −2,1 und +3,0 Punkten, kleine Effekte bleiben möglich. Zeilenanfänge und -enden haben eigene Formen (z. B. EVA-m: im Abschnitt Sterne/Rezepte, Schreiber 3, 21 % der Zeilenenden gegen 0,5 % sonst; über A und B insgesamt 11–18 % der Zeilenenden). **Priorität:** Rozanova & Temerev (2026, Tabelle 5, Abschnitt 3.3) messen am Umbruch bereits einen Index knapp unter dem Unabhängigkeitswert. Unser Beitrag ist allenfalls der direkte A/B-q-Kontrast. Deutung: Der Befund hängt an der physischen Zeile; auch bedeutungstragende Texte können allerdings in syntaktischen oder metrischen Zeilen organisiert sein.

**Replikation (Folgeprüfung).** Strenge Fassung: nur ausdrücklich zugeordnete Seiten, direkt benachbarte lesbare Tokens an sicheren Trennstellen, Umbrüche nur zwischen fortlaufend nummerierten Zeilen derselben Seite ohne Absatzneustart, kein Überbrücken unlesbarer Stellen. q-Anteil nach -y gegenüber -n/r/l/s: B innerhalb 34,8 % gegen 8,0 % (2.580/7.412 und 593/7.404), über den Umbruch 17,7 % gegen 17,4 % (101/570 und 79/453); A innerhalb 17,2 % gegen 7,5 %, über den Umbruch 16,3 % gegen 16,0 %. **Zweite Umschrift (Takahashi), B:** innerhalb 32,0 % gegen 6,9 %, über Zeilen 14,5 % gegen 14,0 %. Die Richtung ist damit in zwei Umschriften bestätigt. Beide sind Beobachtungen desselben Gegenstands, keine unabhängigen Manuskripte.

### Befund 4: Schwache Vermeidung gleicher Nachbarn (Runden 146, 148, 149)

Exakte Erwartung je Zeile der Länge n: Summe von c(c−1)/n über die Tokenhäufigkeiten c. Voynich A 75 beobachtet gegen 65,2 erwartet, Faktor 1,15 (95 % Seiten-Bootstrap 0,94–1,36); B 164 gegen 149,5, Faktor 1,10 (0,93–1,27). Werden unsichere Leerzeichen als Trennung gezählt: 1,07 bzw. 0,98.

| Text | Faktor |
| --- | --- |
| Voynich A / B | 1,15 / 1,10 |
| die meisten Bibeltexte | 0,0–0,4 |
| Indonesisch (Verdopplung mit Bindestrich) | 1,5 |
| Lateinische Listen (Rezepte, Namen, Ämter, Glossar) | 0,00–0,26 |
| Latein/Italienisch in Silben oder Buchstaben zerlegt | 0,2–0,5 |

Grenzen: Das Nullmodell hält den Zeilenwortschatz fest und erkennt keine Vermeidung bei der Wortauswahl; es zerstört die Randstruktur. Bibelverse sind andere Einheiten als physische Zeilen; die Ergebnisse hängen von der Tokenisierung ab (Ewe fällt nach Parserwechsel von 1,12 auf 0,22). „Jeder natürliche Text vermeidet“ ist widerlegt (Indonesisch).

**Dritte Prüfung, Abstandsmaß Δ** (Anteil gleicher Paare bei Abstand 1 minus Mittel bei Abstand 2–5, in 60er-Blöcken; negativ = Vermeidung):

| Quelle | Blöcke | Δ | 95 % (Seiten-Bootstrap) |
| --- | --- | --- | --- |
| ZL3b A | 113 | −0,048 | −0,277 bis +0,186 |
| ZL3b B | 305 | +0,006 | −0,130 bis +0,150 |
| Takahashi A | 138 | −0,004 | −0,223 bis +0,218 |
| Takahashi B | 346 | −0,099 | −0,248 bis +0,054 |

Alle 71 bedeutungstragenden Dateien von Gaskell & Bowern liegen negativ (historisch −1,31, modern −1,09, Kunstsprachen −1,80); 13 von 38 menschlichen Fantasietexten liegen bei null oder darüber. Bei Ausschnitten von 3.000 Formen erreichen nur 4 von 1.780 Vergleichsausschnitten Δ ≥ 0 (u. a. die italienische Genealogie „Abramo generò Isacco, Isacco generò Giacobbe“), beim Manuskript 4 von 8. Indonesisch kehrt sich um, sobald Bindestriche entfernt werden (+1,0 → −1,0). Werden unsichere Leerzeichen getrennt, sinkt ZL B auf −0,13 bzw. −0,20 (95 % −0,39 bis −0,01). **Spiegelfolgen A B B A** (z. B. f42r.21 „shol chol chol shol“, f76r.29 „qokar shedy shedy qokar“, selbst in ZL3b nachgesehen): 7 Fälle; unter freier Mischung selten, aber bei festgehaltenen Doppelungen und Zeilenrändern in 8 % der Zufallsläufe ebenso häufig, also kein fester Rahmen.

### Befund 5: Weitgehend zurückgezogen: wenige lange wiederkehrende Zeichenketten (Runde 141)

Bei adaptiv gewählter Kettenlänge k und Zählung bei 2k: Voynich A 0, B 4; Bibeltexte 501–979; Timm 12; Naibbe 4; Kauderwelsch 293 (bei nur 40.000 Zeichen). Diese Zahlen sind keine Zählung aller wiederkehrenden Wendungen, überlappende Treffer können eine einzige Formel vielfach zählen, und Bibeltexte sind besonders formelhaft. Vor einer Veröffentlichung: Kurven über feste Längen, unabhängige Fundstellen und nichtbiblische Vergleichstexte.

**Folgeprüfung mit einheitlicher Länge (24 Zeichen, je 50.000 Zeichen):** Voynich A 0, B 4, Isidor (Pflanzenbuch) 7, Columella Buch 12: 8, Caesar 112. Bei 20 Zeichen liegt Isidor mit 33 sogar unter B (45). Der große Abstand zu den Bibeltexten ist also vor allem ein **Gattungseffekt** formelhafter Texte. Gegenüber Fach- und Pflanzentexten ist das Manuskript nicht auffällig. Als Argument gegen Inhalt taugt dieser Befund nicht mehr.

### Befund 6 und 7: Kein Nachweis eines Bildbezugs mit groben Maßen (Runden 140, 153, 154)

Beschriftungen kommen nur zu 41 % im Fließtext vor und sind nicht stärker an ihre Seite gebunden als gewöhnliche Wörter. Seiten gleicher grober Bildart sind bei gleichem Schreiber und Lagenabstand nicht ähnlicher (Effekt −0,013, Nullmedian −0,007). Das ist **kein Beleg für fehlenden Bildbezug**: Ein einmaliger Pflanzenname kann perfekt zum Bild passen und im Text nie erscheinen. Ein echter Test bräuchte unabhängig bestimmte, wiederkehrende Motive und vergleichbare Kontrollseiten.

**Dritte Prüfung, Bildmerkmale:** Auf 45 Pflanzenseiten (Hand 1, Currier A) wurden vor der Rechnung drei Bildmerkmale notiert (blaue obere Pflanzenteile, feine Wurzelbündel, Rosette; subjektiv, ein Beurteiler). Wortschatz-Ähnlichkeit zu Seiten mit demselben Merkmal in anderen Lagen: AUC 0,45–0,63 (0,5 = Zufall), p 0,20–0,64, in beiden Umschriften ähnlich. Kein übertragbarer Zusammenhang; „feine Wurzeln“ höchstens ein Kandidat. Absatzanfänge in den Sternseiten (f58, f103–f116) zeigen keine titelartige Wiederholung (p ≈ 0,22). Benachbarte Zeilen desselben Absatzes teilen mehr Formen als Zeilen über Absatzgrenzen (Abstand 1: 0,74 % gegen 0,43 %, 22 von 25 Seiten); lateinische Rezepttexte zeigen ähnliche Effekte, ein Beleg für oder gegen Inhalt ist das nicht.

### Zurückgezogen: „Nur Anfang und Ende wirken“ (früher Befund 8, Runde 152)

Wir hatten aus dem Quotienten 1,8 zweier unterschiedlich korrigierter Schätzer geschlossen, die Wortmitte sei für den Nachbarn bedeutungslos. Das ist methodisch nicht haltbar: Eine Reduktion des Tokens auf seine Ränder kann die tatsächliche Information nicht erhöhen (Datenverarbeitungsungleichung), und die rohen Schätzer sind bei vielen seltenen Tokens stark verzerrt. Sauber wäre ein Test auf zurückgehaltenen Seiten, ob Mittelzeichen bei gleichen Rändern die Vorhersage verbessern.

## 4. Modelle im Vergleich

Alle drei Modelle wurden auf demselben Textstück geprüft: Sprache B, Schreiber 3, Abschnitt „Sterne/Rezepte“, je zur Hälfte Trainings- und Testteil (Testteil 5.496 Wörter, gleiche Zeilenlängen).

**Naibbe-S (mit Inhalt, eigene Erweiterung).** Grundlage ist die Naibbe-Chiffre von Greshko: Ein lateinischer Text (Plinius) wird Buchstabe für Buchstabe bzw. paarweise per Würfel- und Kartenzufall in voynich-artige Wörter umgesetzt. Wir haben nur eine Regel ergänzt: Unter gleichwertigen Schreibvarianten wählt der Schreiber bevorzugt die, die zur vorigen Endung klingt; an jedem Zeilenanfang beginnt er neu. Der Inhalt bleibt vollständig entschlüsselbar („ipomiferae arbores quaeque mitioribus sucis …“). Naibbe-S trifft die Kopplung und q-Regel fast genau, vermeidet aber gleiche Nachbarn (×0,46) und zeigt keine Themennähe zwischen Zeilen.

**Abschreibmodell „Markelov“ (ohne Inhalt).** Veröffentlichtes Modell aus dem Repository github.com/amarcus/voynich (in unseren Unterlagen „Markelov“ genannt; die Urheberschaft ist vor einer Veröffentlichung zu belegen). Ein Schreiber schreibt aus einer Vorlage ab und wandelt ab (17 Parameter). Wir haben es auf dem Trainingsteil an Sprache B angepasst, auch mit einer zusätzlichen q-Regel. Es trifft lokale Ähnlichkeit und Wiederholungen, erzeugt die Endungs-Anfangs-Kopplung aber kaum (0,04–0,07 statt 0,30 Bit).

**Nachgebautes Schreibverfahren („Maschine“, ohne Inhalt).** Zeile für Zeile werden pro Tokenstelle 6 Kandidaten gezogen: aus dem Wortvorrat des Trainingsteils oder zu einem kleinen Anteil aus den letzten Zeilen, oft leicht abgewandelt (k↔t, e↔ee, ch↔sh, a↔o, -dy↔-y, -aiin↔-ain↔-ar …). Gewählt wird der Kandidat, dessen Anfang am besten zur vorigen Endung passt. Am Zeilenanfang wird oft s, y, d, p oder t vorangestellt, am Zeilenende oft -m gesetzt.

**Korrektur:** In der ersten Fassung wurden die Parameter der Maschine an Kennwerten des Testteils eingestellt. Der Vergleich war deshalb nicht fair. Neu: Einstellung ausschließlich am Trainingsteil (60 Parametersets, 10 Kennwerte), danach einmalige Prüfung am Testteil mit 6 Zufallsstarts. Die Zeilenlängen werden in beiden Teilen vorgegeben.

| Kennwert (Testteil) | Original | Maschine (Mittel ± Streuung) | Markelov | Naibbe-S |
| --- | --- | --- | --- | --- |
| Kopplung in der Zeile (Bit) | 0,297 | 0,224 ± 0,007 | 0,042–0,069 | 0,213 |
| q nach -y / nach -n,r,l,s (%) | 33,4 / 8,3 | 29,9 / 7,4 | 21–31 / 13–19 | 30 / 9 |
| Endung erklärt | 11,1 | 7,2 ± 2,5 | 0,6–5,0 | 6,0–7,9 |
| +Wort | −1,3 | −2,2 ± 0,8 | −2,0 bis −2,5 | +0,2 bis +0,6 |
| gleiche Nachbarn × | 1,14 | 1,13 ± 0,21 | 1,05–1,21 | 0,46 |
| Wort in Zeile darüber × | 1,47 | 1,24 ± 0,02 | 1,07–1,13 | 0,93 |
| Einmalwörter | 0,243 | 0,206 | 0,19–0,20 | 0,25 |
| Markelovs 19 Kennwerte, T (kleiner = besser) | – | 168,5 | 193–195 | 287–362 |

**Deutung.** T ist eine Summe korrelierter quadrierter z-Werte, also ein beschreibender Vergleich, keine Modellwahrscheinlichkeit. Die Maschine liegt bei sauberer Trennung näher am Original als die anderen Modelle, verfehlt aber mehrere Kennwerte deutlich: p/f am Absatzanfang (z −7,6, nicht modelliert), Kopplung (−6,5), Zeilenränder (−5,2), fast gleiche Nachbarn (1,05 statt 1,43). Sie nutzt den Wortvorrat des Manuskripts und zeigt damit eine **mögliche Nachbildung**, weder die historische Entstehung noch eine Überlegenheit über sämtliche veröffentlichten Modelle. Für einen fairen Vergleich wären ganze Lagen vorab zurückzuhalten und allen Modellen gleiche Informationen und gleicher Abstimmungsaufwand zu geben. Naibbe-S zeigt umgekehrt: Befund 1 allein schließt Inhalt nicht aus.

**Folgeprüfung auf zurückgehaltenen Lagen (unabhängig gerechnet).** Die Fassung aus Runde 151 (feste Parameter) wurde je Currier-Gruppe auf drei Blöcken ganzer Lagen geprüft: Jeder Block diente einmal als Prüfmaterial, Wortvorrat, Häufigkeiten, Übergänge und Zeichenmodell kamen aus den anderen beiden. 12 Zufallsstarts je Block und Variante, 288 simulierte Texte. Mittel über die Blöcke:

| Gruppe und Verfahren | q-Differenz (Punkte) | Zeilenende auf m % | gleiche Nachbarn % | fast gleiche Nachbarn % | Top-10-Formen % |
| --- | --- | --- | --- | --- | --- |
| A Original | 8,85 | 11,43 | 0,91 | 3,34 | 14,95 |
| A Maschine | 9,92 | 32,01 | 0,27 | 1,16 | 11,15 |
| A ohne Abwandlung | 9,65 | 31,74 | 0,46 | 1,38 | 13,30 |
| A Zufall aus Häufigkeiten | −0,05 | 3,44 | 0,46 | 1,52 | 14,51 |
| B Original | 24,18 | 17,60 | 0,86 | 2,98 | 15,90 |
| B Maschine | 28,44 | 32,01 | 0,22 | 1,20 | 9,50 |
| B ohne Abwandlung | 28,88 | 32,39 | 0,34 | 1,56 | 13,37 |

In allen sechs Blöcken lagen sämtliche Läufe bei gleichen und fast gleichen Nachbarn **unter** dem Original und bei Zeilenenden auf -m **darüber**. Die q-Differenz traf nur in zwei Blöcken. Auch auf dem ursprünglichen Testteil (20 Läufe): gleiche Nachbarn 0,25 % statt 0,93 %, fast gleiche 1,49 % statt 3,55 %, Zeilenende -m 33,3 % statt 25,4 %; die q-Differenz trifft (25,2 gegen 25,1). Der q-Erfolg kommt aus der gelernten Auswahlregel, nicht aus der Abwandlung.

**Zwei Fehler in unserem Modell bzw. Maß:** (1) Das Zeilenende -m wird doppelt bevorzugt, einmal bei der Kandidatenwahl und einmal durch die nachträgliche Regel. (2) Unser Wiederholungsfaktor (beobachtet/erwartet) verdeckt, dass das Modell in absoluten Zahlen viel weniger Wiederholungen erzeugt: Hat die Zeile weniger doppelte Wörter, sinkt auch der Nenner. Künftig beide Größen berichten.

**Folgerung:** Diese Modellversion ist als gemeinsame Erklärung gescheitert. Ob eine verbesserte Version trägt, ist offen; die Inhaltsfrage berührt das nicht. Ein Verfahren, das den Wortvorrat des Originals nutzt, übernimmt bereits Struktur aus ihm.

## 5. Geprüfte und verworfene Ansätze

Viele Ideen haben wir ernsthaft verfolgt und mit Zufallsvergleichen geprüft. Keine hielt stand. Sie sind hier aufgeführt, weil auch negative Ergebnisse anderen Zeit sparen.

| Ansatz | Ergebnis | Runden |
| --- | --- | --- |
| Direkte Lesung als Latein, Italienisch u. a. (Buchstabe für Buchstabe, Wortabgleiche) | Treffer nicht häufiger als bei Zufallszuordnungen | frühe Runden, 134–135 |
| Wörter als Zahlen (Endungen als Stellenwerte) | keine stabile Zahlenstruktur | frühe Runden |
| Sternzeichen-Seiten: Monats- oder Zeichennamen in den Ringen | keine Namen erkennbar | 133 |
| Randspalte auf f49v als Planeten, Planetenstunden, Register oder Tonleiter (Hexachord) | Struktur „Galgenzeichen + 5 + 1“ real (p ≈ 0,003), aber keine der Deutungen passt | 105–117 |
| Seltene Zeichen auf Astro-Seiten als Anker | Zufallsniveau (p ≈ 0,27) | 106–107 |
| Verdeckte Unterschrift im Scan (Pseudo-Multispektral) | nichts gefunden | 108 |
| Sternbeschriftung „doaro“ = „tauro“ (Stier) | Scan liest klar d-o-a-r-o; „aro“ steht im Tierkreis nur auf den Stier-Seiten, aber nach Korrektur für Mehrfachtests nicht signifikant | 133, 136–137 |
| Gedankenexperiment „oa“ = „au“ (tauro, auro) | intern stimmig, aber nur zwei nachträglich passende Lesungen | 138 |
| Abgleich von 76 Sternbeschriftungen mit 96 Stern-/Planetennamen bzw. 217 Gefäßbeschriftungen mit 165 Arzneinamen | 6–7 bzw. 12–14 Treffer, Zufall 2–8 bzw. 6–14 | 134–135 |
| Leerzeichen sind falsch gesetzt, eigentliche Einheiten liegen darüber | nicht gestützt: B-Wörter verhalten sich als geschlossene Blöcke | 129–130 |
| Text ist eine Lautschrift echter Sprache | nicht gestützt; die zeilengebundene Regel spricht eher für einen Schreibvorgang, schließt Vers- oder Eintragszeilen aber nicht aus | 141, 144 |
| Inhalt als Liste (Zutaten, Namen) statt Sätzen | antike lateinische Listen vermeiden Wiederholungen ebenfalls; mittelalterliche Listen nicht geprüft | 148 |
| Sprache mit grammatischer Verdopplung | Indonesisch passt bei Wiederholungen nur, wenn Bindestriche trennen, und scheitert an +Wort | 150 |
| Spiegelverkehrt lesen | ändert die Statistik nicht; Abhängigkeit läuft klar von links nach rechts (vorwärts 15,2 gegen rückwärts 2,5) | 131, 152 |
| Wortwahl spiegelt Bildart | kein nachweisbarer Effekt (grobe Bildarten, drei Bildmerkmale); kein Beleg für fehlenden Bezug | 153 |

**Große Zeichen.** Das Manuskript kennt keine Groß-/Kleinschreibung. Die hohen „Galgenzeichen“ p und f stehen aber fast nur in der ersten Zeile eines Absatzes (50 p-Zeichen je 100 Absatz-Eröffnungswörter, unter 1,5 je 100 Wörter in anderen Zeilen). Sie wirken wie Initialen oder Rubriken, nicht wie Buchstaben des laufenden Texts (Runde 152).

## 6. Grenzen, Korrekturen und offene Fragen

**Grenzen.**

- Die Runden nutzen wiederholt dasselbe Material. Viele Tests sind explorativ, weil Kenngrößen (z. B. q, die Endungsgruppen) aus der Vorarbeit stammen. Benachbarte Seiten sind nicht unabhängig.
- Die Vergleichssprachen sind Bibelübersetzungen; Verse sind andere Einheiten als physische Zeilen, Bibeltexte sind formelhaft, und Dateien sind keine unabhängigen Sprachen. Die Ergebnisse hängen von der Tokenisierung ab.
- Mittelalterliche Kräuter- und Rezeptlisten waren nicht als Rohtext verfügbar; geprüft wurde mit antiken lateinischen Listen.
- Die Hauptergebnisse beruhen auf ZL3b; Befunde 1–3 wurden in der Takahashi-Umschrift wiederholt. Der Parser entfernt unlesbare Tokens und kann dadurch künstliche Nachbarschaften erzeugen. Ganze Lagen als Bootstrap-Blöcke stehen für die Zeilenbefunde noch aus.
- Die Bildarten sind grob; fehlende Effekte sind kein Beleg für fehlenden Bildbezug.
- Wir geben keine Zahl für „Inhalt ja/nein“ an. Dafür fehlen festgelegte Alternativhypothesen, Vorwahrscheinlichkeiten und die Wahrscheinlichkeit der Daten unter jeder Hypothese.

**Korrekturen nach dem externen Gutachten (22.12.2026).** Ein Gutachten mit eigener Nachrechnung hat die Hauptthesen gezielt geprüft. Ergebnis und Änderungen:

- **Bestätigt:** Kopplungswerte innerhalb und über Zeilen (exakt reproduziert, mit 1.999 Mischungen und zeileninterner Mischung); q-Kontrast mit Seiten-Bootstrap; +Wort-Werte (die 39 archivierten Werte exakt; nach Parserkorrektur 59 von 63 Bibeltexten positiv); Wiederholungszählungen; Bildart-Test.
- **Zurückgezogen:** die Gewichtung „85:15“; Befund 8 (Faktor 1,8, methodisch nicht haltbar); der Erstanspruch zum Zeilen-Neustart (bei Rozanova & Temerev 2026 bereits mit anderem Index gezeigt); „jeder natürliche Text vermeidet Wiederholungen“; „die Maschine trifft alle harten Befunde“ und „besser als alle veröffentlichten Modelle“.
- **Korrigiert:** Die Maschine war am Testteil eingestellt worden; neu am Trainingsteil eingestellt und am Testteil geprüft (T 168,5 statt 125,7). Parserfehler in sandhi.py („seg“ traf auch „segmentation“). Der Begriff „Lautregel“ ist als Deutung gekennzeichnet. Der p-Wert 0,98 im Bildtest ist kein Beleg für fehlenden Bildbezug. metrics.py verbindet aufeinanderfolgende Zeilen ohne Seitenprüfung; für Umbruchwerte gilt nur zeile.py.

**Zweite Folgeprüfung (22.12.2026), unabhängig gerechnet:**

- **Bestätigt:** Zeilenbefund in strenger Fassung und in der Takahashi-Umschrift (Befund 3). +Wort mit korrigierter Zuordnung A −0,39, B −1,37; Takahashi A −1,21, B −1,15. Wiederholungsfaktor A 1,15, B 1,10.
- **Neu gefundener Fehler:** In zeile.py und sandhi.py übernahm eine Seite ohne Sprachangabe die Sprache der vorigen Seite. Dadurch zählten 36 Tokens auf f65v zu A und 346 Tokens auf acht Seiten (u. a. f67–f69) zu B. Bereinigt: A 9.805, B 20.726 Tokens; alle Richtungen bleiben.
- **Zurückgezogen:** Befund 5 als Argument (Gattungseffekt, siehe dort); die Maschine als Gesamterklärung (siehe Abschnitt 4).
- **Offen:** Bei gleichem Anfang und gleicher Endung zeigen rechte Nachbarn in B einen Hinweis auf zusätzliche Ähnlichkeit (einseitig p ≈ 0,009 bzw. 0,016, explorativ, ohne Korrektur für Mehrfachtests). „Allein die Endung zählt“ ist damit nicht belegt.

**Dritte und vierte Prüfung (22.12.2026):** Bildmerkmal-Test und Absatzstruktur ohne Hinweis auf Inhalt oder dessen Fehlen; neues Abstandsmaß Δ mit Gaskell-&-Bowern-Vergleichsdaten bestätigt eine im Vergleich schwache Wiederholungsvermeidung, zeigt aber deutliche Abhängigkeit von der Segmentierung; Spiegelfolgen A B B A sind durch Lage der Doppelungen und Zeilenränder weitgehend erklärbar. Alle Prüfungen samt Skripten liegen im Gesamtpaket der Gegenprüfung.

Frühere Korrekturen: Ein erster Prüfbericht zu den Runden 1–118 hatte bereits Überzeichnungen aufgedeckt, etwa „alle 5 Sprachgesetze“ (richtig: 3 von 5) und einzelne p-Werte (Runden 8, 99, 113). Alle Korrekturen sind im Protokoll vermerkt.

**Offene Fragen und nächste Schritte.**

1. Befund 1–3 mit Lagen-Bootstrap und weiteren Umschriften; nur unmittelbar lesbare Originalpaare.
2. +Wort mit Präfixauswahl nur im Trainingsteil, intern gewählter Glättung und nichtbiblischen Vergleichstexten vergleichbarer Gattung.
3. Wiederholungstest mit festgehaltenen Randpositionen; Tokenisierung je Sprache dokumentieren.
4. Lange Ketten als Kurven über feste Längen mit unabhängigen Fundstellen.
5. Bildbezug mit unabhängig bestimmten, wiederkehrenden Motiven.
6. Woher kommt der Grundwortschatz? Warum ist die Kopplung in A so viel schwächer als in B?

## 7. Nachvollziehen: das Skriptpaket

Alle Zahlen dieser Zusammenfassung lassen sich mit dem Paket **Voynich\_Gesamtarchiv.zip** nachrechnen (13,9 MB; eigene Skripte, alle externen Prüfungen, beide Dokumente).

**Inhalt.**

- `skripte/`: alle Python-Skripte, nach Arbeitsordnern sortiert. Im README ist jede Runde ihrem Skript zugeordnet.
- `daten/`: die beiden Umschriften mit SHA-256-Prüfsummen (ZL3b, Takahashi).
- `ergebnisse/`: Zwischenergebnisse, u. a. die 8 von der „Maschine“ erzeugten Texte und die Markelov-Läufe.
- `bilder/`: Bildauswertungen zu f49v.
- `einrichten.sh`: holt die externen Quellen per git (mit festen Commits) und passt die Pfade an.

**In drei Schritten.**

1. Paket entpacken, dann `bash einrichten.sh /pfad/zum/arbeitsordner` ausführen (benötigt git, Python 3.10+, numpy, pandas).
2. In den Arbeitsordner wechseln.
3. Das Skript zum gewünschten Befund starten, z. B. `cd work9 && python3 zeile.py` für Befund 3, Zusammenhang am Zeilenumbruch (unter einer Minute) oder `cd work8 && python3 wp_B.py` für +Wort gegen Bibeltexte bei gleicher Textmenge (etwa 20 Minuten; enthält den in Abschnitt 6 genannten Parserfehler, die korrigierte Fassung ist xmlcheck.py aus dem Gutachten). Die vollständige Tabelle Befund → Befehl steht im README.

**Hinweise.** Die Skripte sind Forschungscode, nicht poliert; sie wurden so benutzt, wie sie im Paket liegen. Zufallsstartwerte sind fest gesetzt. Bekannte Fehler (Sprachzuordnung bei Seiten ohne $L, Bibel-Parser, doppelte -m-Bevorzugung) sind im README beschrieben; korrigierte Auswertungen liegen bei den externen Prüfungen. Gälisch und Manx liegen laut Gutachten bereits im bible-corpus vor. Das vollständige Protokoll aller 157 Runden mit Frage, Vorgehen, Ergebnis und Bewertung liegt im Dokument „Voynich-Manuskript – Forschungsprotokoll“.

## 8. Veröffentlichung: Optionen und Empfehlung

| Weg | Was es bringt | Aufwand | Risiko |
| --- | --- | --- | --- |
| Vorab-Prüfung durch 1–2 Fachleute (z. B. Rozanova & Temerev, deren Arbeit zur Wortgrenze wir fortführen; Lisa Fagin Davis; Claire Bowern) | Fehler finden, bevor es öffentlich wird; Glaubwürdigkeit | gering | Antwort ungewiss |
| GitHub-Repository mit Skripten + Zenodo-Archiv (DOI) | dauerhaft, zitierbar, frei nachrechenbar | gering | keines |
| Beitrag im Fachforum voynich.ninja | schnelle, kundige Rückmeldung der Community | gering | harte Kritik, Ideen-Übernahme ohne Nennung |
| Preprint (arXiv, cs.CL) | wissenschaftliche Sichtbarkeit | hoch (englischer Aufsatz, Fachempfehlung nötig) | Ablehnung bei Moderation |

**Empfehlung, in dieser Reihenfolge:**

1. **Englische Fassung** dieser Zusammenfassung erstellen (Kurzbericht, 4–6 Seiten) und die bekannten Code-Fehler beheben und die Zeilenbefunde mit dem korrigierten Code einmal vollständig neu rechnen.
2. **Vorab-Prüfung**: den Kurzbericht mit Paket an 1–2 Fachleute schicken, mit der Bitte um kritische Durchsicht.
3. **GitHub + Zenodo** veröffentlichen (Lizenzvorschlag CC BY 4.0 für Text und Auswertungen, MIT für eigenen Code; fremde Daten nur verlinken).
4. **Forumsbeitrag** auf voynich.ninja mit Link auf den DOI.

**Formulierung.** Wir sollten zurückhaltend schreiben: „In zwei Umschriften hängt ein anlautendes EVA-q innerhalb der Zeile von der Endung des vorigen Tokens ab, über Zeilenumbrüche kaum; ob der Text Inhalt trägt, bleibt offen“, nicht „Das Manuskript ist entschlüsselt“ oder „Das Manuskript ist ein Fake“. Offen und knapp sollte auch erwähnt werden, dass die Analysen KI-gestützt durchgeführt wurden. Alle Schritte gehen erst nach Meiks ausdrücklicher Entscheidung nach außen.

## 9. Quellen

**Manuskript und Umschriften**

- Yale University, Beinecke Rare Book & Manuscript Library, MS 408 (Scans über IIIF, collections.library.yale.edu).
- Zandbergen, R. & Landini, G.: Transkription ZL3b (IVTFF), bezogen über github.com/lrozanova/voynich-units.
- Takahashi-Umschrift, bezogen über github.com/chirila/Voynich-public (Lindemann & Bowern).
- Davis, L. F. (2020): How Many Glyphs and How Many Scribes? Digital Paleography and the Voynich Manuscript. Manuscript Studies 5(1), 164–180, doi:10.1353/mns.2020.0011. Schreiberzuordnung.
- Currier, P. (1976): Unterscheidung der Sprachen A und B, in: M. E. D’Imperio (Hrsg.), New Research on the Voynich Manuscript: Proceedings of a Seminar, S. 20–27 und 45–65.

**Fachliteratur, an die wir anknüpfen**

- Rozanova, L. & Temerev, A. (2026): A Glyph Is Not a Letter, a Token Is Not a Word, a Space Is Not a Space: What the Units of Voynichese Are Not. arXiv:2608.17096 (cs.CL).
- Smith, E. M. & Ponzi, M. (2019): Glyph combinations across word breaks in the Voynich manuscript. Cryptologia 43(6), 466–485, doi:10.1080/01611194.2019.1596998.
- Timm, T. & Schinner, A. (2020): A possible generating algorithm of the Voynich manuscript. Cryptologia 44(1), 1–19, doi:10.1080/01611194.2019.1596999.
- Gaskell, D. E. & Bowern, C. L. (2022): Gibberish after all? Voynichese is statistically similar to human-produced samples of meaningless text. International Conference on the Voynich Manuscript 2022 (University of Malta), CEUR Workshop Proceedings 3313, Paper 4. Daten: github.com/danielgaskell/voynich.
- Greshko: Naibbe-Chiffre, github.com/greshko/naibbe-cipher.
- Abschreibmodell „Markelov“, github.com/amarcus/voynich (Urheberschaft vor Einreichung belegen). Für Zeilenfunktionen zusätzlich abzugleichen: Vogt (2012); Steckley & Steckley (2024).

**Vergleichstexte**

- Christodouloupoulos, C. & Steedman, M. (2015): A massively parallel corpus: the Bible in 100 languages. Language Resources and Evaluation 49. Daten: github.com/christos-c/bible-corpus.
- The Latin Library, bezogen über github.com/cltk/lat\_text\_latin\_library.
- British Library, Harley MS 978, f. 14 (Vergleich zur Tonleiter-Hypothese, Runde 114–117).

**Eigene Unterlagen**

- Voynich-Manuskript – Forschungsprotokoll (157 Runden).
- Skriptpaket Voynich\_Gesamtarchiv.zip.

*Hinweis: Bibliografische Angaben vor einer Veröffentlichung bitte noch einmal prüfen; Titel und Autoren von Rozanova & Temerev sowie Gaskell & Bowern sind am Original geprüft. Seitenzahlen und DOIs zu Smith & Ponzi, Timm & Schinner, Davis und Currier stammen aus dem externen Gutachten (über das Literaturverzeichnis von Rozanova & Temerev abgeglichen) und sind noch nicht am Original geprüft. Externes Gutachten zum Prüfpaket, 22.12.2026, mit Prüfskripten (audit.py, robust.py, lokal.py, bild.py, xmlcheck.py).*
