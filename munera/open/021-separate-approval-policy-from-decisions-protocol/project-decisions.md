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
- Model status: selected task direction; canonical model recording and conflict
  review are implementation work. No proposition ID or reviewed pin is allocated here.

No new architectural or software component is selected.
