# Datenschutz & Verschlüsselung

Grundhaltung: der Nutzer bleibt Herr der eigenen Daten. Es werden nur
Daten verarbeitet, die der Zweck zwingend erfordert (Datenminimierung),
und nur dort, wo der Nutzer es freigegeben hat.

## Datenminimierung

- Verarbeitet werden ausschließlich die im requirements-Dokument
  genannten Datenfelder.
- Keine Daten an Dritte (Logging-Services, Telemetrie, Cloud-Endpunkte)
  ohne dokumentierte Freigabe.
- Aufbewahrung: lokale Daten nur so lange wie der Zweck es braucht;
  Löschkonzept hier dokumentieren (Fristen, Ablageort).

| Datenfeld | Zweck | Aufbewahrung |
|-----------|-------|--------------|
| *(Beispiel-Eintrag — ersetzen)* | — | — |

## Verschlüsselung

- Transport: TLS 1.2+ zwingend; Zertifikatsprüfung niemals abschalten.
- At-rest: sensible Dateien (Konfiguration, DB, Exporte) verschlüsselt
  oder in einem geschützten Verzeichnis mit restriktiven Rechten
  (600/700).
- Passphrasen/Keys: ausschließlich über Environment-Variablen oder
  Vault; keine Passphrase in `argv`, Logs oder Config-Dateien.

## Secrets-Handhabung

- `*.env`, `*creds*`, `secrets*` sind ausgeschlossen (`gitignore`,
  `.dockerignore`).
- Fehlerpfade geben nur Statuscodes/abgeleitete Fakten aus, nie Werte.
- Rotieren von Secrets: unverifizierte/vom Nutzer bereitgestellte Werte
  nie in Logs oder Transkripte gelangen lassen.
