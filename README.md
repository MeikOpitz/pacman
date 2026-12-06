# TV-Steuerung

Android-App, die über die FRITZ!Box 7490 den Internetzugang des Fernsehers steuert. Nur im Heimnetz, ohne Cloud und ohne Zusatzgerät.

**Download der neuesten Version:** https://github.com/MeikOpitz/pacman/releases/download/tv-app/TV-Steuerung.apk

## Stand (Phase 1, Prototyp)
- Login mit FRITZ!Box-Benutzer; das Passwort liegt verschlüsselt auf dem Handy
- Fernseher aus der Geräteliste wählen (gespeichert per MAC-Adresse, die IP wird jedes Mal neu ermittelt)
- Internet an/aus über die offizielle Schnittstelle TR-064 (`X_AVM-DE_HostFilter:1`, `DisallowWANAccessByIP`)
- Timer 10/30/60 Minuten (Alarm auf dem Handy, das Handy muss dann im WLAN sein)

## Voraussetzungen in der FRITZ!Box
- Heimnetz › Netzwerk › Netzwerkeinstellungen: „Zugriff für Anwendungen zulassen“ ist aktiv
- Jede Person hat ein eigenes FRITZ!Box-Benutzerkonto

## Phase 2: Schalter pro Dienst
- Netflix, Prime Video, YouTube, Disney+ (Domain-Listen in `Services.kt`)
- Die App schreibt die komplette Sperrliste der FRITZ!Box (`data.lua`, `page=kids_blacklist`, `listtype=black`, `urllist`, `apply`). Eigene Einträge in der Sperrliste werden dabei überschrieben.
- Login an der Weboberfläche über `login_sid.lua?version=2` (PBKDF2, MD5 als Rückfall)
- Einmalig von Hand: In der FRITZ!Box ein Zugangsprofil „TV-Filter“ mit „Internetseiten filtern › Sperrliste“ anlegen und dem Fernseher zuweisen

## Bekannte Grenzen
- Ab Build 4 bleibt der Signatur-Schlüssel per Actions-Cache gleich, Updates lassen sich also drüberinstallieren. Wird der Cache nicht genutzt, verwirft GitHub ihn nach 7 Tagen; dann muss einmal neu installiert werden. Lösung: Signatur-Schlüssel als Repo-Secret hinterlegen (`TV_KEYSTORE_B64`, `TV_KEYSTORE_PASSWORD`); der Workflow nutzt ihn dann automatisch.
- Das Repository ist öffentlich, der Code also sichtbar. Im Code stehen keine Zugangsdaten.
