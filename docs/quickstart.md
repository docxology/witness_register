# Use and verify the Witness Register

## Install and inspect a public envelope

Install Git and uv. The standalone package supports Python 3.11 and later.
The following source verification commands use Python 3.14 and the committed
lockfile. Run them from the checkout root.

```bash
uv sync --locked --python 3.14 --all-groups
uv run --no-sync --python 3.14 python - <<'PY'
import json
from pathlib import Path

from witness_register import genesis_state, intake_envelope, project

path = Path("data/envelopes/releases/v0.4.0-element-admission/red_line_worked.json")
record, issues = intake_envelope(json.loads(path.read_text(encoding="utf-8")))
assert record is not None, issues
state = genesis_state("documentation-example", "2026-11-09", envelopes=(record,))
posture = project(state, declared_next_use="inspect the recorded envelope")
print(posture)
PY
```

The example reads one historical public export. Its projection describes the
recorded state for the declared use. [Claim boundaries](claim_boundaries.md)
explain what that result can establish.

## Native verification

Install `rsvg-convert` from librsvg for the figure checks. From the repository
root, use the locked environment set up above.

```bash
uv run --no-sync --python 3.14 python scripts/build_figures.py
uv run --no-sync --python 3.14 pytest tests/ --cov=src --cov-branch -q
uv run --no-sync --python 3.14 ruff check src tests scripts
uv run --no-sync --python 3.14 mypy src/witness_register --check-untyped-defs
uv run --no-sync --python 3.14 ruff format --check src tests scripts
```

The native build writes SVG and PNG plates and their figure registry into
`output/figures/`. The tests check deterministic regeneration, relative
documentation links, and consumption from the installed wheel and source
distribution in isolation.

## Render the manuscript

Install `rsvg-convert`, Pandoc with matching pandoc-crossref, XeLaTeX, and the
[template's required TeX packages](https://github.com/docxology/template/blob/9a258000e7d762e77f554fe416d1aa21f269d7ee/docs/usage/output-formats.md).
The template workflow below uses Pandoc 3.14 and the pandoc-crossref 0.3.26b
release built for it.

From an isolated Witness Register worktree, use the
[qualified Template revision](https://github.com/docxology/template/commit/9a258000e7d762e77f554fe416d1aa21f269d7ee).
The opening graphics replay the released cohort and use the registered
SVG sources for the cover and three pages before Contents.

```bash
(
  set -e
  project_root="$(pwd -P)"
  TEMPLATE_REV="9a258000e7d762e77f554fe416d1aa21f269d7ee"
  if [ -z "${TEMPLATE:-}" ]; then
    TEMPLATE="$(mktemp -d)/template"
    git clone https://github.com/docxology/template.git "$TEMPLATE"
    git -C "$TEMPLATE" switch --detach "$TEMPLATE_REV"
  fi
  test "$(git -C "$TEMPLATE" rev-parse HEAD)" = "$TEMPLATE_REV"
  git -C "$TEMPLATE" submodule update --init -- infrastructure/steganography/kmyth
  uv sync --locked --python 3.14 --all-groups
  uv run --no-sync --python 3.14 python scripts/build_figures.py

  cd "$TEMPLATE"
  uv sync --locked --no-dev --python 3.14
  mkdir -p projects/working
  ln -s "$project_root" projects/working/witness_register
  uv run --no-sync python scripts/pipeline/stage_03_render.py --project working/witness_register --skip-manuscript-hydration
  uv run --no-sync python scripts/pipeline/stage_04_validate.py --project working/witness_register
)
```

The renderer uses [the authored manuscript](manuscript/README.md) and the
worktree's generated figures. Open `output/pdf/witness_register_combined.pdf`
and `output/web/index.html` in `"$project_root"`. Check the ordered sections,
citations, and figure plates against the manuscript index. Stage 04 writes
the validation report and rendered-provenance receipt under `output/reports/`.
Local rendering and validation leave the historical release packets intact.
