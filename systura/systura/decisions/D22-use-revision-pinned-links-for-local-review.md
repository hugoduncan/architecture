# D22 Use Revision-pinned Links for Local Review

Revision: 1

## Subject

Detection of stale relationship bases and reviewer-controlled propagation of changes.

## Alternatives

- Require immutable review events identifying both endpoint versions and outcomes.
- Automatically advance the source revision whenever a target pin changes.
- Store target revision pins in relationships and let local review decide source materiality.

## Chosen alternative

For Depends on and Addresses, author the target's logical ID and material revision
number in the source's relationship, for example `D4 Addresses R6@2`. D24 defines
its Markdown representation. The pin states the target revision against which this
relationship was last reconciled, not proof of satisfaction, truth, or approval.
Do not add pins to Related to, Affects, or Replaces under this choice.

Compare each pin with the target's current revision marker. A mismatch requires
local review of the source against the current target. Missing pins are unassessed,
not current. Malformed pins, missing targets/revisions, unresolved identities, or
conflicting material meanings must not produce fresh results. Pending edits must
remain distinct from durable recorded bases. Matching pins establish only revision
freshness, not that source review occurred or that the relationship remains sound.

Review Depends on for validity/applicability and Addresses for decision appropriateness.
Addresses requires no Depends on assertion and does not assert satisfaction. Include
active and retired endpoints, exposing lifecycle; retired-source governance blocking
remains Unknown. Do not automatically redirect a relationship to a replacement ID.

### Local review and propagation

When a target advances:

1. Inspect the changed target and the source's relationship and governing meaning.
2. If the source remains suitable without material change, update the pin to the
   target's current revision and retain the source revision. This stops propagation.
3. If the source must materially change, edit it and advance its revision under D21,
   or replace its logical identity where required. Its incoming reviewable links
   then become stale or require explicit replacement handling. Review the changed
   source's outgoing relationships as part of that change.
4. If unresolved or adverse, do not advance the pin as if reconciled. Keep the
   outstanding mismatch visible and record the issue in ordinary review prose outside
   the Relationships section. Explicit removal, retirement, or replacement may be
   selected through review; none is inferred from the mismatch alone.

Review outgoing relationships whenever editing the source, including source-originated
changes with no target mismatch. A target number cannot detect that its source changed
or that new evidence undermined an unchanged relationship. These are review-process
obligations, not a falsely promised mechanical guarantee. An unresolved issue with a
matching pin must remain visible in review prose and cannot support a claim of approval.

Review-basis edits alone do not advance the source. Relationship additions, removals,
retargeting, and wording corrections require a materiality judgment, not an automatic
exemption or automatic bump. Lifecycle transitions always revise under D21. Confirming
one relationship neither updates another pin nor establishes downstream validity.

Dependency paths may aid investigation, but do not automatically mark an entire
transitive chain stale. Only direct pin mismatches trigger automatic review needs;
further propagation requires material revision of the intermediate proposition.
Addresses is direct, not transitive. Cycles require explicit local review, not inferred
approval or a claim that a fixed point is guaranteed.

### Evidence and reporting boundary

Pins in definitions plus retained Git history suffice for basic freshness detection.
A separate assessment ledger, both-endpoint event record, supersession graph, or new
review-event schema is not required. Optional explanations/evidence may document
judgments outside relationship assertions. They do not silently override stale pins
or turn freshness into approval. Git records basis changes even when source revision
is retained; exact historical review details need exact-state citations under D21.

Reports distinguish stale, missing/unassessed, pending, and invalid/unavailable bases
from fresh pins. They must not call fresh links approved or publish an overall clean
review verdict from number equality. Reports use fresh/stale/unassessed/pending with explicit invalid/unavailable errors,
separate dependency/Addresses entries, and no approval verdict. Existing ledger-based
report/check contracts describe older implementation, not the simplified design.

## Rationale

The user chose local judgment rather than automatic cascading. R6@3 can prompt D4
review without forcing D4 to change materially. The explicit pin carries the basis;
separate immutable events need not be mandatory bookkeeping for detecting staleness.

## Consequences and compatibility

This replaces D16's mandatory assessment machinery and updates the pending D22 choice.
Freshness is mechanically observable; materiality, adverse evidence, and source review
are not proven by it. No new standalone review workflow or measured saving is claimed.

Preserve existing schema-1/schema-2 event bytes and original meanings as legacy
evidence. Do not delete them, reinterpret them as pins, or claim old judgments transfer
automatically. Current use is internal; no backward-compatible event reader or general
migration path is required. Historical evidence need not become a live input to pin
freshness. The protocol specifies explicit reviewed pin publication, pending states,
and freshness reports. Definitions now have a pending revision-1 baseline; reviewed
pins await committed targets. Python tools remain SHA- and ledger-based. Task-010
retains its historical scope; baseline adoption is not implementation conformance.

## Baseline review status

Initial numbered baseline, not historical renumbering. Links are unassessed without
pins pending committed targets. See [review findings](../../baseline-adoption/INDEX.md).
No approval or current support is inferred, including for archived assertions.

## Relationships

- Replaces: [D16 — Provide Relation-aware Review Tooling](archived/D16-provide-relation-aware-review-tooling.md)
- Addresses: [R18 — Preserve Revision Identity Across History Rewrites](../requirements/R18-preserve-revision-identity-across-history-rewrites.md)
- Addresses: [R6 — Detect Outdated Information](../requirements/R6-detect-outdated-information.md)
- Addresses: [R7 — Minimize Mechanical Maintenance](../requirements/R7-minimize-mechanical-maintenance.md)
- Addresses: [R8 — Keep References Compact](../requirements/R8-keep-references-compact.md)
- Addresses: [R10 — Identify Decisions Needing Reconsideration](../requirements/R10-identify-decisions-needing-reconsideration.md)
- Depends on: [D21 — Use Per-proposition Revision Numbers](D21-use-per-proposition-revision-numbers.md)
- Depends on: [D10 — Maintain Document Authority](D10-maintain-document-authority.md)
- Affects: [Q1 — LLM Context Usage](../qualities/Q1-llm-context-usage.md)
- Affects: [Q2 — Maintenance Cost](../qualities/Q2-maintenance-cost.md)
