"""Example test.

Demonstrates the REQ-reference pattern: a test comments its
requirement ID (`# REQ-001`) so the meta-test in
tests/test_requirements_coverage.py can map it.
"""

from pathlib import Path


def test_requirements_doc_has_table():
    # REQ-001: requirement entries are machine-readable here
    req_file = Path(__file__).resolve().parent.parent / "docs" / "requirements.md"
    assert "| REQ-001" in req_file.read_text(encoding="utf-8")
