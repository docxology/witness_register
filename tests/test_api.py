"""Public surface discipline and version bindings across every copy."""

from __future__ import annotations

import re
from pathlib import Path

import witness_register

PROJECT_ROOT = Path(__file__).resolve().parents[1]


def test_all_is_sorted_and_complete() -> None:
    assert witness_register.__all__ == sorted(witness_register.__all__)
    for name in witness_register.__all__:
        assert getattr(witness_register, name) is not None


def test_all_has_no_duplicates() -> None:
    assert len(witness_register.__all__) == len(set(witness_register.__all__))


def test_version_matches_pyproject() -> None:
    text = (PROJECT_ROOT / "pyproject.toml").read_text(encoding="utf-8")
    match = re.search(r'^version = "([^"]+)"$', text, re.MULTILINE)
    assert match is not None
    assert match.group(1) == witness_register.__version__


def test_version_matches_locked_package() -> None:
    lock = (PROJECT_ROOT / "uv.lock").read_text()
    match = re.search(r'name = "witness-register"\nversion = "([^"]+)"', lock)
    assert match is not None
    assert match.group(1) == witness_register.__version__


def test_version_matches_manuscript_config() -> None:
    text = (PROJECT_ROOT / "docs" / "manuscript" / "config.yaml").read_text(
        encoding="utf-8"
    )
    match = re.search(r'version: "([^"]+)"', text)
    assert match is not None
    assert match.group(1) == witness_register.__version__


def test_development_version_has_one_planned_changelog_entry() -> None:
    text = (PROJECT_ROOT / "CHANGELOG.md").read_text(encoding="utf-8")
    headings = [line for line in text.splitlines() if line.startswith("## ")]
    planned = f"## [{witness_register.__version__}] (planned)"
    assert headings[:2] == ["## Unreleased", planned]
    assert sum(witness_register.__version__ in line for line in headings) == 1


def test_the_envelope_schema_is_the_published_literal() -> None:
    assert witness_register.ENVELOPE_SCHEMA == "line.report-envelope/1.0"
