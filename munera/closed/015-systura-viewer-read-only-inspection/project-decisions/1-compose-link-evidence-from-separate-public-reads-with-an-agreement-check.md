# Project decision 1: Compose link evidence from separate public reads with an agreement check

Part of the [project decisions](../project-decisions.md) for Systura handoff.

- **Subject:** Source of review evidence for one reviewable edge.
- **Alternatives:** Separate public reads with a value comparison; a new combined
  CLI evidence command; one read and trust in its values; a shared snapshot session.
- **Chosen alternative:** Read status (working), both endpoints (head), and the
  pinned basis (resolve) separately. Compare source and target committed revisions,
  pin, and edge key between the status entry and head reads. On any disagreement
  or missing value, show each value with its read and block no exploration. Never
  select one value.
- **Rationale:** Uses existing public reads (VIEW-R16) and the revision-and-pin
  agreement level selected in VIEW-D2, without a session mechanism (VIEW-R4).
- **Consequences:** Up to four reads per evidence view. The basis read runs only
  for exactly one status entry with a pin. Agreement does not prove identical text
  or approval. The later write task still needs publication binding (VIEW-D2).
- **Candidate links:** Addresses VIEW-R4/R6/R16; Depends on VIEW-D2 and VIEW-D7.
