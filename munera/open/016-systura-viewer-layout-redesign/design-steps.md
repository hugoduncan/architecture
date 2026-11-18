# Plan review follow-up

- [x] Define the attention classification for pending freshness entries in `plan.md`.
  `scripts/systura_review.py::freshness_entry` assigns `status: pending` before
  checking for a missing pin or a committed-target mismatch. Thus pending entries
  can have `pin: null`, `comparison: mismatch`, or `comparison: match`. The plan
  says both “stale or no reviewed pin” and “keep pending status distinct,” but does
  not specify each case's attention membership or position in the neighborhood
  order. State the rule for each case, including counts, the outgoing-attention
  filter, attention groups, and bundle eligibility. Preserve the CLI status and
  add these cases to the planned pure checks; do not infer approval from a pin.

- [x] Define the source and unavailable-data rule for neighborhood endpoint type
  filtering in `plan.md`. `viewer/presentation.mjs::detail` and the node-read
  contract supply endpoint IDs, not endpoint types. Types must therefore come
  from a separate graph observation. The plan defines graph-title fallbacks but
  not whether an endpoint with missing, stale, or failed graph type data remains
  visible or is excluded by the type toggles. Specify the fallback, its visible
  explanation and hidden-count treatment, and when a graph observation change
  recomputes membership. Keep node-read relationships authoritative, retain the
  selected center and complete links pane, and plan pure checks for these cases
  without adding reads.
