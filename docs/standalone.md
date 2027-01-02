# witness_register as a separated copy

This repository is the whole of the Shared Witness Register. It carries its
own Python package, tests, documentation, and manuscript sources. It is a
shared register standing BESIDE the line set, and — by design more than any
sibling — it is complete on its own: its entire architecture is that the
lines' reports arrive by value, never by import.

## What a separated copy is

The sibling works —
[red_line](https://github.com/docxology/red_line),
[black_line](https://github.com/docxology/black_line),
[golden_line](https://github.com/docxology/golden_line),
[white_line](https://github.com/docxology/white_line),
[silver_line](https://github.com/docxology/silver_line),
[violet_line](https://github.com/docxology/violet_line_public),
[blue_line](https://github.com/docxology/blue_line),
[green_line](https://github.com/docxology/green_line),
[copper_line](https://github.com/docxology/copper_line),
[iron_line](https://github.com/docxology/iron_line), and the set reader
[line_set](https://github.com/docxology/line_set) — live in their own
repositories. A separated copy of this one is a clone held on its own, with
no sibling checkout beside it and no monorepo around it. This document
states what that copy can do and what it cannot.

Source availability can be optional or access-controlled. A stored envelope
or declared roster member does not imply a current runnable source checkout.
The current cohort uses public release custody for Violet, Copper, and
Iron. Their reviewed synthetic envelopes retain the empty source references
emitted by their exporters. Full private provenance and replay evidence from
the historical editions remain outside public Witness.

## What it can do alone

From a clone of this repository and nothing else:

- Install: `pyproject.toml` declares `dependencies = []`. The package is
  pure standard library on Python 3.11 or later; the `dev` group contains
  pytest, pytest-cov, Ruff, and mypy. Follow the [quickstart](quickstart.md) to
  install the locked development environment.
- Run the full test suite and meet the branch-coverage gate
  (`fail_under = 90`), including the 3×3 witness battery, the 12-defect
  invariant battery, and every positive control.
- Intake any envelope that follows the published
  `line.report-envelope/1.0` shape — from a line repository, from a file,
  or hand-built — because the contract is a data shape, not a dependency.
  Intake reports unknown fields and can replay stored records bearing the
  register's recognized envelope record schema.

The standalone consumer test builds the current wheel and source distribution,
installs each into a separate non-editable virtual environment, and starts its
Python with `-I` from a temporary directory. Only installed packages and the
standard library are available: no repository source-path injection, scripts,
sibling packages, or reader. The consumer receives the actual current ten
envelopes and authored cohort records as copied JSON data. Public APIs perform
intake, sealing, append-only updates, chain verification, and held projection,
comparing their results to the pinned co-registration. Behavioral guards retain
opaque native status, report references and nonclaims, distinct native subjects,
and the exact source references supplied by each current exporter. The separate
source-cohort integration test exercises the repository's builder; installed
consumers do not import it. No source scanner or docstring wording assertion is
needed to enforce this isolation, and the project's no-mock policy is unchanged.

## What it cannot do alone

**Render the publication bundle.** `output/pdf/witness_register_combined.pdf`
and the web bundle are written by the `docxology/template` render engine,
which is a separate repository. The [render guide](quickstart.md#render-the-manuscript)
uses the pinned engine. The standalone package APIs and tests work without
those publication artifacts.

**Verify a chain tip against the world.** The code states this limitation
itself: an append-only chain's tip is unbound without EXTERNAL anchoring.
`seal_tip` hands you the digest; anchoring it is your infrastructure's job,
not this package's claim.

**Fetch a line's native report.** An envelope's `report_ref` is a digest
pointer. Dereferencing it requires the exporting line's repository or
archive; the register stores the pointer and the non-claims that rode with
it, nothing more.
