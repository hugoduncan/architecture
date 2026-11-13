# KAOS obstacles, conflicts, and decisions

> **Superseded historical model.** [S7](../../requirements.md) excludes approval; below is not an active contract.

Part of the [KAOS model](../kaos.md). Goal IDs, agents, and operations are defined
in its linked records. The witnesses below are feasible scenario arguments, not
formal obstruction proofs or observations of failures in the current viewer.

## Obstacles

| ID | Obstructed goal / witness | Response and responsible agent | Residual exposure / check |
| --- | --- | --- | --- |
| OB1 | KG1/KG4: a fixture contains correct provenance but clipped presentation hides qualifications; reviewer treats inferred claims as established facts. | AG1 provides full reachable details through OP2; AG2 checks meaning under KE2. | Human understanding cannot be guaranteed; V1/V10 and support-matrix agreement needed. |
| OB2 | KG2/KG8: confirmation starts on snapshot A; a delayed import replaces it with B; approval is accidentally recorded for B. | AG1 binds confirmation to OBJ1/OBJ6 and rejects stale context through OP1/OP4. | Equality and command identity rules unresolved; V2/V4. Detection must prevent wrong approval, not merely warn afterward. |
| OB3 | KG3: approval exists only in memory; download is cancelled and the tab closes. | AG1 reports unknown/unsaved state via OP8; AG2 verifies and retains saved output under KE3. | A warning cannot restore lost data or satisfy unconditional durability; V8/V11. |
| OB4 | KG2/KG9: valid imported records include an approval and a withdrawal with no agreed precedence; viewer silently chooses approval. | AG1 exposes conflict via OP5; AG3 defines resolution under KE4. | Authoritative conflicting decisions need policy, not arbitrary last-timestamp-wins; V5/V12. |
| OB5 | KE2/KG2: someone alters attribution in a matching approval artifact; recipient assumes the named reviewer acted. | AG2 uses trusted handling; AG1 labels declared attribution without suggesting verification. | S6 deliberately excludes identity checks. No anti-impersonation or non-repudiation guarantee; tests cannot discharge trust. |
| OB6 | KG2/KG8: filters show only a few notes; an unqualified approval is interpreted as covering the entire board. | AG1 presents explicit scope/meaning in OP4; AG2 confirms intentionally. | Scope policy needed; V4/V10. Filters are not scope. |
| OB7 | KG1/KG6: schema-valid large board causes rendering failure after the old state was replaced. | AG1 needs defined recovery behavior; maintainer evaluates bounded workload and failure handling. | Current validation alone is insufficient; V2 fault injection and capacity measurements needed. |

OB1/OB5 can defeat broader informed-review goals even when output fidelity is
correct. Do not convert them into claims that software can verify comprehension,
identity, or business truth.

## Conflicts versus unsupported wishes

| ID | Goals and feasible boundary | Decision status / consequence |
| --- | --- | --- |
| CF1 | KG3 construed as “every local confirmation survives abrupt closure” conflicts with memory-only, explicit-export operation when closure precedes saving. | Unconditional durability is not accepted. Current R13 is conditional and honest about unsaved state. Stronger durability would need a new storage decision; DEC3. |
| CF2 | KG2 construed as “every approval proves the named person acted” conflicts with S6 when a forged record is observationally identical to an honest one. | Resolved by confirmed scope: authority is process policy, not authenticated attribution. Do not add authentication or weaken authoritative effect. |
| CF3 | Two overlapping authoritative decisions demand incompatible outcomes and the process demands a single automatic answer. | No automatic-answer requirement is accepted. AG3 must choose conflict policy; proposed safe display is unresolved/conflicted, not silently approved. DEC2. |

These are conditional conflicts, not claims that the accepted requirements are
already inconsistent. Offline operation versus convenient retention is a trade-off,
not inherently a logical conflict.

## Alternatives and decisions

**ALT1** is an OR set for operationalizing KG8 with explicit scope. Each row is
one candidate AND bundle; neither is selected. KG8's common safeguards still apply.

| ID / parent | Children jointly required | Argument and trade-off |
| --- | --- | --- |
| RF4A / KG8 | Confirm whole-board scope; bind complete snapshot; record defined review meaning/attribution/time; preserve board; reject stale context | Sufficient only if AG3 chooses whole-board meaning. Simple policy and UI, no partial approvals. |
| RF4B / KG8 | Confirm explicit nonempty record set; validate membership and relationship coverage; bind complete snapshot; record meaning/attribution/time; preserve board; reject stale context | Sufficient only after partial-scope semantics are agreed. Flexible but introduces omitted-dependency/aggregation concerns. |

RF4A/RF4B children are candidate operation obligations, not independently accepted
leaf requirements. AG1 owns the software obligations; KE2/KE4 remain necessary
for intended decision and authoritative use. Their sufficiency/minimality checks
are pending scope policy; neither implies that partial approval automatically
combines into whole-board approval.

- **DEC1 — scope/meaning:** AG3 with facilitator, proposed owners. Choose ALT1 and
  define what approval accepts. Recommendation: start whole-board-only for simpler
  interpretation, but no selection is assumed.
- **DEC2 — withdrawal/conflicts:** AG3. Define who may withdraw in the trusted
  process, decision references, and incompatible imported histories. No identity
  verification or local-clock precedence is assumed.
- **DEC3 — retention/handoff:** AG3 with AG2. Define completion evidence, required
  retention period, and artifact packaging. Local storage is a design option,
  not silently added scope.
- **DEC4 — operating envelope:** product/accessibility reviewer with maintainer.
  Agree browsers, assistive technologies, representative board size, and latency
  targets. Existing numeric limits do not establish usability thresholds.

## Refinement review outcome

RF0–RF3 are acyclic, with distinct roles and reachable normal-operation triggers.
Informal scenario review found no contradiction under cooperative environment and
agreed policies. This is not a consistency proof. Sufficiency remains conditional
on KA1/KA2 and KE1–KE4; minimality has not been formally established. Human review
and policy agreement are missing. No alternative or expectation became accepted
merely by being listed.

The most important decision is **DEC1**: approval scope and meaning determine
confirmation, applicability, withdrawal interpretation, and acceptance scenarios.
