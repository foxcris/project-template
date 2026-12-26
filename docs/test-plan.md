# Testplan

Zuordnung Testfälle ↔ Anforderungen. Der Meta-Test
`tests/test_requirements_coverage.py` prüft, dass jede `REQ-###` in
`tests/` referenziert wird und die TEST-IDs existieren.

## Testfälle

| ID | Testdatei | Anforderung | Inhalt |
|----|-----------|-------------|--------|
| TEST-001 | `tests/test_example.py` | REQ-001 | Beispiel-Test; zeigt REQ-Referenz per Kommentar |

## Regeln

- Jeder Test referenziert seine `REQ-###` im Kommentar
  (`# REQ-###`) und optional im Testnamen (`test_req_001_...`).
- Anforderungen im Abschnitt „Nicht testbare Anforderungen" der
  `docs/requirements.md` sind von der Meta-Prüfung ausgenommen
  (Stichwort „Manuell verifiziert" statt automatisiertem Test).
- Der Meta-Test darf nicht entfernt oder abgeschaltet werden;
  Ausnahmen nur mit Begründung in diesem Dokument.
