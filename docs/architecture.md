# Architektur

Bausteine, Verantwortlichkeiten und Datenflüsse dieses Projekts.
Diese Datei wird bei jedem Architektur-Change nachgezogen.

## Bausteine

| Baustein | Zweck | Technologie |
|----------|-------|-------------|
| `<projekt>` | Kern-Logik (Beispiel-Eintrag; ersetzen) | Python 3.12+ |
| MCP-Server | FastMCP-Server, der die Kern-Logik als Tools exponiert | FastMCP, JSON-RPC |
| Container | Laufzeit als Container (python:3.x-slim, non-root) | Docker / docker-compose |

## Datenflüsse

```
Client (MCP) → MCP-Server → Kern-Logik → externe APIs
                              ↓
                     lokale Konfiguration (.env, nie committen)
```

## Datenschutz-Prinzipien (Verweis)

- Datenminimierung, Löschkonzept und Secrets-Handhabung sind in
  `docs/data-protection.md` festgelegt. Kurzform:
  - Nur Zweck-erforderliche Daten speichern; Aufbewahrung begrenzen.
  - Secrets nur via Environment, nie in Dateien, Logs oder Issues.
  - Verschlüsselung: TLS im Transport, sensible Daten at-rest
    verschlüsselt.

## Betrieb

- Container-Image: `ghcr.io/foxcris/proton-mail-mcp:latest` (Muster aus
  `proton-mail-mcp`; hier auf den Namen dieses Projekts anpassen).
- Buildpipeline: `.github/workflows/ci.yml` (Tests + Trivy-Scans).
