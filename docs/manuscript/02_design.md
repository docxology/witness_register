# The Design {#sec:design}

## Non-sovereignty, stated first

The register's defining properties are refusals, enforced in code and
restated as non-claims in every module: it never imports a line package; it
never parses, compares, ranks, averages, or merges any line's
`native_status`; it never auto-creates a category; it never infers consent
or permission; it never mutates or rewrites history; and it emits no score
other than one bounded posture, and that only on request. Each line remains
the sole authority over its own vocabulary. The register witnesses; it does
not judge.

## The envelope contract

Intake is a shape check over the published `line.report-envelope/1.0`
payload: schema string exact, line identity non-blank, review date a real
ISO calendar date, registry digest and report pointer 64 lowercase hex,
snapshot references non-blank strings when present, and a non-empty list of
non-claims. The register accepts bounded strict JSON for `native_status`,
including headroom for the enclosing state, and preserves the accepted
value. Refusal returns typed issues for the defects found. Accepting an
envelope establishes its shape. A reader can return to the exporting line
to verify the referenced report.

## Relations describe; they never replace

Cross-line structure lives in separate relation records over the envelopes'
report pointers: non-compensatory block, unresolved dependency, protected
absence, directional tension, unclassified observation, return due,
cannot-compare, and agreement. A relation keeps its surfaces apart — support
references and resistance references are distinct fields — so a conflict
survives as two sides rather than a summary. An empty legacy
`human_decision_ref` marks that field as `NOT_RECORDED`. Separate decision
events carry resolution or rescope claims.

Inputs that fit no category are held raw, outside every alphabet, with a
stated reason. Promotion into the relation vocabulary requires a non-empty
human decision reference and yields a new relation that links back to the
original holding, which stays in history verbatim.

## Append-only, sealed, and returned to

States are sealed by a digest over their complete canonical content —
including record order — and chained by `prior_ref`. An update must carry
every prior record unchanged; the prior seal is re-derived from live content
first, so in-place tampering fails closed
(formalized in [the formal core](#sec:formalism); construction documented in [the method section](#sec:method)). Return contracts record what must
come back, from whom, under what trigger, and with what observable
acceptance condition; a completed return is a new record beside the open one
and closes only the verified part, the remainder keeping its trigger. The
review's 3×3 canonical witness cases ship as an executable battery whose
checks are themselves proven able to reject
(described in [the examples section](#sec:examples)).

![The worked two-state chain, built live from the original historical envelope subset at figure-build time: the genesis seal, the update's prior_ref pointing at it, verify_chain's verdict on the pair, and — run in the same build — the exact refusal update_state raises when one stored value is mutated after sealing. Chain integrity is internal consistency only; the tip is unbound without an anchor the chain does not control.](../../output/figures/wr_chain.png){#fig:wr-chain width=100%}

## The posture that cannot travel alone

On request, for one declared next use, the register projects `-1 | 0 | +1`.
The code applies non-compensatory rules to envelope presence, authored
relations, unclassified holdings, linked returns, and scoped decision
events. An unresolved block forces `-1`, and a protected absence always
forbids `+1`. An authored `RETURN_DUE` relation holds an unmet obligation
until verified completion or an applicable exact-contract, exact-use
rescope. A register with no envelopes yields `-1`. The symbols are
interface values, not the ontology: every projection carries the digest of
the state that earned it and the reasons it holds, and a held `0` is a
structured enumeration, never a vague middle
(formalized in [the formal core](#sec:formalism)). Three first-pass measures —
relation fidelity, return recoverability, premature crowning rate — evaluate
the register's own bookkeeping, never the truth of any report.

Promotion records `classification_decision_ref` and activates the selected
relation; classification does not imply resolution. Resolution and rescope
are append-only `DecisionEvent` records, with exact target digest, decision
kind, evidence reference, declared next use and prior basis state. Conflicting
claims remain visible and hold. The use declaration does not infer semantic
applicability from prose: constraints apply globally unless an explicit event
names that exact use. Protected absence has no generic clearance event.

Sealing binds content; structural validation makes it eligible for projection.
Typed structural refusal emits no substantive posture. Return pairs preserve
every obligation term, require an open predecessor and link partial-return
remainders explicitly; only verification of that subset can close it.
Reopening a return relation or its contract restores its hold for the named
use, even after recorded completion; a contract rescope cannot erase a
separately reopened relation. Reopening a remainder through either target
prevents its closure from propagating to a parent for that use.
Conflicting clearance and reopening preserve the
original categorical constraint, including a block's refusal posture.
History preservation compares canonical bytes, so opaque JSON booleans
and numbers cannot be substituted merely because Python equality agrees.
