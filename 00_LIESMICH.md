# Voynich-Manuskript – Gesamtarchiv (Stand 22.12.2026)

| Ordner/Datei | Inhalt |
|---|---|
| `00_Report_EN_Line-bound_q_coupling.pdf` | Englische Kurzfassung (6 Seiten), Grundlage der Veröffentlichung |
| `01_Zusammenfassung_Fassung4.md` | Zusammenfassung nach allen externen Prüfungen (aktueller Stand) |
| `02_Forschungsprotokoll_157_Runden.md` | Vollständiges Protokoll, Runden 155–157 dokumentieren die externen Prüfungen |
| `03_Skriptpaket/` | Eigene Skripte (Umschriften nicht enthalten, werden von einrichten.sh geholt), Ergebnisse, README, einrichten.sh |
| `04_Externe_Pruefungen/` | Vier externe Prüfberichte mit Skripten und Ausgaben (Erstprüfung, Folgeprüfung „Test“, Bildtest, „Tiefe“ mit Abstandsmaß und Spiegelfolgen), Gesamtbericht `Voynich-Ergebnisse.html`, interaktive Grafik `Abstand_interaktiv.html` |

**Belastbarster Befund:** Innerhalb einer Zeile hängt ein anlautendes EVA-q von der Endung des vorigen Tokens ab; über Zeilenumbrüche verschwindet dieser Zusammenhang weitgehend. Bestätigt in zwei Umschriften (ZL3b, Takahashi), in strenger Auszählung und mit Seiten-Bootstrap. Verwandte Größen bei Rozanova & Temerev (2026).

**Offen:** Ob der Text lesbaren Inhalt trägt. Kein Ergebnis entscheidet das.

**Bekannte Fehler im eigenen Code** (in den Prüfungen korrigiert): Parser in sandhi.py (`<seg` trifft `segmentation`), Sprachzuordnung bei Seiten ohne `$L` in zeile.py/sandhi.py, doppelte -m-Bevorzugung im Schreibmodell, Maschinen-Fit zunächst am Testteil.
