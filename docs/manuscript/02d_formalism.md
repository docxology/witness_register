# Further propositions: chain, return, and deterministic projection {#sec:further-formalism}

The three propositions below extend the formal core of [@sec:formalism].
Each states a property of the running code; each is verified by the test
named in the binding table that follows.

::: {.proposition #prop:chain-verification-completeness title="Verification of the supplied chain"}
For a supplied witness chain (see [@def:witness-state]), `verify_chain`
checks genesis, each state's digest ([@prop:append-only]), linkage
(`prior_ref`), and record preservation for envelopes, relations,
unclassified holdings, returns, and decision events. It also checks stable
register subject identity, real dates, and basis states for new decisions.
A dropped, reordered, or altered prior record yields a named violation.
The result establishes internal consistency of the supplied records. Evidence
of omitted events or a later tip requires a source outside that chain.
:::

::: {.proposition #prop:return-contract-constraint title="Return obligations in the supplied state"}
Projection ([@def:projection]) applies the return rule to contracts linked
by authored `RETURN_DUE` relations in the supplied state. For the same
subject recorded in independent chains, each projection evaluates the
state supplied for that chain. A linked open return forbids $+1$ until verified
completion or an applicable exact-contract, exact-use rescope
([@prop:non-compensatory]). A partial return leaves its obligation open
until the linked remainder is verified. Other constraints can continue to
hold the posture after completion.
:::

::: {.proposition #prop:projection-determinism title="Projection determinism"}
Given the identical witness register state $X$ (see [@def:witness-state])
and the identical declared next use $u$, `project(X, u)` produces the
identical `Projection` value — same `value`, `state_ref`, and
`reasons` — every time. The projection function is a pure computation
over the state's sealed content: it re-derives the state's digest from
live content before projecting ([@prop:append-only]), checks for
unresolved blocks, empty state, and holds in a fixed precedence
([@def:projection]), and returns a deterministic result. The digests
are deterministic in their own right; the projection carries the
digest of the exact state that earned it. Determinism is a property of
the code path; it does not make the underlying records true or the
posture warranted.
:::

## Formalism-to-test bindings

Every proposition above is verified by named tests in the package's suite;
the table below binds each result to the test that would fail if the code
stopped satisfying it. Each row is keyed on the block's *label*, not on its
number, and the label renders as the number the reader sees.

The named tests execute real records: a changed seal or dropped prior record
must fail chain verification; an open or partially answered return must keep
projection held; repeated projections of identical inputs must agree. These are
behavioral checks, not source-text, wording, or table-membership assertions.
The boundary column restates what each result does *not* claim.

| Proposition | Statement essence | Verifying test | Boundary |
| --- | --- | --- | --- |
| [@prop:chain-verification-completeness] | past seals, links, and record prefixes agree in the supplied chain | `tests/test_formalism_bindings.py::test_chain_verification_checks_every_state` | internal consistency of supplied records |
| [@prop:return-contract-constraint] | an open or partial return linked by `RETURN_DUE` holds projection | `tests/test_formalism_bindings.py::test_return_contract_constrains_projection_across_chains` | a linked obligation in the supplied state |
| [@prop:projection-determinism] | identical state and use produce identical projection; deterministic code path | `tests/test_formalism_bindings.py::test_projection_is_deterministic_for_identical_inputs` | determinism of the code path, not truth of records |

The table identifies behavioral evidence, not an independent correctness proof.
The installed-consumer gate in `tests/test_standalone.py` separately exercises
public APIs from both distribution formats against the current ten-envelope
cohort, without checkout or sibling imports. It verifies chain seals and the
authored held projection while retaining opaque native status, report references,
nonclaims, and empty private-source references. None of these checks establishes
that the native reports are true or that the register's posture is wise.
