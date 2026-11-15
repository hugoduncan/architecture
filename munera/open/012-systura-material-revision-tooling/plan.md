# Plan — Systura material-revision and pinned-link tooling

## Approach and authority

Implement R19–R27 with Python 3.10+ standard library and Git, replacing SHA/event
semantics rather than adapting them. The contracts below resolve the attributed
plan-review follow-ups; they specify required behavior, not acceptance evidence. Implementation results are recorded in
`implementation.md` and `acceptance-matrix.md`. The remaining work follows
[bounded acceptance review](acceptance-review.md).

Use one shared numbered catalog/typed-edge representation (D25), per-invocation
retained-occurrence index (D26), common maintenance lock/journal (D28), external
semantic judgments (D29), and captured read projections (D32). Preserve assessment
JSON byte-for-byte, historical choices and unresolved/adverse relationships.
New/revised Addresses remain unassessed absent separate explicit review against
committed non-pending targets. Successful computation never implies approval.

## Frozen contracts

Read these together; each owns the indicated boundary, without duplicate schemas:

- [CLI inventory](plan/cli.md): root/argument placement, every entry point, effects,
  state selection, exits and subprocess invocation examples.
- [Result schemas](plan/results.md): common envelope, node/edge, history, freshness,
  diagnostics and operation-specific JSON.
- [Publication](plan/publication.md): caller-carried preview request, canonical token,
  complete input manifest, common writer lock, journal and recovery.
- [Authoring and conflicts](plan/authoring.md): new-definition exception, explicit
  classification/affirmation, pending allocations and material-conflict coverage.
- [Reindex preparation](plan/reindex.md): working-only drift admission, prior-row
  ownership, pre-repair pending projection and complete proposal validation.
- [History](plan/history.md): retained provenance, catalog-level DAG adoption,
  numbered resolution versus exact selection, replacement-object handling.
- [Snapshots](plan/snapshots.md): HEAD/index/working capture, file discovery,
  byte rechecks and repository-wide pending context, including retained reads.
- [Verification](plan/verification.md): named contract tests and actual-repository
  smoke matrix. These are planned assertions, not results.

## Modules and execution slices

| Slice | Responsibility and location | Basis |
|---|---|---|
| S1 | `systura_catalog.py`: shared records/edges over explicit byte snapshots; `systura_relationships.py`: structural parsing and pin-free TSV | R19, D25 |
| S2 | `systura_history.py` (+ `systura_review.py` reads): retained catalogs, DAG adoption, allocations, current/resolve/history | R20, D26 |
| S3 | `systura_review.py`: direct freshness reporting from authored edges | R21, D29 |
| S4 | Shared publication helper extracted from `systura_maintain.py`; explicit authoring in `systura_review.py`; remove live assessment imports/runtime | R22/R24, D27/D28 |
| S5 | `systura_navigation.py` and `systura_maintain.py`: pin-preserving navigation, lifecycle and reindex | R23 |
| S6 | `systura_graph.py`: discovery/complete graph projection using shared capture/catalog, not another parser | R26/R27, D32 |
| S7 | Acceptance matrix, completed real-Git suites, actual-repo read-only smoke, usage/help/README and selected implementation-status documentation | R25, D30 |

No consumer imports internal modules. Each slice includes real-Git tests, an appended
implementation record and a commit. [Steps](steps.md) is the active checklist; checked
planning work does not mark implementation slices complete. Review the reconciled plan
before S1; run successful implementation review before knowledge extraction. Leave the
task open for human acceptance; neither execution nor review authorizes task closure.

## Risks and boundaries

- Same-number differing bytes are not inferred material conflicts. Caller-reported
  conflicts block affected resolution/writes; tools do not validate semantic truth.
- Numbering adoption follows ancestry, not timestamps or enumeration order. Fully
  unnumbered roots alone cannot prove that numbering was erased outside retained history.
- Preview requests are integrity bindings, not authentication or a second history store.
  Broad input capture intentionally rejects some unrelated edits in the scan scope.
- Cooperating writers serialize; arbitrary editors/Git do not. Capture/recheck and
  guarded recovery are not a globally atomic filesystem transaction.
- History enumeration may be costly. Measure runtime without an invented target.
- No compatibility, general migration, viewer/filtering/subscription/writeback, automatic
  replacement identities, live relationship approval, or protocol changes. Return for
  explicit reconciliation if implementation requires a different governing choice.

## R25 navigation boundary

Detect HTML and nested-label containers before consuming embedded inline links.
Leave unsupported spans available for affected-path checks, including title-only
repairs. Reject unsupported navigation in moved definitions. Remove supported
links from these checks by source span so identical unsupported text remains
visible. Verify incoming and moved-definition cases through real-Git preview and
apply revalidation; preserve plain links and fenced/inline-code examples.

## R27 decimal boundary

Use one canonical decimal parser with an explicit 100-digit implementation limit
for markers, pins and selectors, including CLI revision options. Validate integer
revision fields in saved requests and conflict files against the same range.
This is below Python's minimum configurable decimal conversion limit (640 digits),
so accepted values and the next allocation can be formatted safely. Reject an
out-of-range allocation during proposal catalog validation, before publication.
Verify rejection and maximum-value JSON round trips in real-Git subprocesses with
Python's conversion limit set to 640; do not change the protocol's integer model.

## R28 equivalent navigation paths

Check navigation destinations left after supported links are removed. Resolve
local paths with the same dot-segment normalization as supported links, then
compare them with affected move/title paths. Preserve external URLs and code
examples. Do not interpret or rewrite unsupported Markdown containers. Verify
change, retire, restore and prepared reindex through preview and apply revalidation.

## R29 unsupported local destinations

Propagate rejection of unsupported local query/encoded destination tokens instead
of falling back to literal affected-path matching. Do not decode or rewrite them.
Keep external URLs and code examples excluded. Verify image, reference and HTML
forms through change, retire, restore and reindex preview/apply revalidation,
including source attribution, unchanged files/index and absence of journals.

## R30 navigation context

Limit unsupported-destination checks to inline destination positions, reference
definitions, and HTML href/src attributes. Keep embedded inline destinations
visible inside unsupported containers. Do not validate prose, labels, or unrelated
HTML attributes as paths. Preserve R28/R29 refusal cases; verify exact prose bytes
through title change, move, retire, restore and prepared reindex preview/apply.

## R31 container reference definitions

Recognize repeated block-quote and unordered/ordered list prefixes when detecting
unsupported reference definitions. Use the same prefix boundary for incoming
destination checks and moved-definition refusal. Do not rewrite reference links.
Verify source-attributed preview/apply rejection across change, lifecycle and
prepared reindex; preserve literal code examples and ordinary prose.

## R32 escaped navigation delimiters

Use an offset-preserving syntax view before link matching and unsupported-context
checks. Odd backslash runs escape delimiters; even runs leave navigation active.
Write unchanged spans from the original text, not the syntax view. Verify literal
bytes and genuine incoming/outgoing link repairs through title/path changes,
retire, restore and prepared reindex, including preview nonmutation.

## R33 escaped backtick openers

Apply backslash parity only when selecting an inline-code opener. An escaped
first backtick is prose; any remaining run can open code. Closing runs inside
code ignore backslash escapes. Verify exact code bytes and genuine incoming and
outgoing repairs through change, lifecycle and prepared reindex preview/apply.

## Authorized code-shaper cleanup

Address only the two recorded code-shaper concerns. Use one named proposal result
in the existing publisher module for authoring and maintenance preview metadata,
with an explicit conversion to the unchanged publisher request/before/after tuple.
Do not change JSON, token, pending or diagnostic semantics.

Separate single-link transformation, inline-span collection and residual validation
in navigation. Keep original-byte slices distinct from the offset-preserving syntax
view. Return consumed spans explicitly instead of mutating closure state. Preserve
all support/refusal rules, code examples and error messages.

Verify with existing pure navigation tests and real-Git authoring/maintenance
regressions, then the full Systura suite. No general review restart, Markdown scope
expansion or test-shaper cleanup. Human acceptance remains pending.
