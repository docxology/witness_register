# API and interface index

This directory is the Template API index for `witness_register`, the shared
register that co-registers report envelopes without aggregating or overriding
the instruments it holds.

- [index.md](index.md) — generated module, package, and entry-point index.
- [Architecture](../architecture.md) — package responsibilities and state model.
- [Quickstart](../quickstart.md) — installation, public fixture use, and native
  verification commands.
- [Claim boundaries](../claim_boundaries.md) and [publication](../publication.md)
  — scope, nonclaims, and release provenance.

## Package modules (`src/witness_register/`)

| Module | Public surface / contract |
| --- | --- |
| `envelopes` | Line report envelope intake, validation, typed fields, and refusal semantics |
| `relations` | Typed cross-line relation records and authored `CANNOT_COMPARE`/relation handling |
| `returns` | Correspondence return obligations and open/fulfilled return handling |
| `holdings` | Held projection/boundary state and non-compensatory holding rules |
| `state` | Two-state registration/update chain, seals, replay, and state retention |
| `projection` | Bounded projection (`0` when held) and non-aggregation projection rules |
| `metrics` | Register metrics and reporting summaries |
| `invariants` | Structural and behavioral invariants checked by the suite |
| `battery` | Native-cohort battery orchestration over real fixtures |
| `serialization` | Canonical JSON/hash encoding and lossless integer handling |
| `cohort` | Release-cohort assembly, manifest/custody validation, and replay |
| `figures` / `atlas` | Deterministic figure generation and manuscript atlas surfaces |
| `decisions` / `validation` / `json_data` / `version` | Decision records, strict validation, JSON-domain admission, and package version |

## Script entry points

- `scripts/build_figures.py` — deterministic figure build from source-bound data.
- `scripts/build_release_cohort.py` — assemble/verify a release cohort and manifest.
- `scripts/gen_formalism_ledger.py` — generate the formalism/claim ledger.
- `run.sh` — repository-native verification wrapper (see [quickstart](../quickstart.md)).

Detailed invocation/exit contracts live in `scripts/README.md`; public Python
references live in the generated [index.md](index.md).
