# Versioning and releases

`witness_register` uses CalVer `YYYY.MM.DD[.N]` for new development. The version
must agree in `pyproject.toml`, the package `__version__` when present,
`CITATION.cff`, and the newest versioned `CHANGELOG.md` heading.

Current development version: `2026.12.30` (unreleased). The latest tagged
edition remains [0.6.1](../releases/v0.6.1.md). Historical envelopes and
archives retain their original versions.

Before release: regenerate derived docs, run tests, add release notes under
`docs/releases/`, and tag only with maintainer authorization. Never move or
delete tags or minted DOIs.
