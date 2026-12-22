# Wie gut erklärt das vorgeschlagene Schreibverfahren den Voynich-Text?

## Urteil

Das geprüfte Verfahren erzeugt einen auffälligen Teil des Musters. Als gemeinsame Erklärung der untersuchten Merkmale scheitert die eingereichte Parameterversion in allen sechs Prüfgruppen. Die übergeordnete Hypothese eines bedeutungsfreien Textes bleibt offen. Ebenso offen bleiben eine Absicht zur Täuschung und die Existenz eines lesbaren Inhalts. Ein Verfahren ohne vorgegebenen Sinn übernimmt mit dem Wortvorrat bereits Struktur aus dem Original.

## 1. Der zentrale Gegenversuch

Ich habe die in Runde 151 gewählte Version gen2 aus maschine2.py mit den festen Parametern (0,1 / 5 / 0,6 / 1,8 / 0,25 / 0,2 / 1,0) verwendet. Die sechs Kandidaten und alle Mutationsregeln bleiben erhalten. Kumulierte Ziehungsgewichte und Zwischenspeicherung beschleunigen die Berechnung. Für jede Currier-Gruppe wurden ganze Lagen nach absteigender Tokenzahl jeweils dem bisher kleinsten von drei Blöcken zugewiesen. Jeder Block diente einmal als Prüfmaterial. Wortvorrat, Häufigkeiten, Übergänge und Zeichenmodell wurden aus den übrigen beiden Blöcken berechnet. Die Aufteilung steht in clean/A.csv und clean/B.csv. Die A- und B-Modelle lernen getrennt.

Pro Block wurden zwölf Zufallsstarts und vier Verfahren ausgewertet. Das ergibt 288 simulierte Texte für die bereinigte Hauptanalyse. Die Maschine kennt die Anzahl der Testzeilen und zieht deren Längen aus den Trainingszeilen. Layout bekommt die echten Testlängen. OhneMutation schaltet die Kandidatenmutation aus, behält die Randregeln. Zufall zieht unabhängig aus den Trainingshäufigkeiten. Kein Nachjustieren nach Sichtung der Ergebnisse. Der zusätzliche Durchlauf mit der alten Gruppenzuordnung dient der Fehlerkontrolle.

**Grenze der Aussage.** Die ursprünglichen Entwickler haben die Daten schon untersucht und die Modellparameter zum Teil daran gewählt. Das ist eine nachträgliche Übertragungsprüfung. Ein wirklich unberührter historischer Datensatz steht nicht zur Verfügung. Abschnitte und Hände variieren zwischen Lagen. Eine schlechte Übertragung kann deshalb auch für verschiedene lokale Schreibweisen sprechen. Die Ergebnisse sind beschreibend, die zwölf Läufe pro Bedingung sind keine Konfidenzintervalle.

### Mittelwerte über die drei Prüfblöcke je Gruppe

Jeder Block zählt gleich viel. Die q-Differenz ist der Abstand in Prozentpunkten zwischen dem q-Anteil nach -y und dem nach -n/r/l/s. Die beiden Nachbarspalten zählen Prozent aller zeileninternen Paare. Ähnlich bedeutet genau eine Einfügung, Löschung oder Ersetzung eines EVA-Zeichens. Die letzte Spalte zählt die zehn häufigsten Formen als Anteil aller Tokens.

|Gruppe und Verfahren|q-Differenz|Zeilenende m %|identisch %|ähnlich %|Top 10 %|
|---|---:|---:|---:|---:|---:|
|A Original|8,85|11,43|0,91|3,34|14,95|
|A Maschine|9,92|32,01|0,27|1,16|11,15|
|A Layout|9,53|31,98|0,29|1,21|11,15|
|A ohne Mutation|9,65|31,74|0,46|1,38|13,30|
|A Zufall|−0,05|3,44|0,46|1,52|14,51|
|B Original|24,18|17,60|0,86|2,98|15,90|
|B Maschine|28,44|32,01|0,22|1,20|9,50|
|B Layout|28,49|33,08|0,22|1,22|9,30|
|B ohne Mutation|28,88|32,39|0,34|1,56|13,37|

In allen sechs Blöcken lagen sämtliche Läufe der Maschine und der Layoutvariante bei gleichen und ähnlichen Nachbarn unter dem Original und bei End-m darüber. Die q-Differenz lag nur in zwei Blöcken innerhalb der jeweiligen Spannweite der Maschine. In B schwankt der reale Unterschied zwischen 13,26 und 34,48 Punkten. Der Mittelwert verdeckt das. Ohne Mutation bleibt die q-Differenz fast erhalten. Die gelernte Auswahlregel trägt diesen Erfolg. Das Modell bevorzugt End-m bereits bei der Kandidatenwahl und fügt es danach noch einmal mit eigener Wahrscheinlichkeit hinzu. Das ist eine plausible Ursache der Überproduktion.

### Kontrolle am ursprünglichen Anwendungsfall

Auch auf den bereitgestellten realtrain/realtest-Dateien mit 5.496 Testtokens und den echten Zeilenlängen tritt das Problem auf. 20 Läufe, Startwerte 10 bis 29, siehe original.txt.

|Messung|Original|Modellmittel|Modellspanne|
|---|---:|---:|---:|
|q-Differenz in Punkten|25,09|25,23|21,75–27,69|
|Anteil verschiedener Formen %|34,90|34,94|33,99–35,94|
|Identische Nachbarn %|0,927|0,246|0,141–0,363|
|Ähnliche Nachbarn %|3,548|1,489|1,149–1,673|
|Zeilenende m %|25,37|33,29|29,66–37,69|
|Identische Nachbarn relativ zur Mischung|1,139|1,067|0,714–1,475|

**Warum der alte Vergleich zu günstig ausfiel.** Der Faktor teilt die beobachtete Zahl durch die erwartete Zahl bei zufälliger Anordnung innerhalb derselben Zeilen. Hat bereits die simulierte Zeile weniger doppelte Wörter im Vorrat, fällt auch der Nenner kleiner aus. Ein ähnlicher Quotient kann einen großen Unterschied in den tatsächlichen Häufigkeiten verdecken. Beide Größen gehören in die Veröffentlichung. Auch „Zeilenrand-Effekt“ und der Anteil einer konkreten Endung sind unterschiedliche Messungen.

## 2. Die tragfähigen Textbefunde

### Fehler in der Gruppenzuordnung

In zeile.py und sandhi.py bleibt die alte Sprachvariable erhalten, wenn der nächste Seitenkopf keine L-Angabe hat. Dadurch wurden 36 Tokens auf f65v zu A und 346 Tokens auf acht Seiten zu B gezählt. Die Seiten stehen in Aclean.txt und Bclean.txt. Mit ausdrücklicher Kennzeichnung und mindestens zwei erhaltenen Tokens pro Zeile bleiben A 9.805 und B 20.726 Tokens. Der Zusatznutzen des ganzen Vorgängers im Präfixtest beträgt −0,39 und −1,37 Prozentpunkte. Der Wiederholungsfaktor beträgt 1,15 und 1,10. Die Richtung der früheren Ergebnisse bleibt bestehen. Das Feld new in den beiden Diagnose-Textdateien ist wegen leerer Vergleichsmenge ohne Aussage, in den Simulationsdateien ist es gegen das Training berechnet.

### Strenge Prüfung der Zeilengrenzen

strict.py akzeptiert nur explizite Gruppen, direkt benachbarte reine Kleinbuchstabentokens an sicheren Punkten und für Umbrüche fortlaufende Nummern derselben Seite mit Plus-Markierung ohne Absatzneustart. Kein Überbrücken unlesbarer Tokens. Alle Werte sind q-Anteile in Prozent.

|Gruppe|innerhalb nach y|innerhalb nach n/r/l/s|über Umbruch nach y|über Umbruch nach n/r/l/s|
|---|---:|---:|---:|---:|
|A|17,16|7,51|16,28|16,00|
|B|34,81|8,01|17,72|17,44|

Takahashi bestätigt die Richtung. In B sind es 32,01 gegen 6,91 innerhalb und 14,49 gegen 14,01 über Zeilen. Für diese zweite Umschrift wurden alle aufeinanderfolgenden erhaltenen Zeilen derselben Seite berücksichtigt, einschließlich möglicher Absatzgrenzen. Der Präfixtest ergibt −1,21 für A und −1,15 für B. Die beiden Umschriften sind Beobachtungen desselben Gegenstands. Aussagen über Laute oder jedes einzelne Zeilenende folgen daraus nicht.

### Gibt es zusätzliche Ähnlichkeit jenseits der Endung?

In checks.py wurden Vorgänger und Folgetokens innerhalb derselben Seite, Zweizeichenendung, Randposition und geraden bzw. ungeraden Paarposition neu kombiniert. In B fanden sich in den variablen Gruppen 522 ähnliche Paare bei ca. 435 erwarteten, in Takahashi 623 bei ca. 527. Diese explorative Kontrolle verändert die Zeilenzusammensetzung. Sie verwendet für ZL noch die ursprüngliche Zuordnung. Überlappende Paare begrenzen die Aussage der Permutationswerte.

Die strengere Gegenprobe local.py vergleicht nur austauschbare innere Positionen derselben Zeile, mindestens zwei Stellen auseinander. Bei identischen letzten zwei Zeichen ist der Überschuss ähnlicher rechter Nachbarn in B schwach (einseitiger Vorzeichenwechseltest auf Zeilenebene p≈0,42 bzw. 0,36). Bei gleichem Anfang und Ende ergibt sich ein stärkeres Signal (0,009 bzw. 0,016). Die Ergebnisse hängen vom Kontrollmodell ab. Mehrere explorative Tests, keine Korrektur für Mehrfachvergleiche. Daraus folgt weder eine sichere Bedeutungsbeziehung noch die Behauptung, dass allein die Endung zählt.

## 3. Lange Wiederholungen und die Wahl der Vergleichstexte

Die ersten 50.000 Zeichen jeder Gruppe ohne Leerzeichen liefern in beiden Umschriften bei der ursprünglichen adaptiven Länge 2k genau 0 und 4 wiederholte Positionen. Die ursprünglichen neun Bibelvergleiche ergeben 501 bis 979, nach XML-Bereinigung 486 bis 979. Gezählt werden auch überlappende Positionen. Die Länge k wird je Text so gewählt, dass höchstens ein Zehntel der Positionen eine frühere Übereinstimmung hat.

Eine einheitliche Länge zeigt, warum die Textgattung wichtig ist. Bei 24 Zeichen und 50.000 Zeichen Gesamtumfang ergeben sich für A 0, für B 4, für Isidors Pflanzenbuch 7, für Columellas Buch 12 8 und für Caesar 112. Bei 20 Zeichen hat Isidor sogar weniger als B (33 gegenüber 45). Bei adaptiver Länge bleiben größere Unterschiede bestehen (Isidor 75, Columella 134). Die lateinischen Texte wurden wie im Prüfpaket normalisiert und in Zehnerblöcke geteilt. In allen neun liegt der exakte Faktor identischer Nachbarn zwischen 0 und 0,24. Der Vergleich mit festen Zehnerblöcken hat andere Randbedingungen als die Manuskriptzeilen.

## 4. Schluss für eine Veröffentlichung

> In zwei Umschriften des Voynich-Manuskripts schwächt sich der Zusammenhang zwischen bestimmten Tokenendungen und folgendem EVA-q an Zeilenumbrüchen deutlich ab. Ein aus dem Manuskript gespeistes Schreibmodell bildet diesen Zusammenhang im Mittel teilweise nach. Auf zurückgehaltenen Lagen erzeugt es systematisch weniger identische und fast identische Nachbarpaare sowie mehr Zeilenenden auf EVA-m als beobachtet. Die Ergebnisse grenzen diese konkrete Modellversion ein. Ob der Text einen lesbaren Inhalt trägt, bleibt offen.

Den allgemeinen Erstanspruch zum Zeilenumbruch weiterhin vermeiden. Rozanova und Temerev untersuchen verwandte Größen in [Tabelle 5 und auf Seite 13](https://arxiv.org/pdf/2608.17096). Die Vorprüfung zu Bildern, Literatur und den Grenzen des Präfixtests liegt im beigefügten Gutachten. Bei abweichenden Gruppengrößen gilt die bereinigte Analyse dieses Berichts.

**Umfang.** Dies ist eine Prüfung der zentralen Vorhersagen des Schreibmodells und ausgewählter Gegenhypothesen. Keine vollständige Wiederholung aller 154 Erkundungsrunden, kein neuer Bildabgleich an den Originalscans und kein Gesamtvergleich sämtlicher publizierter Modelle. Keine belastbare Prozentangabe zur Inhaltslosigkeit. Die Daten erlauben auch keinen Schluss auf die Absicht des Schreibers.
