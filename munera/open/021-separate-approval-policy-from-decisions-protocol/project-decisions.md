# Project decisions

## Move authorization policy outside the Decisions protocol

- Subject: the boundary between Systura Decisions conformance and adopting policy.
- Alternatives: keep mandatory approval gates; move permission policy out while
  retaining review meaning; remove both permission gates and semantic review.
- Choice: authorization, reviewer selection, confirmation steps, and permission to
  commit belong to adopting workflows or tools. Explicit semantic judgments and
  mechanical validity remain protocol obligations.
- Rationale: different workflows can produce records with the same meaning and
  validity. Single-developer use does not require a protocol approval exchange.
- Consequences: the protocol can permit automation under standing permission without
  granting it permission. Existing tools may retain stricter gates. Commits and pin
  freshness remain insufficient evidence of approval or correctness.
- Source: the user's request to implement the preceding recommendation.
- Model status: selected task direction; [conflict review](proposition-conflict-review.md)
  found no blocking conflict among the reviewed propositions. D33 already retains
  D14 as a tooling choice. Record a distinct authorization-boundary decision without
  replacing D14 or broadening D33. Recorded as
  [D39](../../../systura/decisions/systura-decisions-protocol/decisions/D39-leave-authorization-policy-to-adopting-workflows-and-tools.md),
  revision 1, included in the user-requested task 021 commit. Addresses links to
  R17 and R28 remain unassessed; no reviewed pin is allocated.

No new architectural or software component is selected.
