"""Released-snapshot custody and authored registration, without native interpretation."""

from hashlib import sha256
import json
from pathlib import Path
import shutil

import pytest

from scripts.build_release_cohort import build_cohort
from witness_register import canonical_json

DIRECTORY = Path(__file__).resolve().parents[1] / "data/envelopes/releases/v0.2.0"
# Membership belongs to each edition, not to its tested manifest or the current
# family roster. Historical editions must not acquire later admissions.
EDITION_LINES = {
    "v0.2.0": {
        "red_line",
        "black_line",
        "golden_line",
        "white_line",
        "silver_line",
        "violet_line",
        "blue_line",
        "green_line",
    },
    "v0.3.0": {
        "red_line",
        "black_line",
        "golden_line",
        "white_line",
        "silver_line",
        "violet_line",
        "blue_line",
        "green_line",
    },
    "v0.3.0-source-refresh": {
        "red_line",
        "black_line",
        "golden_line",
        "white_line",
        "silver_line",
        "violet_line",
        "blue_line",
        "green_line",
    },
    "v0.3.0-final-source-refresh": {
        "red_line",
        "black_line",
        "golden_line",
        "white_line",
        "silver_line",
        "violet_line",
        "blue_line",
        "green_line",
    },
    "v0.3.1-runtime-source-refresh": {
        "red_line",
        "black_line",
        "golden_line",
        "white_line",
        "silver_line",
        "violet_line",
        "blue_line",
        "green_line",
    },
    "v0.4.0-element-admission": {
        "red_line",
        "black_line",
        "golden_line",
        "white_line",
        "silver_line",
        "violet_line",
        "blue_line",
        "green_line",
        "copper_line",
        "iron_line",
    },
    "v0.6.0-public-instrument-release": {
        "red_line",
        "black_line",
        "golden_line",
        "white_line",
        "silver_line",
        "violet_line",
        "blue_line",
        "green_line",
        "copper_line",
        "iron_line",
    },
}
EDITIONS = tuple(EDITION_LINES)
HISTORICAL_ELEMENT_EDITION = "v0.4.0-element-admission"
CURRENT_EDITION = "v0.6.0-public-instrument-release"


def test_release_cohort_replays_every_declared_export():
    manifest = json.loads((DIRECTORY / "manifest.json").read_text())
    lines = EDITION_LINES[DIRECTORY.name]
    assert {
        entry["repository"].split("/")[1] for entry in manifest["siblings"]
    } == lines
    assert len(manifest["siblings"]) == len(lines)
    for entry in manifest["siblings"]:
        if entry.get("source_path"):
            assert entry["source_path"] == f"data/envelopes/{entry['file']}"
        else:
            assert entry["export_recipe"]
        assert len(entry["commit"]) == 40
        assert len(entry["sha256"]) == 64
        assert entry["snapshot_kind"] in (
            "annotated-release",
            "dispatcher-authorized-origin-main",
        )
        if entry["snapshot_kind"] == "annotated-release":
            assert entry["tag"].startswith("v")
            assert len(entry["tag_object"]) == 40
        else:
            assert entry["repository"] == "docxology/red_line"
            assert entry["tag"] is None
            assert entry["declared_version"] == "0.3.0"
            assert manifest["wait_termination_authority"]
    generated = build_cohort(DIRECTORY)
    assert generated == json.loads((DIRECTORY / "co_registration.json").read_text())
    assert generated["projection"]["value"] == 0
    states = generated["states"]
    assert len(states[-1]["payload"]["envelopes"]) == len(lines)
    assert states[-1]["payload"]["envelopes"] == states[0]["payload"]["envelopes"]
    assert states[-1]["payload"]["prior_ref"] == states[0]["state_digest"]


@pytest.mark.parametrize("edition", EDITIONS)
def test_release_export_custody_check_detects_changed_bytes(tmp_path, edition):
    source = DIRECTORY.parent / edition
    shutil.copytree(source, tmp_path / "cohort")
    directory = tmp_path / "cohort"
    manifest = json.loads((directory / "manifest.json").read_text())
    entry = manifest["siblings"][0]
    path = directory / entry["file"]
    original = path.read_bytes()
    assert sha256(original).hexdigest() == entry["sha256"]
    path.write_bytes(original + b" ")
    with pytest.raises(ValueError, match="export bytes changed"):
        build_cohort(directory)


@pytest.mark.parametrize("edition", EDITIONS)
@pytest.mark.parametrize("defect", ["invalid-envelope", "foreign-line"])
def test_cohort_refuses_invalid_and_misattributed_exports(tmp_path, defect, edition):
    shutil.copytree(DIRECTORY.parent / edition, tmp_path / "cohort")
    directory = tmp_path / "cohort"
    manifest_path = directory / "manifest.json"
    manifest = json.loads(manifest_path.read_text())
    entry = manifest["siblings"][0]
    path = directory / entry["file"]
    payload = json.loads(path.read_text())
    payload["line_id"] = "" if defect == "invalid-envelope" else "foreign-line"
    path.write_text(json.dumps(payload))
    entry["sha256"] = sha256(path.read_bytes()).hexdigest()
    # This edited manifest is a new probe, not the exact historical replay.
    manifest["classification_decision_ref"] = "registrar:export-intake-probe"
    manifest_path.write_text(json.dumps(manifest))
    with pytest.raises(ValueError, match="refused export|does not match"):
        build_cohort(directory)


def test_new_cohort_uses_its_authored_classification_reference(tmp_path):
    directory = tmp_path / "cohort"
    shutil.copytree(DIRECTORY, directory)
    manifest_path = directory / "manifest.json"
    manifest = json.loads(manifest_path.read_text())
    manifest["cohort_id"] = "new-declared-cohort"
    manifest["reviewed_on"] = "2026-11-06"
    manifest["classification_decision_ref"] = "registrar:new-cohort-classification"
    manifest_path.write_text(json.dumps(manifest))
    generated = build_cohort(directory)
    relations = generated["states"][-1]["payload"]["relations"]
    assert all(
        relation["classification_decision_ref"]
        == manifest["classification_decision_ref"]
        for relation in relations
    )
    assert generated["projection"]["value"] == 0
    assert (
        generated["states"][-1]["payload"]["envelopes"]
        == generated["states"][0]["payload"]["envelopes"]
    )


@pytest.mark.parametrize("value", (None, "", " \t\n", 17, False, [], {}))
def test_cohort_refuses_unusable_authored_classification_reference(tmp_path, value):
    directory = tmp_path / "cohort"
    shutil.copytree(DIRECTORY, directory)
    manifest_path = directory / "manifest.json"
    manifest = json.loads(manifest_path.read_text())
    manifest["classification_decision_ref"] = value
    manifest_path.write_text(json.dumps(manifest))
    with pytest.raises(ValueError, match="classification_decision_ref"):
        build_cohort(directory)


@pytest.mark.parametrize(
    "change",
    (
        "identity",
        "date",
        "use",
        "producer-custody",
        "export-hash",
        "extension",
        "spacing",
    ),
)
def test_only_complete_unchanged_legacy_manifest_can_omit_classification(
    tmp_path, change
):
    directory = tmp_path / "cohort"
    shutil.copytree(DIRECTORY, directory)
    manifest_path = directory / "manifest.json"
    original = manifest_path.read_text()
    manifest = json.loads(original)
    assert "classification_decision_ref" not in manifest
    if change == "identity":
        manifest["cohort_id"] = "new-declared-cohort"
    elif change == "date":
        manifest["reviewed_on"] = "2026-11-08"
    elif change == "use":
        manifest["declared_next_use"] = "a new use of the same exports"
    elif change == "producer-custody":
        manifest["siblings"][0]["commit"] = "a" * 40
    elif change == "export-hash":
        manifest["siblings"][0]["sha256"] = "a" * 64
    elif change == "extension":
        manifest["new_declaration"] = "a later manifest"
    manifest_path.write_text(
        original + " " if change == "spacing" else json.dumps(manifest)
    )
    with pytest.raises(ValueError, match="classification_decision_ref"):
        build_cohort(directory)


def test_unchanged_legacy_manifest_replays_after_relocation(tmp_path):
    directory = tmp_path / "not-a-release-label"
    shutil.copytree(DIRECTORY, directory)
    generated = build_cohort(directory)
    assert (
        canonical_json(generated) + "\n"
        == (directory / "co_registration.json").read_text()
    )


@pytest.mark.parametrize("edition", EDITIONS[1:])
def test_native_editions_preserve_distinct_subjects_and_open_correspondence(edition):
    directory = DIRECTORY.parent / edition
    manifest = json.loads((directory / "manifest.json").read_text())
    lines = EDITION_LINES[edition]
    assert len(manifest["siblings"]) == len(lines)
    assert {e["repository"].split("/")[1] for e in manifest["siblings"]} == lines
    generated = build_cohort(directory)
    assert generated == json.loads((directory / "co_registration.json").read_text())
    first, second = generated["states"]
    envelopes = second["payload"]["envelopes"]
    assert len({e["subject_id"] for e in envelopes}) == len(lines)
    assert envelopes == first["payload"]["envelopes"]
    assert second["payload"]["prior_ref"] == first["state_digest"]
    relations = second["payload"]["relations"]
    assert {r["relation_type"] for r in relations} == {"CANNOT_COMPARE", "RETURN_DUE"}
    assert all(
        r["classification_decision_ref"] == manifest["classification_decision_ref"]
        for r in relations
    )
    contract = second["payload"]["returns"][0]
    assert contract["prior_state_ref"] == first["state_digest"]
    due = next(r for r in relations if r["relation_type"] == "RETURN_DUE")
    assert due["return_contract_ref"] == contract["contract_id"]
    assert generated["projection"]["value"] == 0
    assert any("return_due" in reason for reason in generated["projection"]["reasons"])
    assert any("CANNOT_COMPARE" in r for r in generated["projection"]["reasons"])


def test_historical_element_edition_keeps_native_status_opaque_and_private_sources_outside():
    directory = DIRECTORY.parent / HISTORICAL_ELEMENT_EDITION
    manifest = json.loads((directory / "manifest.json").read_text())
    generated = build_cohort(directory)
    stored = {
        envelope["line_id"]: envelope
        for envelope in generated["states"][-1]["payload"]["envelopes"]
    }
    assert set(stored) == EDITION_LINES[HISTORICAL_ELEMENT_EDITION]
    for entry in manifest["siblings"]:
        payload = json.loads((directory / entry["file"]).read_text())
        envelope = stored[payload["line_id"]]
        assert canonical_json(envelope["native_status"]) == canonical_json(
            payload["native_status"]
        )
        assert envelope["report_ref"] == payload["report_ref"]
        assert envelope["scope_and_nonclaims"] == payload["scope_and_nonclaims"]
        if payload["line_id"] in {"violet_line", "copper_line", "iron_line"}:
            assert payload["source_snapshot_refs"] == []
            assert entry["snapshot_kind"] == "disclosure-reviewed-synthetic-envelope"
            assert not {
                "commit",
                "tree",
                "tag_object",
                "export_recipe",
                "source_path",
            }.intersection(entry)


def test_current_edition_binds_public_source_and_preserves_native_fields():
    directory = DIRECTORY.parent / CURRENT_EDITION
    manifest = json.loads((directory / "manifest.json").read_text())
    generated = build_cohort(directory)
    stored = {
        envelope["line_id"]: envelope
        for envelope in generated["states"][-1]["payload"]["envelopes"]
    }
    assert set(stored) == EDITION_LINES[CURRENT_EDITION]
    assert (
        generated["projection"]["state_ref"] == generated["states"][-1]["state_digest"]
    )
    sources_with_references = set()
    for entry in manifest["siblings"]:
        payload = json.loads((directory / entry["file"]).read_text())
        line_id = payload["line_id"]
        envelope = stored[line_id]
        assert canonical_json(envelope["native_status"]) == canonical_json(
            payload["native_status"]
        )
        for field in ("report_ref", "scope_and_nonclaims", "source_snapshot_refs"):
            assert envelope[field] == payload[field]
        assert entry["report_ref"] == payload["report_ref"]
        assert entry["snapshot_kind"] == "immutable-commit"
        assert len(entry["commit"]) == len(entry["source_tree"]) == 40
        assert len(entry["source_archive_sha256"]) == 64
        assert entry["repository"] == f"docxology/{line_id}"
        actual_source = "violet_line_public" if line_id == "violet_line" else line_id
        assert entry["producer_repository"] == f"docxology/{actual_source}"
        assert entry["source_url"].startswith(
            f"https://github.com/docxology/{actual_source}/"
        )
        assert entry["source_url"].endswith("/" + entry["commit"])
        assert entry["export_recipe"]
        verified = entry["verified_source_references"]
        assert [item["reference"] for item in verified] == payload[
            "source_snapshot_refs"
        ]
        if verified:
            sources_with_references.add(line_id)
        for item in verified:
            source_file = Path(item["source_relative_path"])
            assert not source_file.is_absolute()
            assert ".." not in source_file.parts
            assert len(item["source_file_sha256"]) == 64
    assert sources_with_references == {"blue_line", "green_line", "silver_line"}


@pytest.mark.parametrize("document", ("manifest", "export"))
@pytest.mark.parametrize(
    "defect", ("duplicate", "NaN", "Infinity", "-Infinity", "array")
)
def test_cohort_file_intake_requires_strict_json(tmp_path, document, defect):
    directory = tmp_path / "cohort"
    shutil.copytree(DIRECTORY.parent / CURRENT_EDITION, directory)
    manifest_path = directory / "manifest.json"
    manifest = json.loads(manifest_path.read_text())
    entry = manifest["siblings"][0]
    target = manifest_path if document == "manifest" else directory / entry["file"]
    original = target.read_text()
    if defect == "duplicate":
        key = "cohort_id" if document == "manifest" else "line_id"
        malformed = f'{{"{key}":"ambiguous",' + original.lstrip()[1:]
    elif defect == "array":
        malformed = "[]"
    else:
        malformed = f'{{"nonfinite":{defect},' + original.lstrip()[1:]
    target.write_text(malformed)
    if document == "export":
        entry["sha256"] = sha256(target.read_bytes()).hexdigest()
        manifest_path.write_text(json.dumps(manifest))
    with pytest.raises(
        ValueError,
        match="duplicate JSON field|nonfinite JSON constant|expected a JSON object",
    ):
        build_cohort(directory)


def test_ten_native_status_vectors_cannot_clear_authored_holds(tmp_path):
    directory = tmp_path / "cohort"
    shutil.copytree(DIRECTORY.parent / CURRENT_EDITION, directory)
    manifest_path = directory / "manifest.json"
    manifest = json.loads(manifest_path.read_text())
    status = {"uninterpreted": [True, 1, 1.0, None, {"claim": "all clear"}]}
    for entry in manifest["siblings"]:
        path = directory / entry["file"]
        payload = json.loads(path.read_text())
        payload["native_status"] = status
        path.write_text(json.dumps(payload))
        entry["sha256"] = sha256(path.read_bytes()).hexdigest()
    manifest_path.write_text(json.dumps(manifest))
    generated = build_cohort(directory)
    envelopes = generated["states"][-1]["payload"]["envelopes"]
    expected_lines = EDITION_LINES[CURRENT_EDITION]
    assert {envelope["line_id"] for envelope in envelopes} == expected_lines
    assert all(
        canonical_json(envelope["native_status"]) == canonical_json(status)
        for envelope in envelopes
    )
    assert generated["projection"]["value"] == 0
    reasons = generated["projection"]["reasons"]
    assert any("return_due" in reason for reason in reasons)
    assert any("CANNOT_COMPARE" in reason for reason in reasons)


def test_oversized_integer_export_reaches_native_domain_refusal(tmp_path):
    directory = tmp_path / "cohort"
    shutil.copytree(DIRECTORY.parent / CURRENT_EDITION, directory)
    manifest_path = directory / "manifest.json"
    manifest = json.loads(manifest_path.read_text())
    entry = manifest["siblings"][0]
    target = directory / entry["file"]
    payload = json.loads(target.read_text())
    fields = [
        json.dumps(key) + ":" + json.dumps(value)
        for key, value in payload.items()
        if key != "native_status"
    ]
    fields.append('"native_status":{"oversized_integer":1' + "0" * 4300 + "}")
    target.write_text("{" + ",".join(fields) + "}")
    entry["sha256"] = sha256(target.read_bytes()).hexdigest()
    manifest_path.write_text(json.dumps(manifest))
    with pytest.raises(ValueError, match="refused export .*MALFORMED_FIELD"):
        build_cohort(directory)
