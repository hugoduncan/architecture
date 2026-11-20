# Material revisions and local review

## Protocol specified — tools implemented, acceptance pending

[D21](decisions/D21-use-per-proposition-revision-numbers.md) selects per-proposition
material revision numbers, [D22](decisions/D22-use-revision-pinned-links-for-local-review.md)
local review, [D23](decisions/D23-require-proposition-fields-and-revision-metadata.md)
the metadata field, and [D24](decisions/D24-pin-reviewable-relationship-target-revisions.md)
pinned relationship syntax. The independent protocol now specifies these operations.
[Task-012 commands](revision-tooling.md) implement numbered markers, pins, freshness
and guarded authoring; acceptance review is pending. Old SHA/event commands are removed.
At adoption every indexed definition received a committed revision-1 baseline and
reviewed links were pinned, with unresolved/adverse links left unassessed; pin
publication is recorded separately from the baseline. See [adoption](../baseline-adoption/INDEX.md).
Current totals are not recorded here: run `python3 scripts/systura.py decisions review validate`
(node/edge counts) or `decisions review status --all` (per-edge freshness). No SHA/event command
compatibility or general migration command is supplied. Legacy numbered catalogs
remain readable at their original indexed paths.

## Classify changes through review

| Change | Selected action |
|---|---|
| Material change to a continuing requirement | Retain logical ID, advance revision |
| Completion of an Unknown governing value | Material revision, unless replacement rules apply |
| Material established decision choice/scope/applicability or quality meaning change | New logical ID, Replaces, retire predecessor |
| Different requirement replacing an earlier one | New logical ID, Replaces, retire predecessor |
| Non-material wording, metadata, navigation, or reconciled target-pin update | May retain revision after review |
| Retirement or restoration | Distinct new lifecycle revision, even for restored identical text |
| Unchanged read, ancestry-only rewrite, attachment-only edit | No automatic material revision |

Review changes to relationships and Unknowns, not just wording. Do not disguise changed
meaning as metadata. Retain logical identity for completing an initially Unknown choice;
material change to an established choice still requires replacement. Restoration does
not automatically retire replacements. Review source changes' outgoing relationships
even when every target pin matches. Tooling cannot prove materiality judgment occurred.

## Store and allocate

Use `Revision: N` below `# ID Title`, blank-line-separated, with positive decimal N
and no leading zeroes. New propositions start at 1; cite `ID@N`. Tooling allocates
successive numbers following the reviewer's decision, not on every edit/read/reindex.
Gaps are harmless. Never reuse a number for materially different meaning. Consider
retained allocations; the current definition selects currency, not the highest number.

A material revision may contain multiple exact document states and review-basis edits.
Git retains those states; no separate snapshot store or authoritative ledger is needed.
An exact-content or historical-basis lookup must expose retained occurrences or request
Git provenance rather than silently choose one. Exact citations derive paths from
historical indexes. Required history must remain reachable; stable numbers cannot
recover discarded states after squashing. Missing history fails explicitly.

## Review local mismatches

Suppose D4 revision 5 declares Addresses R6@2, and R6 advances to 3:

- Tooling flags that direct pin mismatch, not every incoming link to D4.
- Review D4 against R6@3. If still suitable without material change, update its pin
  and retain D4 revision 5. Propagation stops; Git records the exact edit.
- If D4 materially changes, revise or replace it under the identity rules. Incoming
  links then need review or explicit replacement handling. Review D4's outgoing edges.
- If unresolved or adverse, retain the outstanding basis and document the issue in
  ordinary review prose. Do not copy 3 into the link to manufacture freshness.

Depends on asks validity/applicability; Addresses asks appropriateness, not satisfaction.
Both pin targets. Related to, Affects, and Replaces remain logical-ID links without
these review semantics. Missing pins are unassessed. Invalid/missing identities and
pending edits cannot support durable freshness claims. Matching pins are only fresh,
not approved: independent source changes or adverse evidence still require review.

Possible dependency paths aid investigation; only material intermediate changes
propagate staleness further. Addresses is not transitive. Retired endpoints stay visible;
combined retired-source governance blocking remains unresolved. Cycles do not justify
automatic approval or guarantee review termination.

## History and open implementation work

Basic detection needs pins and target revisions, not a new both-endpoint review-event
schema or supersession ledger. Optional evidence/explanations can document judgments;
retain existing immutable assessment events as legacy evidence, never rewrite them.

The protocol specifies allocation from retained numbers and validated pin
publication and fresh/stale/unassessed/pending reports. The CLI selects operation
locking and exact-input rechecks; the protocol mandates no concurrency behavior.
Material identity conflicts require explicit review, not arbitrary renumbering.
Multiple non-material exact states are not themselves collisions. Historical
SHA/event adoption did not require a backward-compatible reader or general migration
path. The current storage migration does require retained numbered reads from both
layouts, with original metadata and bytes. This guide does not establish runtime
verification or measured maintenance reduction.
