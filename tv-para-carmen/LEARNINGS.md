# Retrospektive & Learnings – TV para Carmen v1.0 (07.12.2026)

## Ablauf
Rollen geklärt → Plan → Freigabe durch Meik → Umsetzung → Tests (CI) → Retro.

## Retrospektive der Projektrollen

**Solution Architect**
- ✅ TDTChannels liefert beides: Senderliste (`lists/tv.json`, countries → ambits → channels → options) und Programmführer (`epg/TV.json`, ~4 MB, Zeiten als Unix-Sekunden, Genre-Codes). Die Zuordnung läuft über `epg_id` ↔ `name`.
- ✅ Den Programmführer liest die App streamend (Gson `JsonReader`) und behält nur die Sendungen von −3 h bis +48 h.
- ⚠️ Risiko: Die App hängt an einer einzigen Community-Quelle (TDTChannels hatte 2022 schon DMCA-Ärger). Als Fallback böte sich iptv-org an (`languages/spa.m3u`, nach Land ES filtern).

**Senior Android-Entwickler**
- ⚠️ In der Cloud-Sandbox waren weder Android-SDK noch Maven/Google erreichbar (Proxy 403). Build und Tests laufen deshalb über **GitHub Actions**.
- ✅ `android-actions/setup-android` bricht auf `ubuntu-latest` ab (Paket `tools` fehlt). Lösung: Der Runner bringt das SDK schon mit, den Schritt einfach weglassen.
- ✅ Für Release-Builds signiert die App mit dem Debug-Key. Das reicht für die private Installation per APK, für den Play Store nicht.
- Erinnerungen: Exakte Alarme laufen über `USE_EXACT_ALARM` (API 33+) bzw. `SCHEDULE_EXACT_ALARM` (≤ 32). Sonst gibt es ungenaue Alarme als Fallback. Nach einem Neustart plant der `BootReceiver` die Alarme neu.

**Experte für Streaming-Quellen und Rechte**
- Das Tag `extra_info: GEO` heißt laut Liste „nur in Spanien“. Es dient nur als Hinweis, verbindlich ist die Live-Prüfung auf dem Handy.
- Die Live-Prüfung erkennt eine erreichbare Playlist (`#EXTM3U`). Sind die Segmente einzeln gesperrt, erkennt erst der Player die Sperre und setzt den Status dann auf 🔴.
- Keine Umgehung von Geo-Sperren (Nutzungsbedingungen der Sender).

**UX**
- Pink, verspielt, Oberfläche auf Spanisch. Vier Tabs: Canales, Programación, Favoritos, Avisos.
- Offen: Die Screens hat noch niemand auf einem echten Gerät gesehen. Carmens Feedback einholen.

**Tester**
- ✅ 5 Unit-Tests (Parser, Deduplizierung, Zeitfenster, Genres) in der CI grün. Der APK-Build ist erfolgreich (~13 MB).
- ⚠️ Stream-Verfügbarkeit und UI lassen sich nur auf dem Handy in Deutschland testen, siehe Checkliste in der README.

## Nächste Ideen (Backlog)
1. Fallback-Quelle iptv-org, falls TDTChannels ausfällt
2. Chromecast, um vom Handy auf den Fernseher zu streamen
3. Mehrere Erinnerungs-Vorläufe (5 / 15 / 30 Min)
4. Minify/R8 für eine kleinere APK

## Update 09.12.2026 – „TV para mi amor“
- App umbenannt (Anzeige-Name, Kopfzeile, Benachrichtigung). Paket-ID bleibt gleich → Update installiert sich über die alte Version, Favoriten/Erinnerungen bleiben.
- Antena 3, Telecinco, Cuatro, laSexta fehlten: In TDTChannels haben sie **keine freien Streams** (leeres `options`, Tag `EXTA` = nur extern auf der Senderseite). Der Parser hat sie verworfen.
- Lösung: Sender mit offizieller Webseite bleiben in der Liste, Status 🟠 „Solo en su web“, Button öffnet die offizielle Seite (Atresplayer / Mediaset Infinity). Programmführer und Erinnerungen funktionieren für sie.
- Learning: „fehlt in der App“ ≠ „fehlt in der Quelle“ – beim Parsen nichts stillschweigend wegwerfen, sondern sichtbar kennzeichnen.
