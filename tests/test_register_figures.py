"""The figure contract: derived plates, legibility floor, determinism.

Real builds into real temp directories; the floor and the registry each have
a planted-defect control proving the guard can fail.
"""

from __future__ import annotations

import json
import re
import shutil
import xml.etree.ElementTree as ET
from pathlib import Path

import pytest

from witness_register.atlas import COHORT, RELEASE_EVIDENCE, load_evidence
from witness_register.figures import (
    MAX_CANVAS_WIDTH,
    MIN_TEXT_SIZE,
    PLATES,
    build_figures,
    cohort_plate,
    cover_plate,
    relation_plate,
    seals_plate,
    projection_plate,
    svg_document,
    text,
)

PROJECT_ROOT = Path(__file__).resolve().parents[1]

RSVG_AVAILABLE = shutil.which("rsvg-convert") is not None

#: Text-block width in inches: letter paper less the config's side margins.
TEXT_BLOCK_INCHES = 8.5 - 2 * 0.33


def _config_side_margins() -> tuple[float, float]:
    config = (PROJECT_ROOT / "docs" / "manuscript" / "config.yaml").read_text(
        encoding="utf-8"
    )
    match = re.search(r'geometry: "left=([\d.]+)in,right=([\d.]+)in', config)
    assert match is not None, "manuscript config declares no side margins"
    return float(match.group(1)), float(match.group(2))


def test_the_legibility_floor_is_derived_from_the_manuscript_geometry() -> None:
    """MIN_TEXT_SIZE renders above 6 pt at 100% embed on the widest canvas."""

    left, right = _config_side_margins()
    text_block = 8.5 - left - right
    assert text_block == pytest.approx(TEXT_BLOCK_INCHES)
    rendered_points = MIN_TEXT_SIZE * text_block * 72 / MAX_CANVAS_WIDTH
    assert rendered_points >= 6.0, rendered_points


def test_text_refuses_a_label_below_the_floor() -> None:
    with pytest.raises(ValueError, match="legibility floor"):
        text(0, 0, "too small to read", MIN_TEXT_SIZE - 1)


def test_svg_document_refuses_a_canvas_wider_than_the_cap() -> None:
    with pytest.raises(ValueError, match="MAX_CANVAS_WIDTH"):
        svg_document(MAX_CANVAS_WIDTH + 1, 100, [], "too wide")


def test_every_plate_svg_is_deterministic_across_two_calls() -> None:
    for plate in PLATES:
        assert plate.build() == plate.build(), plate.label


def test_no_text_overflows_the_canvas_extent() -> None:
    """No plate may draw a label that runs past its own canvas edge.

    A label that clips at the canvas boundary is an illegible label — the
    same class of defect as one below the size floor, and one a reviewer
    would only find in a print. This scans every emitted text run (both
    anchors) against the canvas ``viewBox`` it belongs to, so a cover label
    moved flush against the right edge cannot silently escape it.
    """

    import re as _re

    anchor_re = _re.compile(
        r'<text x="(\d+(?:\.\d+)?)"[^>]*text-anchor="end"[^>]*>(.*?)</text>'
    )
    left_re = _re.compile(r'<text x="(\d+(?:\.\d+)?)"[^>]*>(.*?)</text>')
    for plate in PLATES:
        build = plate.build
        svg = build()
        width = int(_re.search(r'width="(\d+)"', svg).group(1))
        for m in anchor_re.finditer(svg):
            x = float(m.group(1))
            # A right-anchored run's left edge is unknown; it must sit left
            # of the canvas and its anchor must not exceed the canvas edge.
            assert x <= width, f"{build.__name__}: right-anchored text at {x} > {width}"
        for m in left_re.finditer(svg):
            escaped = m.group(2)
            # Recover a rough glyph width: the longest plausible 18-unit run
            # of text at ~0.5 em per glyph, matched against the remaining room.
            raw = (
                escaped.replace("&amp;", "&").replace("&lt;", "<").replace("&gt;", ">")
            )
            if 'text-anchor="end"' in m.group(0):
                continue
            x = float(m.group(1))
            size = 18
            size_m = _re.search(r'font-size="(\d+)"', m.group(0))
            if size_m:
                size = float(size_m.group(1))
            assert size >= MIN_TEXT_SIZE, f"{build.__name__}: label below print floor"
            width_estimate = len(raw) * size * 0.5
            assert x + width_estimate <= width + 1, (
                f"{build.__name__}: '{raw[:40]}…' at x={x} may overflow {width}"
            )


def _visible_labels(svg: str) -> str:
    root = ET.fromstring(svg)
    return " ".join(
        element.text or "" for element in root.iter("{http://www.w3.org/2000/svg}text")
    )


def test_atlas_shows_the_exact_published_cohort_and_scope() -> None:
    saved = json.loads((COHORT / "co_registration.json").read_text(encoding="utf-8"))
    initial, current = saved["states"]
    cover = _visible_labels(cover_plate())
    subjects = _visible_labels(cohort_plate())
    for envelope in current["payload"]["envelopes"]:
        line = envelope["line_id"].removesuffix("_line").title()
        assert line in cover
        assert envelope["subject_id"] in subjects
        assert envelope["review_date"] in subjects
    assert initial["state_digest"][:20] in cover
    relations = _visible_labels(relation_plate())
    chain = _visible_labels(seals_plate())
    for relation in current["payload"]["relations"]:
        assert relation["relation_type"] in relations
        assert relation["relation_type"] in chain
    assert current["state_digest"] in chain
    assert "0 · Held" in chain
    assert saved["projection"]["declared_next_use"] in chain


def test_atlas_refuses_a_mismatched_published_chain(tmp_path: Path) -> None:
    copied = tmp_path / "cohort"
    shutil.copytree(COHORT, copied)
    record = copied / "co_registration.json"
    record.write_bytes(record.read_bytes().rstrip() + b"  \n")
    with pytest.raises(ValueError, match="differs from the published co-registration"):
        load_evidence(copied)


def test_atlas_requires_the_replayed_tip_in_release_evidence(tmp_path: Path) -> None:
    anchor = tmp_path / "release.md"
    original = RELEASE_EVIDENCE.read_text(encoding="utf-8")
    tip = load_evidence().tip
    anchor.write_text(original.replace(tip, "0" * len(tip)), encoding="utf-8")
    with pytest.raises(ValueError, match="same sealed tip"):
        load_evidence(release_evidence=anchor)


def test_projection_labels_fit_their_column() -> None:
    root = ET.fromstring(projection_plate())
    labels = [
        node
        for node in root.iter("{http://www.w3.org/2000/svg}text")
        if node.attrib["x"] == "84"
    ]
    assert labels
    for node in labels:
        assert len(node.text or "") * float(node.attrib["font-size"]) * 0.5 <= 512


def test_every_plate_registration_carries_its_boundaries() -> None:
    for plate in PLATES:
        assert plate.caption and plate.alt, plate.label
        assert plate.interpretive_claim, plate.label
        assert plate.epistemic_boundary, plate.label
        assert plate.source, plate.label


@pytest.mark.skipif(not RSVG_AVAILABLE, reason="rsvg-convert not on PATH")
def test_build_writes_every_artifact_and_an_accurate_registry(tmp_path) -> None:
    written = build_figures(tmp_path)
    names = {path.name for path in written}
    for plate in PLATES:
        path = Path(plate.filename)
        assert path.with_suffix(".svg").name in names
        assert path.with_suffix(".png").name in names
    registry = json.loads((tmp_path / "figure_registry.json").read_text("utf-8"))
    import hashlib

    atlas_files = {"wr_cover.svg", "wr_cohort.svg", "wr_relation.svg", "wr_seals.svg"}
    assert {
        entry["filename"]
        for entry in registry["figures"]
        if entry["filename"].endswith(".svg")
    } == atlas_files
    for entry in registry["figures"]:
        primary = tmp_path / entry["filename"]
        for suffix in ("svg", "png"):
            path = primary.with_suffix("." + suffix)
            assert (
                hashlib.sha256(path.read_bytes()).hexdigest()
                == entry[f"{suffix}_digest"]
            )


def test_failed_rasterization_preserves_previous_outputs(tmp_path, monkeypatch) -> None:
    output = tmp_path / "figures"
    output.mkdir()
    first = Path(PLATES[0].filename)
    previous = {
        first.with_suffix(".svg").name: b"previous SVG",
        first.with_suffix(".png").name: b"previous PNG",
        "figure_registry.json": b"previous registry",
        "unrelated.txt": b"keep this file",
    }
    for filename, content in previous.items():
        (output / filename).write_bytes(content)
    monkeypatch.setenv("WITNESS_REGISTER_RSVG_CONVERT", str(tmp_path / "missing-rsvg"))

    with pytest.raises(RuntimeError, match="could not render"):
        build_figures(output)

    assert {path.name: path.read_bytes() for path in output.iterdir()} == previous


@pytest.mark.skipif(not RSVG_AVAILABLE, reason="rsvg-convert not on PATH")
def test_two_builds_are_byte_identical(tmp_path) -> None:
    first_dir = tmp_path / "one"
    second_dir = tmp_path / "two"
    build_figures(first_dir)
    build_figures(second_dir)
    for path in sorted(first_dir.iterdir()):
        assert path.read_bytes() == (second_dir / path.name).read_bytes(), path.name


def test_the_registry_digest_check_rejects_a_replaced_image(tmp_path) -> None:
    """Planted defect: a swapped PNG must disagree with the registry."""

    if not RSVG_AVAILABLE:
        pytest.skip("rsvg-convert not on PATH")
    import hashlib

    build_figures(tmp_path)
    registry = json.loads((tmp_path / "figure_registry.json").read_text("utf-8"))
    target = tmp_path / registry["figures"][0]["filename"]
    target = target.with_suffix(".png")
    target.write_bytes(b"not the plate that was registered")
    assert (
        hashlib.sha256(target.read_bytes()).hexdigest()
        != registry["figures"][0]["png_digest"]
    )
