# VIEW-R5 Distinguish Consistency Findings from Review Judgments

Revision: 1

## Subject

Consistency inspection and review attention.

## Required outcome or constraint

Expose structural validation findings separately from direct relationship freshness.
Structural findings include invalid identities, missing endpoints, malformed links,
index drift, and invalid Refines cycles when reported by the validation service.
If validation prevents graph loading, show the attributed errors without fabricating
a partial graph or a successful empty model.

For Depends on and Addresses, distinguish pending, unassessed, stale, fresh, and
unavailable or invalid evidence. Show the stored pin, current target revision,
endpoint lifecycle, and pending state. Resolve retained bases before claiming freshness.
Fresh means revision agreement only. Other relationship kinds have no freshness stream.

Provide access to authored unresolved/adverse review prose even when pins match.
Do not claim automatic semantic consistency, satisfaction, complete refinement coverage,
or approval. Do not propagate staleness through an unchanged intermediate revision.

## Rationale/source

The developer supplies knowledge of the code and its intended behavior. The viewer
supplies model information and mechanical findings, not a judgment of requirement
satisfaction or decision appropriateness. The user confirmed this responsibility split.

Consistency inspection refines VIEW-R1 while preserving Systura structural, freshness, and local-review boundaries. “Consistency” is not an automatic proof of compatible meanings.

## Satisfaction criterion

- Present malformed structure, missing basis, mismatched basis, matching basis,
  pending endpoints, and unavailable history as distinct cases.
- Show an adverse note beside a fresh edge without clearing or overriding the note.
- In A ← B ← C dependency direction, a change to A flags B’s old pin, not C’s
  automatically; Refines receives no automatic freshness status.
- Successful validation does not produce a general “model approved” result.

These are proposed acceptance checks, not implementation or evaluation evidence.

## Relationships

- Refines: [VIEW-R1 — Explore and Review Systura Models](VIEW-R1-explore-and-review-systura-models.md)
