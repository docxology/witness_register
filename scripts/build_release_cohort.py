"""Replay the explicitly authored release cohort; no native verdict interpretation."""

from __future__ import annotations

import argparse
from pathlib import Path

from witness_register.cohort import build_cohort
from witness_register.serialization import canonical_json


def main() -> None:
    """Write deterministic replay evidence from the committed release manifest."""
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "directory",
        type=Path,
    )
    args = parser.parse_args()
    payload = build_cohort(args.directory)
    (args.directory / "co_registration.json").write_text(
        canonical_json(payload) + "\n", encoding="utf-8"
    )


if __name__ == "__main__":
    main()
