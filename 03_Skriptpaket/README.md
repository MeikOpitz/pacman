# Voynich-Manuskript – Forschungspaket (Stand Runde 154, 22.12.2026)

Dieses Paket enthält alle Skripte, Zwischenergebnisse und Bilder zum Forschungsprotokoll
„Voynich-Manuskript – Forschungsprotokoll“ (Runden 1–154) und zur Zusammenfassung
„Voynich-Manuskript – Zusammenfassung der Forschung“. Es macht die Zahlen nachrechenbar.

## Schnellstart: die Kernbefunde nachrechnen

Voraussetzungen: Python 3.10+ mit numpy und pandas (für Naibbe/Markelov), git.

1. Paket entpacken, externe Quellen holen und Pfade anpassen:
   ```
   bash einrichten.sh /pfad/zum/arbeitsordner
   ```
   Das Skript klont die externen Repositories (siehe unten) in die erwartete Ordnerstruktur
   und ersetzt in allen Skripten den ursprünglichen Arbeitspfad `/home/claude` durch den angegebenen Ordner.
2. Dann im Arbeitsordner:

| Befund | Befehl (aus dem jeweiligen Ordner) | Laufzeit ca. |
|---|---|---|
| Lautregel, Vorsilben-Batterie (Runden 119–121) | `python3 work2/prefalt2.py` | 5 min |
| +Wort gegen 51 Sprachen (Runde 139) | `cd work8 && python3 wortplus.py`, gleiche Textmenge: `python3 wp_B.py` | 15–25 min |
| Lange Ketten (Runde 141) | `cd work9 && python3 rep.py 50000` | 3 min |
| Zeilen-Neustart der Lautregel (Runde 144) | `cd work9 && python3 zeile.py` | < 1 min |
| Gleiche Nachbarn, 51 Sprachen (Runde 146) | `cd work9 && python3 rep2.py` | 3 min |
| Lateinische Listen-Texte (Runde 148) | `cd work9 && python3 listen.py` | 5 min |
| Naibbe-S (Runde 142) | `cd work9 && python3 naibbeS.py` | 15 min |
| Schreibverfahren „Maschine“ (Runde 151) | `cd work9 && python3 maschine3.py`, Prüfung: `python3 valid.py` | 20 min |
| Markelovs 19 Kennwerte für die Maschine | `cd work6 && python3 ek19m.py` (vorher `python3 ek19.py` für Naibbe-S) | 10 min |
| Wortwahl und Bildart (Runde 153) | `cd work9 && python3 kat2.py` | 1 min |

Zufallsstartwerte sind in den Skripten fest gesetzt; kleine Abweichungen in der letzten Stelle sind bei
Läufen mit Parallelisierung möglich.

## Inhalt

| Ordner | Inhalt |
|---|---|
| `skripte/` | Alle Python-Skripte, nach Arbeitsordnern (`work`, `work2` … `work5`) |
| `ergebnisse/` | Zwischenergebnisse (JSON, Textausgaben), z. B. Modell-Läufe, Sprachvergleich `celt.json`, Vorsilben-Test `prefalt2.json` |
| `bilder/` | Bildauswertungen zu f49v, Harley 978 f. 14 (Ausschnitt eines Bildschirmfotos) |
| `daten/` | entfällt: Die Umschriften werden aus Lizenzgründen nicht mitgeliefert, sondern von `einrichten.sh` aus den Quell-Repositories geholt bzw. erzeugt (Prüfsummen unten) |

## Daten (mit Prüfsummen, SHA-256)

| Datei | Herkunft | SHA-256 |
|---|---|---|
| `lines.json` (Takahashi-Zeilen, wird von `einrichten.sh` erzeugt) | Erzeugt mit `skripte/work/prep.py` aus `Voynich_texts/interlinear_full_words.txt` (Transkribent H = Takahashi) im Repository Lindemann & Bowern, Voynich-public | 0efa2e223182bd452807e8786e14b403ba6fd0fec96e94daf243efc47dd07887 |
| Quelle dazu: `interlinear_full_words.txt` | github.com/chirila/Voynich-public, Commit decc4caa | e65d24743bbc736134d2d42069578e400556d6ba80f1561af3f660c66d81f0de |
| `ZL3b.txt` (liegt nach dem Klonen unter `dl2/voynich-units/data/voynich-units/`) | Zandbergen-Landini ZL3b (IVTFF), aus github.com/lrozanova/voynich-units, Commit 956a7c4f | 8384ef2572444d076a9dfb22bb069808e331546832e0b456a4507adb376e7657 |

Format von `takahashi_lines.json`: Liste von Zeilen `[folio, sprache (A/B), abschnitt, [wörter]]`.

## Externe Quellen (nicht im Paket, wegen Größe oder Lizenz)

| Inhalt | Repository | Commit |
|---|---|---|
| Vergleichstexte (Latein, Italienisch, Englisch …), Timm-Schinner-Generator | github.com/chirila/Voynich-public (Ordner `R code/`) | decc4caa6515 |
| Bibelkorpus, 53 Sprachen (Latin, Italian, German, French, English …) | github.com/christos-c/bible-corpus | 44e5fca1bfb3 |
| Gälisch und Manx (Teil-Bibeln `Gaelic-PART.xml`, `Manx-PART.xml`) | Bible Corpus nach CES (Christodoulopoulos) | – |
| Naibbe-Chiffre, Original-Chiffretext | github.com/greshko/naibbe-cipher | 5145f526b527 |
| Kopier-Schreiber-Modell (Markelov) | github.com/amarcus/voynich | ddf6521b0d6d |
| Scans | Yale Beinecke MS 408, IIIF (collections.library.yale.edu) | – |

## Wichtigste Skripte je Runde

| Runde | Skript(e) | Thema |
|---|---|---|
| 78 | `work2/freq.py` | Häufigkeitsanalyse und Optimierung zu Latein/Italienisch |
| 80 | `work2/bif.py` | Doppelblatt-Ähnlichkeit |
| 81 | `work2/anag.py` | Anagramm-Test |
| 86–88 | `work2/markcheck.py`, `qsanity.py`, `qfix.py`, `restkarte.py` | Markelov nachgerechnet |
| 89 | `work2/rule_hands.py` | Regeln je Schreiber |
| 90–93 | `work2/qmut.py`, `qmut2.py`, `trigger.py`, `work5/samelex.py`, `work5/mutate.py` | q-Formwechsel |
| 91 | `work2/naibq.py`, `naib_real.py` | Naibbe-Original statt eigenem Modell |
| 92 | `work5/celt.py` | Wortgrenze in 53 Sprachen |
| 95–96 | `work2/wf_markelov.py`, `normwf.py`, `pred.py` | Information der Wortfolge |
| 97 | `work2/kunst.py` | Kunstsprachen-Test |
| 98 | `work2/anchors.py` | wiederholte Beschriftungen |
| 99–104 | `work2/f49v.py`, `f49v_cum.py`, `keyalign.py`, `seven.py`, `inkcol.py` | Randspalte f49v, Tinte |
| 110 | `work2/errcyc.py` | Perioden mit Fehlertoleranz |
| 113 | `work2/hexa.py` | Struktur „Galgen + 5 + 1“ |
| 118 | `work2/laws.py` | Zipf, Heaps, Kürze, Themen-Ballung, Hurst |
| 119 | `work2/qtrig.py`, `sukh.py` | q: Endung oder Wort; Sukhotin-Vokale |
| 120–121 | `work2/prefalt.py`, `prefalt2.py`, `prefalt4.py`–`prefalt6.py`, `common_pa.py` | Vorsilben-Wechsel, Fingerabdruck |
| 122 | `work2/dist2b.py` | Abstand-2-Test |
| 124 | `work2/mk_test.py` | Markelov im Fingerabdruck |

Frühere Runden (1–77) stützen sich vor allem auf `work/stats.py`, `work/s2.py`–`s5.py`, `work3/`, `work4/` und die übrigen Skripte in `work2/`.

## Ausführen

- Getestet mit Python 3.13, numpy 2.5, Pillow 13.
- Die Skripte enthalten feste Pfade der Arbeitsumgebung (`/home/claude/...`). Vor dem Ausführen anpassen:
  - `/home/claude/work/lines.json` → `daten/takahashi_lines.json`
  - `/home/claude/vdata/Voynich-public/` → eigener Klon von Voynich-public
  - `/home/claude/dl5/bible-corpus/` → eigener Klon des Bibelkorpus
  - `/home/claude/dl6/naibbe-cipher/`, `/home/claude/dl7/markelov/` → eigene Klone
- Zufallsstartwerte sind in den Skripten fest gesetzt. Kreuzvalidierungen nutzen 5 Teile.
- Einige Skripte laden Teile anderer Skripte per `exec` (z. B. `prefalt*.py` aus `common_pa.py`, `wf_markelov.py` aus `pred.py`) und müssen im selben Ordner liegen.

## Bekannte Einschränkungen

- Laufprotokolle einzelner Ausgaben sind nicht vollständig erhalten. Maßgeblich sind die Zahlen im Protokoll.
- Die Vorsilben in Runde 120–122 wurden nicht vorab festgelegt, sondern aus allen Buchstaben mit genügend Paaren gewählt.
- Die Sprachvergleiche nutzen überwiegend Bibelübersetzungen.
- Die in Runde 123 eingearbeiteten Audit-Korrekturen sind im Protokoll vermerkt; die Skripte selbst wurden dafür nicht geändert.

## Skripte der Runden 125–154

| Runde | Skript(e) | Thema |
|---|---|---|
| 126 | `work2/gibtest.py` | Menschliches Kauderwelsch (Gaskell & Bowern) |
| 127 | `work2/spaces.py`, `spaces2.py` | Sichere und unsichere Leerzeichen |
| 128 | `work2/jscribe.py`, `jtest*.py` | Markelov + Auswahlregel, Herbal A |
| 129 | `work6/fitB.py`, `testB.py`, `best_*_11.json` | Markelov an Sprache B angepasst |
| 130 | `work2/bpe.py` | Einheiten ohne Leerzeichen neu gelernt |
| 131 | `work2/richtung.py`, `richtung2.py` | Leserichtung der Abhängigkeit |
| 132 | `work2/klassen.py`, `cvindex.py` | Natürliche Klassen, CV-Wechsel |
| 134–135 | `work7/starcrib.py`, `jarcrib.py` | Stern- und Gefäßbeschriftungen gegen Namenslisten |
| 136–137 | (im Protokoll, Kurzskripte) | „aro“ und Stier-Seiten |
| 139 | `work8/sandhi.py`, `proth.py`, `wortplus.py`, `wp_B.py`, `wp_small.py`, `wp_lib.py` | 51 Sprachen: CV-Index, Kopplung, +Wort |
| 140 | `work9/lab.py` | Beschriftungen gegen Fließtext |
| 141 | `work9/rep.py` | Lange Ketten |
| 142 | `work9/naibbeS.py`, `chk.py` | Naibbe-S (Inhalt + Lautregel), Entschlüsselungsprobe |
| 143 | `work9/cmp.py` | Naibbe-S, weitere Kennwerte |
| 144 | `work9/zeile.py` | Lautregel über Zeilenumbrüche |
| 145 | `work9/metrics.py`, `nS2.py`, `work6/endkampf_mk.py`, `dumpmk.py`, `ek19.py`, `ek19b.py` | Endkampf Markelov gegen Naibbe-S |
| 146 | `work9/rep2.py`, `rep3.py` | Gleiche Nachbarn |
| 147 | `work9/vert.py`, `decay.py` | Themennähe, Abklingkurve |
| 148 | `work9/listen.py` | Lateinische Listen-Texte |
| 149 | `work9/silbe.py`, `wer.py` | Silben/Buchstaben; welche Wörter wiederholt werden |
| 150 | `work9/weg1.py` | Sprachen mit Verdopplung |
| 151 | `work9/maschine.py`–`maschine4.py`, `valid.py`, `work6/ek19m.py` | Rekonstruiertes Schreibverfahren |
| 152 | `work9/user_ideen.py` | Spiegelverkehrt, erster/letzter Buchstabe, Galgenzeichen |
| 153 | `work9/kategorie.py`, `kat2.py`, `kat3.py` | Wortwahl und Bildart |
| 154 | `work6/burst.py`, `work9/erstwort.py` | Schlüsselwörter, erstes Wort der Kräuterseiten |

Ergebnisdateien dieser Runden: `ergebnisse/runden_125_154/` (u. a. `wpB.json`, `rep2.json`,
`maschine_gens.json` = 8 erzeugte Texte der Maschine, `mk_*.json` = Markelov-Läufe,
`realtest.json`/`realtrain.json` = Test- und Trainingsteil).

## Weitere externe Quellen ab Runde 125

| Inhalt | Repository | Commit |
|---|---|---|
| Lateinische Listen- und Fachtexte (Apicius, Plinius, Notitia, Isidor, Cato, Columella, Caesar) | github.com/cltk/lat_text_latin_library | 76229acaf02e |
| Menschliches Kauderwelsch (Gaskell & Bowern 2022) | github.com/danielgaskell/voynich | d076a7d081f3 |

## Lizenz und Nutzung

Eigene Skripte und Auswertungen: frei nutzbar (Vorschlag: CC BY 4.0, Namensnennung Meik).
Die enthaltenen Transkriptionen und externen Daten unterliegen den Lizenzen ihrer Quellen.

## Fassung 2 (22.12.2026): externes Gutachten

`pruefung_extern/` enthält das externe Gutachten mit seinen Prüfskripten und Ausgaben
(`audit.py`, `robust.py`, `lokal.py`, `bild.py`, `xmlcheck.py`; Aufruf siehe `Gutachten.md`).
Neu: `work9/maschine_clean.py` stellt die „Maschine“ ausschließlich am Trainingsteil ein und prüft am Testteil
(Ergebnis `ergebnisse/runden_125_154/maschine_clean_gens.json`), `work6/ek19c.py` berechnet dafür Markelovs 19 Kennwerte.
Bekannter Fehler: `work8/sandhi.py` liest Bibeltexte mit einem zu weiten Muster (`<seg` trifft auch `segmentation`);
die korrigierte Variante ist `pruefung_extern/xmlcheck.py`.

## Fassung 3 (22.12.2026): zweite Folgeprüfung

`pruefung_extern_2/` enthält die zweite, unabhängig gerechnete Folgeprüfung (Forschungsbericht.md, Skripte, Ausgaben;
Aufruf siehe dortiges README.md). Ergebnisse: Zeilenbefund in strenger Fassung und in der Takahashi-Umschrift bestätigt;
das Schreibmodell aus Runde 151 scheitert auf zurückgehaltenen Lagen (zu wenige gleiche/fast gleiche Nachbarn, zu viele Zeilenenden auf -m);
lange Ketten sind vor allem ein Gattungseffekt.
Bekannter Fehler: In `work9/zeile.py` und `work8/sandhi.py` übernimmt eine Seite ohne `$L` die Sprache der Vorseite
(korrigierte Auswertung: `pruefung_extern_2/corrected.py`, `strict.py`).


## Fassung 4 (22.12.2026): Umschriften nicht mehr im Paket

Aus Lizenzgründen enthält das Paket keine Kopien der Umschriften mehr (ZL3b, Takahashi) und keine daraus
abgeleiteten Text-Auszüge (`ergebnisse/zl.json`, `realtest.json`, `realtrain.json`). `einrichten.sh` holt ZL3b aus
github.com/lrozanova/voynich-units (Commit 956a7c4f), erzeugt die Takahashi-Zeilen mit `work/prep.py` aus
github.com/chirila/Voynich-public und den Test-/Trainingsteil mit `work6/endkampf_mk.py`. `zl.json` (Beschriftungen, Runden vor 125) entsteht beim Lauf von
`work2/ling.py` und wird danach von `lab.py` und `ling2.py` genutzt. Die SHA-256-Prüfsummen oben dienen zum Abgleich.
Das Abschreibmodell aus github.com/amarcus/voynich heißt in den Unterlagen „Markelov“; die Urheberschaft ist nicht belegt.
