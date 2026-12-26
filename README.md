# project-template

Vorlage für neue Projekte: Projekt-Regeln für Agenten, Anforderungs-
und Testdokumentation, Datenschutz-Vorgaben und CI-Pipeline.

## Neues Projekt aus diesem Template ableiten

1. Leeres Repo anlegen (`foxcris/<projekt-name>`) und klonen.
2. Folgende Dateien übernehmen und anpassen:
   - `AGENTS.md` — Agent-/Projektregeln (Titelzeile anpassen)
   - `docs/requirements.md` — echte Anforderungen eintragen (REQ-###)
   - `docs/test-plan.md` — Testfälle + Traceability (TEST-###)
   - `docs/architecture.md` — Bausteine, Datenflüsse, Betrieb
   - `docs/data-protection.md` — Datenminimierung, Verschlüsselung
   - `docs/project-facts.md` — projektspezifische Fakten (keine Regeln!)
   - `.github/workflows/ci.yml` — pytest + trivy
3. `.trivyignore` nur mit Begründung (Kommentarzeile) pflegen.

## Kernprinzipien

- **Anforderungen zuerst**: keine Umsetzung ohne `REQ-###`-Eintrag in
  `docs/requirements.md`.
- **Abdeckung erzwungen**: der Meta-Test
  `tests/test_requirements_coverage.py` failt die Pipeline, wenn eine
  REQ ohne Testreferenz bleibt.
- **Datenschutz**: Datenminimierung, Secrets nur via Environment,
  Details in `docs/data-protection.md`.
- **Security-Scan**: Trivy (fs + image), CRITICAL/HIGH = Fail.

## Beispiel-Struktur

```
AGENTS.md
CHANGELOG.md
docs/
  requirements.md      # REQ-### Tabelle
  test-plan.md         # TEST-### ↔ REQ-Traceability
  architecture.md
  data-protection.md
  project-facts.md     # Projektwissen, das keine Regel ist
tests/
  test_requirements_coverage.py   # Meta-Test (nicht deaktivieren)
  test_example.py                 # Referenz-Muster (# REQ-001)
.github/
  workflows/ci.yml     # lint (ruff) + pytest + trivy
  dependabot.yml       # wöchentliche Dependency-Updates
```

## AGENTS.md vs. docs/project-facts.md

- **AGENTS.md** = verbindliche Regeln; bleibt so nah wie möglich am
  Template-Text, wird nur minimal projektspezifisch angepasst.
- **docs/project-facts.md** = projektspezifisches Wissen (Eigenheiten,
  Fehlercodes, IDs, Einschränkungen, Betrieb) — alles, was kein Regel-
  charakter hat, gehört hierhin, nicht in die AGENTS.md.
