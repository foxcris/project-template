# Anforderungsdokumentation

Jede Anforderung hat eine stabile ID (`REQ-###`) und einen zugeordneten
Test. Anforderungen werden hier gepflegt — nicht im Code, nicht in
Commits. Änderungen an bestehenden Anforderungen werden nachgezogen,
nicht weggelöscht (Historie liegt in git).

## Format

| ID | Titel | Beschreibung | Status | Abgedeckt durch |
|----|-------|--------------|--------|-----------------|
| REQ-001 | Beispiel-Anforderung | Demonstriert das Template-Muster: jede REQ hat genau einen Eintrag mit Titel, Beschreibung und Testzuordnung. | offen | TEST-001 |

## Abgedeckte Anforderungen

| ID | Titel | Beschreibung | Status | Abgedeckt durch |
|----|-------|--------------|--------|-----------------|
| REQ-001 | Beispiel-Anforderung | Muster-Anforderung; zeigt ID, Titel, Status und Testzuordnung. Löschen, sobald echte Anforderungen existieren. | offen | TEST-001 |

## Nicht testbare Anforderungen

Anforderungen, die nicht automatisiert prüfbar sind (z. B.
Datenminimierung, Löschkonzept), werden hier dokumentiert und
regelmäßig manuell verifiziert:

| ID | Titel | Beschreibung | Letzte Prüfung |
|----|-------|--------------|----------------|
| REQ-100 | Datenminimierung | Es werden nur die für den Zweck nötigen Daten verarbeitet und gespeichert; Löschkonzept in `docs/data-protection.md`. | — |

## Traceability

Testfälle zu den REQ-IDs sind in `docs/test-plan.md` gelistet; die
Tests selbst referenzieren ihre REQ-ID im Kommentar
(`# REQ-###`) und im Testnamen.
