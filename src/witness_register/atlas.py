"""Opening plates for the approved distinct-subject transport cohort."""

from __future__ import annotations

from dataclasses import dataclass
from html import escape
from pathlib import Path
from textwrap import wrap

from .cohort import build_cohort
from .serialization import canonical_json

ROOT = Path(__file__).resolve().parents[2]
COHORT = ROOT / "data/envelopes/releases/v0.6.0-public-instrument-release"
RELEASE_EVIDENCE = ROOT / "docs/releases/v0.6.0.md"

WIDTH = 1480
PAPER = "#F7F4EC"
INK = "#14202A"
MUTED = "#4E5D65"
RULE = "#C8C2B2"
WHITE = "#FFFDF7"
NIGHT = "#202E37"
NIGHT_RULE = "#53616B"
CHANNELS = {
    "red_line": "#AC7474",
    "black_line": "#858A91",
    "golden_line": "#B29964",
    "white_line": "#E5DFD3",
    "silver_line": "#A2ABB0",
    "violet_line": "#A490B0",
    "blue_line": "#829FAF",
    "green_line": "#92A28D",
    "copper_line": "#B18A73",
    "iron_line": "#8B969E",
}


@dataclass(frozen=True, slots=True)
class Channel:
    line_id: str
    subject: str
    reviewed_on: str
    report_ref: str

    @property
    def label(self) -> str:
        return self.line_id.removesuffix("_line").replace("_", " ").title()


@dataclass(frozen=True, slots=True)
class AtlasEvidence:
    channels: tuple[Channel, ...]
    reviewed_on: str
    envelope_schema: str
    declared_use: str
    genesis: str
    tip: str
    predecessor: str
    posture: int
    relations: tuple[tuple[str, str], ...]
    return_condition: str


def load_evidence(
    directory: Path = COHORT, release_evidence: Path = RELEASE_EVIDENCE
) -> AtlasEvidence:
    """Replay the exact public exports and bind the pictured tip to its release."""

    result = build_cohort(directory)
    saved = (directory / "co_registration.json").read_bytes()
    if saved != (canonical_json(result) + "\n").encode():
        raise ValueError("replayed cohort differs from the published co-registration")
    genesis, updated = result["states"]
    initial = genesis["payload"]
    latest = updated["payload"]
    projected = result["projection"]
    tip = updated["state_digest"]
    if tip != projected["state_ref"] or tip not in release_evidence.read_text(
        encoding="utf-8"
    ):
        raise ValueError(
            "projection and release evidence must identify the same sealed tip"
        )

    channels = tuple(
        Channel(
            row["line_id"], row["subject_id"], row["review_date"], row["report_ref"]
        )
        for row in latest["envelopes"]
    )
    if len({channel.subject for channel in channels}) != len(channels):
        raise ValueError("the transport atlas requires distinct worked subjects")
    return AtlasEvidence(
        channels=channels,
        reviewed_on=initial["review_moment"],
        envelope_schema=latest["envelopes"][0]["schema_version"],
        declared_use=projected["declared_next_use"],
        genesis=genesis["state_digest"],
        tip=tip,
        predecessor=latest["prior_ref"],
        posture=projected["value"],
        relations=tuple(
            (record["relation_type"], record["bounded_description"])
            for record in latest["relations"]
        ),
        return_condition=latest["returns"][0]["change_condition"],
    )


def _label(
    x: int,
    y: int,
    value: str,
    size: int = 25,
    *,
    fill: str = INK,
    serif: bool = False,
    weight: int = 400,
) -> str:
    family = (
        "Liberation Serif, Georgia, serif"
        if serif
        else "Liberation Sans, Arial, sans-serif"
    )
    return (
        f'<text x="{x}" y="{y}" font-family="{family}" font-size="{size}" '
        f'font-weight="{weight}" fill="{fill}">{escape(value)}</text>'
    )


def _paragraph(
    x: int, y: int, value: str, columns: int, *, fill: str = MUTED
) -> list[str]:
    return [
        _label(x, y + index * 31, part, 24, fill=fill)
        for index, part in enumerate(wrap(value, width=columns))
    ]


def _box(
    x: int, y: int, width: int, height: int, fill: str, stroke: str = "none"
) -> str:
    return (
        f'<rect x="{x}" y="{y}" width="{width}" height="{height}" '
        f'fill="{fill}" stroke="{stroke}" stroke-width="2"/>'
    )


def _rule(x: int, end: int, y: int, color: str = RULE) -> str:
    return f'<path d="M{x} {y}H{end}" fill="none" stroke="{color}" stroke-width="2"/>'


def _canvas(
    height: int, title: str, alt: str, marks: list[str], *, background: str = PAPER
) -> str:
    return "\n".join(
        (
            f'<svg xmlns="http://www.w3.org/2000/svg" width="{WIDTH}" height="{height}" '
            f'viewBox="0 0 {WIDTH} {height}" role="img" aria-labelledby="title description">',
            f'<title id="title">{escape(title)}</title>',
            f'<desc id="description">{escape(alt)}</desc>',
            _box(0, 0, WIDTH, height, background),
            *marks,
            "</svg>",
            "",
        )
    )


def cover_plate() -> str:
    evidence = load_evidence()
    count = len(evidence.channels)
    title = f"{count} envelopes, two sealed states"
    marks = [
        _label(
            80,
            92,
            f"PUBLIC COHORT  /  {evidence.reviewed_on}",
            25,
            fill="#C9C9BC",
            weight=700,
        ),
        _label(80, 181, title, 67, fill=PAPER, serif=True, weight=700),
        _label(
            82,
            238,
            "The register holds each worked subject in its own channel.",
            30,
            fill=PAPER,
        ),
        _rule(80, 1400, 275, NIGHT_RULE),
    ]
    for number, channel in enumerate(evidence.channels):
        row, column = divmod(number, 5)
        x, y = 80 + column * 265, 318 + row * 146
        marks.extend(
            (
                _box(x, y, 243, 120, NIGHT, NIGHT_RULE),
                _box(x, y, 7, 120, CHANNELS[channel.line_id]),
                _label(x + 26, y + 73, channel.label, 36, fill=PAPER, weight=700),
            )
        )
    marks.extend(
        (
            _rule(80, 1400, 646, NIGHT_RULE),
            _label(80, 708, "GENESIS SEAL PREFIX", 24, fill="#C9C9BC", weight=700),
            _label(80, 760, evidence.genesis[:20], 34, fill=PAPER),
            _label(750, 708, "APPENDED TIP PREFIX", 24, fill="#C9C9BC", weight=700),
            _label(750, 760, evidence.tip[:20], 34, fill=PAPER),
            _label(
                80,
                830,
                "Scope: transport of distinct synthetic examples",
                26,
                fill=PAPER,
            ),
        )
    )
    return _canvas(
        890,
        title,
        "The approved public cohort's named channels are shown separately above the genesis and appended seal prefixes.",
        marks,
        background=INK,
    )


def cohort_plate() -> str:
    evidence = load_evidence()
    marks = [
        _label(74, 77, f"REGISTER REVIEW  /  {evidence.reviewed_on}", 24, weight=700),
        _label(74, 154, "One record per worked subject", 63, serif=True, weight=700),
        _label(74, 207, "Channels are shown in manifest order.", 28, fill=MUTED),
        _rule(74, 1406, 245),
        _label(96, 289, "LINE", 22, weight=700),
        _label(333, 289, "NATIVE SUBJECT", 22, weight=700),
        _label(1170, 289, "NATIVE REVIEW DATE", 22, weight=700),
    ]
    for number, channel in enumerate(evidence.channels):
        y = 313 + number * 79
        if number % 2 == 0:
            marks.append(_box(74, y, 1332, 78, WHITE))
        marks.extend(
            (
                _rule(74, 1406, y),
                _box(96, y + 25, 10, 29, CHANNELS[channel.line_id], MUTED),
                _label(125, y + 48, channel.label, 29, weight=700),
                _label(1170, y + 48, channel.reviewed_on, 24),
            )
        )
        subject = wrap(channel.subject, width=65)
        first_line = y + 48 if len(subject) == 1 else y + 34
        marks.extend(
            _label(333, first_line + position * 27, value, 25)
            for position, value in enumerate(subject)
        )
    marks.extend(
        (
            _rule(74, 1406, 1103),
            _label(
                74,
                1154,
                "The cohort review date does not replace the native review dates.",
                25,
                fill=MUTED,
            ),
        )
    )
    return _canvas(
        1200,
        "One record per worked subject",
        "All native channels, exact subject labels, and their own review dates are listed in manifest order.",
        marks,
    )


def relation_plate() -> str:
    evidence = load_evidence()
    example = evidence.channels[0]
    marks = [
        _label(74, 99, "Two kinds of records", 65, serif=True, weight=700),
        _label(
            74,
            152,
            "The registrar records relations about the envelopes.",
            28,
            fill=MUTED,
        ),
        _box(74, 206, 638, 590, WHITE, RULE),
        _box(768, 206, 638, 590, WHITE, RULE),
        _label(112, 273, "Native envelope", 44, serif=True, weight=700),
        _label(806, 273, "Authored relation", 44, serif=True, weight=700),
        _label(112, 329, evidence.envelope_schema, 26, fill=MUTED),
        _rule(112, 674, 366),
        _label(
            112,
            427,
            f"Example: {example.label} · {example.reviewed_on}",
            26,
            weight=700,
        ),
        *_paragraph(112, 474, example.subject, 43),
        _label(112, 559, "REPORT REFERENCE PREFIX", 23, weight=700),
        _label(112, 606, example.report_ref[:24], 30),
        _rule(112, 674, 650),
        _label(112, 707, "Native status stays opaque.", 27, weight=700),
        _label(
            112, 748, "References and nonclaims stay with the envelope.", 23, fill=MUTED
        ),
    ]
    for number, (relation, explanation) in enumerate(evidence.relations):
        y = 329 + number * 145
        marks.extend(
            (
                _label(806, y, relation, 27, weight=700),
                *_paragraph(806, y + 42, explanation, 44),
                _rule(806, 1368, y + 109),
            )
        )
    marks.extend(
        (
            _label(806, 640, "OPEN RETURN CONDITION", 23, weight=700),
            *_paragraph(806, 686, evidence.return_condition, 45),
            _box(74, 858, 1332, 188, INK),
            _label(112, 916, "DECLARED NEXT USE", 24, fill="#D8D0C2", weight=700),
            *_paragraph(112, 968, evidence.declared_use, 94, fill=PAPER),
        )
    )
    return _canvas(
        1100,
        "Native envelope and authored relations",
        "A native report pointer is shown alongside the two authored relations and their distinct-subject transport scope.",
        marks,
    )


def seals_plate() -> str:
    evidence = load_evidence()
    marks = [
        _label(74, 99, "From genesis to the public tip", 64, serif=True, weight=700),
        _label(
            74,
            154,
            "Both states retain the same set of native envelopes.",
            27,
            fill=MUTED,
        ),
        _box(74, 219, 580, 258, WHITE, RULE),
        _box(826, 219, 580, 258, WHITE, RULE),
        _label(111, 283, "Genesis", 44, serif=True, weight=700),
        _label(863, 283, "Append", 44, serif=True, weight=700),
        _label(111, 340, "STATE DIGEST PREFIX", 23, fill=MUTED),
        _label(111, 390, evidence.genesis[:20], 34, weight=700),
        _label(863, 340, "STATE DIGEST PREFIX", 23, fill=MUTED),
        _label(863, 390, evidence.tip[:20], 34, weight=700),
        _label(863, 444, f"prior_ref  {evidence.predecessor[:20]}…", 26),
        _rule(676, 804, 350, MUTED),
        '<path d="M686 341L675 350L686 359" fill="none" stroke="#4E5D65" stroke-width="2"/>',
        _label(682, 318, "prior_ref", 22, fill=MUTED),
        _box(74, 523, 1332, 163, WHITE, RULE),
        _label(111, 580, "FULL TIP IN THE v0.6.0 RELEASE EVIDENCE", 24, weight=700),
        _label(111, 634, evidence.tip, 29),
        _box(74, 730, 1332, 360, INK),
        _label(111, 811, str(evidence.posture), 76, fill=PAPER, weight=700),
        _label(179, 811, "· Held for this use", 61, fill=PAPER, serif=True, weight=700),
        *_paragraph(111, 862, evidence.declared_use, 94, fill=PAPER),
        _rule(111, 1368, 905, NIGHT_RULE),
    ]
    for number, (relation, explanation) in enumerate(evidence.relations):
        x = 111 + number * 640
        marks.extend(
            (
                _label(x, 954, relation, 26, fill=PAPER, weight=700),
                *_paragraph(x, 994, explanation, 47, fill=PAPER),
            )
        )
    return _canvas(
        1150,
        "The two-state chain and the held projection",
        "The second state points to genesis and matches the full tip separately recorded in release evidence. Both authored holds are shown with posture zero for the declared transport use.",
        marks,
    )
