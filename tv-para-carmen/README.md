# TV para mi amor 💖

Private Android-App: alle spanischen TV-Sender (national + regional) an einem Ort, mit Programmführer und Erinnerungen.

## Installieren (Handy)

1. Auf dem Handy öffnen: **https://github.com/MeikOpitz/pacman/releases/tag/tv-para-carmen-latest**
2. `TV-para-Carmen.apk` herunterladen und öffnen.
3. Android fragt nach „Installation aus unbekannten Quellen“ → für den Browser erlauben → **Installieren**.
4. Beim ersten 🔔 fragt die App nach Benachrichtigungen → **Zulassen**.

Updates: neue APK über die alte installieren, Favoriten und Erinnerungen bleiben erhalten.

## Funktionen

| Bereich | Was |
|---|---|
| **Canales** | Alle spanischen Sender mit Logo, Suche, Filter nach Bereich (Generalistas, Informativos, Deportivos, Infantiles, Regionen …) |
| **Ampel** | 🟢 *Funciona* / 🔴 *Solo en España* / 🟠 *Solo en su web* (z. B. Antena 3, Telecinco: kein freier Stream, nur offizielle Seite – Programm & Erinnerungen gehen trotzdem) – direkt vom Handy geprüft (echte IP). Der Player korrigiert den Status beim Abspielen. Filter „🟢 Funcionan“. |
| **Programación** | Was läuft jetzt / in den nächsten Stunden / heute Abend / morgen, Filter nach Genre (Cine, Series, Noticias …), Suche nach Sendungstitel |
| **Avisos** | 🔔 an einer Sendung → Benachrichtigung 5 Minuten vorher, Tippen öffnet direkt den Sender |
| **Favoritos** | ❤️ an einem Sender |
| **Player** | Vollbild quer, Bild-im-Bild, wechselt automatisch auf Ersatz-Streams |

## Datenquelle

[TDTChannels](https://github.com/LaQuay/TDTChannels) – Community-gepflegte Liste der **offiziellen, frei zugänglichen** Online-Signale der Sender, inkl. Programmführer (`epg/TV.json`). Die App lädt die Liste beim Start (Cache 12 h, Programm 4 h), offline wird die letzte Kopie genutzt.

Die App umgeht **keine** Geo-Sperren. Sender, die nur in Spanien senden, werden ehrlich rot markiert.

## Technik

Kotlin · Jetpack Compose (Material 3) · Media3/ExoPlayer (HLS) · Coil · Gson · AlarmManager für Erinnerungen. Kein Server, kein Login, keine Tracker. minSdk 26 (Android 8).

Build: GitHub Actions (`.github/workflows/tv-para-carmen.yml`) – Tests + APK bei jedem Push; auf `main` wird das Release `tv-para-carmen-latest` aktualisiert.

## Test-Checkliste (auf ihrem Handy)

- [ ] App startet, Senderliste mit Logos erscheint
- [ ] Nach ~1 Min: Ampeln gesetzt – wie viele 🟢?
- [ ] La 1, Antena 3, Telecinco, 24h antippen → läuft / Meldung „no se puede ver“
- [ ] Bild-im-Bild: während der Wiedergabe Home-Taste
- [ ] Programación → „Esta noche“ → Genre „Cine“ zeigt Filme
- [ ] 🔔 an einer Sendung in ~10 Min setzen → Benachrichtigung kommt 5 Min vorher, Tippen startet den Sender
- [ ] Favorit setzen, App schließen/öffnen → bleibt erhalten
