# The Formal Core {#sec:formalism}

The register's behavior is small enough to state completely. Every
definition and proposition below is written from the module it describes;
behavioral regressions exercise the public API independently of prose, and
the numbers the reader sees are assigned by the render toolchain from
document order, and none is written in this source.

::: {.definition #def:envelope-record title="Envelope record"}
An accepted envelope is the frozen record
$$
\begin{aligned}
e = (&\mathrm{schema\_version},\ \mathrm{line\_id},\ \mathrm{subject\_id},\ \\
&\mathrm{review\_date},\ \mathrm{registry\_version},\ \mathrm{registry\_digest},\ \\
&\mathrm{native\_status},\ \mathrm{report\_ref},\ \mathrm{source\_snapshot\_refs},\ \\
&\mathrm{scope\_and\_nonclaims})
\end{aligned}
$$
with
exactly those ten fields, in order — the published
`line.report-envelope/1.0` shape, held verbatim. $\mathrm{native\_status}$
is opaque here: the register stores it and never parses, compares, ranks,
averages, or merges it. Intake accepts bounded strict JSON. A status carrying
`NaN` or `Infinity` receives a typed refusal because those values fall
outside the JSON number domain.
:::

::: {.definition #def:witness-state title="Witness state and chain"}
A witness state is the frozen record
$$
\begin{aligned}
X = (&\mathrm{subject\_id},\ \mathrm{review\_moment},\ \mathrm{envelopes},\ \\
&\mathrm{relations},\ \mathrm{unclassified},\ \mathrm{returns},\ \\
&\mathrm{prior\_ref},\ \mathrm{state\_digest},\ \\
&\mathrm{decisions},\ \mathrm{history\_refs})
\end{aligned}
$$
with exactly those ten
fields, sealed by $\mathrm{state\_digest} = \mathrm{SHA\text{-}256}$ over
the canonical JSON of every other field including record order. States form
a chain: a genesis state carries an empty $\mathrm{prior\_ref}$; every
other state carries the digest of the state it extends and must contain
every prior envelope record (see [@def:envelope-record]) unchanged and in
place before any addition. The same prefix rule applies to relations,
unclassified holdings, returns, and decision events.
:::

::: {.proposition #prop:append-only title="Append-only, fail-closed"}
The update function re-derives the prior witness state's (see
[@def:witness-state]) seal from its live content before extending it, so a
record mutated after sealing — even a value buried inside an opaque
`native_status` — raises rather than being carried forward; `verify_chain` applies the same checks to a stored chain after the
fact and never repairs anything; and `seal_tip` refuses to hand out an
anchor digest for content that no longer matches its seal. Projection
applies the identical re-derivation to the supplied state. Verification of
its actual ancestry requires the supplied chain.
:::

::: {.definition #def:projection title="Projection and zone"}
For a witness state $X$ (see [@def:witness-state]) and a declared next use
$u$ (blank $u$ raises: no posture without a declared use), the projection is
$P(X, u) \in \{-1, 0, +1\}$, always carrying the digest of the exact state
that earned it and at least one reason. Projection checks the supplied
state in fixed precedence. A non-compensatory block without an applicable
resolution forces $-1$. A state without envelopes also yields $-1$. Holds
cap the value at $0$ and include protected absences, outstanding linked
returns, unresolved relations for tension, dependency, incomparability, or
observation, and holdings that have yet to be classified. With at least one envelope record (see
[@def:envelope-record]) and no active constraints, the value is $+1$.
Non-compensatory means the same thing here that [@prop:non-compensatory]
states: a single block forces $-1$ under any volume of agreement, and no
classification or unscoped decision reference lifts it.
:::

::: {.proposition #prop:non-compensatory title="Non-compensatory means non-compensatory"}
No volume of recorded agreement buys back a blocked route in the projection
(see [@def:projection]), a protected boundary, or an unmet return: a single
unresolved block forces $-1$ under any number of agreement relations; a
protected absence caps the posture at $0$ past every decision reference,
including the one offered at projection time. An authored `RETURN_DUE`
relation for a return with no verified completion or with an open remainder
holds the posture until verified completion or an applicable exact-contract,
exact-use rescope. Recording a completion requires non-blank verification
text.
:::

![The projection zone measured: each row is one constructed state and the value project() actually returned in this build, with a human decision reference offered at projection time so the rows also show what a decision argument does not lift — it never resolves a block and never lifts a protected absence. A non-compensatory block forces -1 alone and under fifty AGREES relations alike; an empty register is -1, not permission; every hold row is 0 with its reason; +1 appears only where an envelope exists and nothing recorded forbids the use.](../../output/figures/wr_zone.png){#fig:wr-zone width=100%}


::: {.proposition #prop:no-auto-categories title="No auto-categories, no manufactured decisions"}
An observation that fits no current category is held raw, outside every
alphabet, and holding is not permission: an unreviewed holding caps the
projection (see [@def:projection]) at $0$. Promotion into the relation
vocabulary requires a non-empty human decision reference — blank and
whitespace-only references are refused — and the promoted relation links
back to the held record, which is never rewritten.
:::

## The worked co-registration

The historical collection under `data/envelopes/` preserves exported
envelopes from the original admission and later additions, with dates and
provenance recorded beside them. They
describe *different* worked subjects — each line's own shipped example
— so the honest structure over them is an incomparability relation and an
open return contract naming what a same-subject co-registration would
require. `tests/test_worked_example.py` intakes the stored collection unmodified, builds
the two-state chain, and measures: chain verification clean
([@prop:append-only]), return
recoverability $1.0$, relation fidelity $1.0$, and the posture for treating
the co-registration as a live subject record held at $0$ with both records
named in the reasons. The authored incomparability and return relation
account for this posture. An unclassified holding is a separate route to
the same cap ([@prop:no-auto-categories]).

The return was then met the way the contract said it must be: four further
envelopes, each line's real evaluator run over ONE declared work —
witness_register 0.1.0 itself, with registrar-authored inputs whose
provenance is recorded beside the records. The instruments answered in
their own vocabularies: a declaration-coverage `ALIGNED`, an honest
`outside_scope` for the one action asked about, two directional `TOWARD`
readings with seven `NOT_OBSERVED`, and an absence ledger naming the
unobserved tip-anchor dependency and one `UNRESOLVED` question. Completing
the contract lifts exactly the `return_due` hold and nothing else — the
incomparability relation still holds the first chain at $0$ — and the
same-subject state's own posture is also held at $0$, because the honest
reading of the ledger's open question enters as an unresolved dependency.
`tests/test_same_subject.py` checks the preserved native values and the two
held projections. The authored dependency controls the same-subject result.

![The design review's 3×3 canonical witness cases as the shipped battery, run at figure-build time: every check passed on the real register, and — measured in the same build — every case raised BatteryError when its observed behavior was deliberately falsified, so a green grid is evidence the checks can fail, not only that they passed.](../../output/figures/wr_battery.png){#fig:wr-battery width=100%}

## Authority and return lifecycle

Classification activates the chosen relation's constraint. Resolution and
rescope append an exact-target, exact-use claim tied to a prior reviewed
state. Conflicting claims preserve the constraint. Protected absence stays
restrictive. Completion preserves the open obligation's immutable terms,
and a linked remainder requires its own verification.
`tests/test_lifecycle.py` exercises these transitions. Migration retains
historical bytes and seals. Historical authority strings confer no clearance.
