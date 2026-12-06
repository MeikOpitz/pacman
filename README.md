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

## Nächste Phase: Schalter pro Dienst
Die FRITZ!Box hat nur **eine** Sperrliste für alle Profile. Pro-Dienst-Schalter müssen diese Liste bearbeiten, und das geht nur über die inoffizielle Schnittstelle (`data.lua`). Das Umschalten von Profilen ist von der Community belegt (`profile:landeviceX=filtprofY`, `oldpage=/internet/kids_userlist.lua`). Der Weg zum Bearbeiten der Sperrliste muss erst an der echten Box ermittelt werden.

## Bekannte Grenzen
- Alle Builds sind mit dem Standard-Debug-Schlüssel signiert. Vor einem Update muss deshalb die alte Version deinstalliert werden. Lösung: Signatur-Schlüssel als Repo-Secret hinterlegen (`TV_KEYSTORE_B64`, `TV_KEYSTORE_PASSWORD`); der Workflow nutzt ihn dann automatisch.
- Das Repository ist öffentlich, der Code also sichtbar. Im Code stehen keine Zugangsdaten.
