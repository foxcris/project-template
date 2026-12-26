"""Example test.

Demonstrates the REQ-reference pattern: a test comments its
requirement ID (`# REQ-001`) so the meta-test in
tests/test_requirements_coverage.py can map it.
"""

import re
from pathlib import Path


def test_requirements_doc_has_table():
    # REQ-001: requirement entries are machine-readable here
    text = (Path(__file__).resolve().parent.parent / 'docs' / 'requirements.md').read_text(encoding='utf-8')
    assert '| REQ-001' in text
