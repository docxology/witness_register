# Testing

CI (`.github/workflows/ci.yml`) installs the package and test dependencies and runs `python -m pytest -q`.

Run the local test checks with:

```bash
python -m pytest -q
```

Keep tests deterministic, offline, and based on real files or crafted temporary fixtures.
