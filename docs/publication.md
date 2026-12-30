# Publication and citation

Development version **2026.12.30** is unreleased. Cite a development snapshot
by repository and exact revision. The [0.6.1 tag](https://github.com/docxology/witness_register/tree/v0.6.1)
and earlier archive identifiers continue to describe their original editions.

## Tagged source edition

Source edition **0.6.1** accompanies the manuscript dated December 10, 2026.
Cite the software by repository, version, and exact source revision. Its
release, native qualification, render, and any deposit have separate evidence.

> Friedman, D. A. (2026). *The Witness Register: Co-Registration Without
> Aggregation* (source version 0.6.1) [Software source].
> <https://github.com/docxology/witness_register>.

Previously verified source archive: **0.4.0** /
<https://doi.org/10.5281/zenodo.24069488>. That DOI identifies the completed
SOURCE ZIP only, not this later edition or a standalone rendered manuscript.
It is retained as a versioned CFF reference and `publication.prior_version_doi`.
Cite later source through its repository until its exact edition/object is
independently verified. The active `publication.doi` is empty for this source edition,
not because current DOIs are permanently forbidden.

Historical **0.1.1** / `10.5281/zenodo.22833511`
([archived record](https://zenodo.org/records/22833511)) remains a separate CFF
reference. The live API observation on 2026-10-21 verified that older title and
version; it does not identify 0.4.0 or this 0.6.1 source edition. Prior packets and fixtures
retain their original versions.

`version.py`, `pyproject.toml`, `uv.lock`, `CITATION.cff`, `.zenodo.json`, manuscript
config and the current changelog heading must agree for each source edition. Metadata consistency tests are local contracts, not external deposit
verification or a publication receipt.

The package version does not change the canonical register 2.0 payloads,
decision 1.0 records, or `line.report-envelope/1.0` transport. Native schema
versions (including Silver/Violet 3.0) belong to their producers, not this
register. Exact exported-byte custody proves neither native correspondence
nor currentness. The [0.6.0 release evidence](releases/v0.6.0.md)
records a distinct-subject cohort from ten public source snapshots, including
the new tagged releases of Violet, Copper, and Iron. It records the public
source and whole-payload review separately from the source references in the
native envelopes. The [0.6.1 manuscript atlas](releases/v0.6.1.md) replays that
approved cohort to present its subject roster, relations, and sealed chain.
[Cohort authoring and custody](../data/envelopes/README.md)

The historical [0.4.0 packet](releases/v0.4.0.md) describes seven public
producers and a separately reviewed synthetic-only disclosure for the
three instruments under their then-private custody. The originally approved
Violet example and prior custody records stay in that cohort.

The current family has ten instruments, the Main reader, and this separate
Witness companion. Witness remains outside `LINE_SET` and the eleven-work
PRIVATE omnibus. Source ZIP, standalone manuscript, and private compilation
are separate objects; no omnibus deposit is claimed. Successful transport or
additional instruments do not establish shared-subject correspondence or
override noncompensatory constraints.

## Manual reserve-first DOI publication

This is an alternative for a specifically owner-authorized object, not a
universal prerequisite for the authorized existing public automatic integration.

1. Create the authorized Zenodo draft without publishing and reserve its DOI.
2. Independently verify its reservation, object, version, and access metadata.
   A reserved DOI is not a published deposit. Record it as reserved, not as
   an already published source identity; preserve historical references.
3. Prepare and re-render that object's DOI-bearing manuscript, inspect outputs,
   and retain actual checksums.
4. Upload/publish only the authorized object, then independently verify its
   repository, tag, version, and deposited contents. A local assertion or
   metadata test does not prove a deposit exists.

Never guess a DOI or give an earlier object's DOI to later source. Inspect
authenticated hooks immediately before a GitHub Release. The November 8, 2026
owner authorization covered that campaign's existing public integrations, not
blanket future publication. For a future owner-authorized release, retain the
authorized existing hook and verify the resulting archive's actual identity
and contents. Without explicit archive-publication authority, a Zenodo hook
or inconclusive observation still blocks the Release object.
PyPI publication, private-source disclosure, and new deposit automation
require separate authorization.

After release, changes to `main` require another version. Do not amend the
published tag to add a DOI; plan metadata and re-rendering as a new versioned
change while preserving the prior archive reference.

## Family and release checks

The register co-registers instruments beside their set reader; it is not
another instrument. Siblings are referenced by name and GitHub URL, never
imported. The README lists the family. Fixture provenance records tags and
commits actually used and distinguishes historical examples from refreshed
exports. The new cohort includes only reviewed synthetic envelopes and public
source provenance. Private native working evidence remains under its original custody.

Run every gate in [AGENTS.md](../AGENTS.md), plus the type check in
[development](development.md). Regenerate the formalism ledger and inspect
its bindings. Render through an isolated Git checkout of the external engine,
using a real release-snapshot project clone with its own `.git`;
record engine commit, results, artifact hashes and visual inspection in the
new dated release packet. Preserve prior packets. Independent read-only audit
precedes tagging; remote branch and tag dereferences must match the commit.
