# Verification — witness_register

Run these checks from a clean checkout:

```bash
python -m pytest -q
```

| Surface | Verified by |
| --- | --- |
| Tests | CI (`.github/workflows/ci.yml`) installs the package and test dependencies and runs `python -m pytest -q`. |
| Repository standard | `scripts/check_compliance.py --root .` from the docxology public repository standard tooling |
| Manuscript sources | every section listed in `docs/manuscript/config.yaml` exists, is non-empty, and contains no unresolved placeholders |
| Versioning | version `2026.12.30` is aligned across `pyproject.toml`, `CITATION.cff`, `CHANGELOG.md`, and package metadata where present |

## Expected results

All commands above pass from a clean checkout. Record exact command output when
changing results, figures, or manuscript claims.
