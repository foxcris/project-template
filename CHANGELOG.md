# Changelog

Format: [Keep a Changelog](https://keepachangelog.com/de/1.1.0/),
Versionierung nach [SemVer](https://semver.org/).

## [Unreleased]

### Added

- Projekt-Template: AGENTS.md, Dokumentations-Baseline
  (requirements, test-plan, architecture, data-protection),
  CI-Pipeline mit pytest + ruff + trivy, Dependabot
- AGENTS.md: Agent-Arbeitsweise (prüfen ≠ fixen, Freigabe,
  Working-Directory, Secret-Leak-Protokoll)
- AGENTS.md: KI-Code- und Supply-Chain-Regeln (Slopsquatting-Schutz,
  Review-Pflicht, Prompt-Hygiene)
- AGENTS.md: Branch- und Tag-Regeln (geschützter Default-Branch,
  Naming, Merge, SemVer-Tags)
- AGENTS.md: Agenten-Orchestrierung (Master/Worker mit
  Verifikations-Checkliste)
- AGENTS.md: Issue-Bearbeitung (Scope-Prüfung, Umsetzungsvorschlag
  zur Freigabe, `fixes #N`-Kopplung)
- docs/project-facts.md: feste Ablage für projektspezifisches Wissen
  (Eigenheiten, Fehlercodes, IDs, Einschränkungen, Betrieb) —
  entlastet die AGENTS.md von Fakten ohne Regelcharakter
