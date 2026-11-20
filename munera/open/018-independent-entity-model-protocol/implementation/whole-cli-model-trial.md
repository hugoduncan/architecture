# Whole-CLI Entities trial

## Request and model choice

The user explicitly requested a model of scripts/systura_cli.py and the whole CLI
it implements. Created independent model
[DCLI — Decisions CLI responsibilities](../../../../systura/entities/decisions-cli/model.md),
initial revision 1, with 29 entities and 90 relationships. The model is pending;
no committed model occurrence or CLI implementation change is claimed.

The earlier SCLI model remains unchanged. DCLI explains public command responsibilities
and shared implementation services; SCLI explains the narrower invocation boundary.
No cross-model edge, shared authoritative entity, equivalence, replacement, retirement,
or redirected citation was introduced. Only the collection catalog gained DCLI.

## Source and coverage

Repository: /Users/duncan/projects/hugoduncan/architecture.
Source baseline: `09fdfbff1d9bdd5580f591d642d07c71a7665826`.
All thirteen scoped source files match that commit. Inspection covered command
admission/dispatch and the selected service implementations, not just imports.

| Source responsibility | DCLI entities | Coverage |
| --- | --- | --- |
| systura_cli.py | invocation, result | Common arguments, help, decoding, locking order, caught failures, diagnostic order, JSON output and integer return |
| systura_review.py | review-command, freshness | current, resolve, history, status, find, node, graph, validate; all three authoring preview/apply pairs |
| systura_relationships.py | relationships-command | check and build, including explicit build apply |
| systura_maintain.py | maintain-command, maintenance-proposal | change, retire, restore, reindex, recover; argument judgments, lifecycle allocation and bounded drift |
| systura_authoring.py | authoring, pin-proposal, revision-proposal, init-proposal | Explicit judgments, target/source checks, allocation, bounded initialization, proposed output validation |
| systura_capture.py | capture | Read capture/recheck, writer capture, post-write state and exact pending comparisons |
| systura_catalog.py | repository-io, snapshot, catalog-parser, catalog | Exact bytes, layouts, indexes, records/edges, grammar, diagnostics, preparation views and derived TSV |
| systura_conflicts.py | conflicts | Caller assertions, path base, duplicates, loaded digests and scoped consumer checks |
| systura_graph.py | graph-projection | Selected-state discovery, neighborhoods, export and structural counts |
| systura_history.py | retained-history | Captured roots, adoption classification, exact occurrences, known IDs and retained allocation sets |
| systura_navigation.py | navigation | Bounded link repair, preservation rules and unsupported syntax rejection |
| systura_publish.py | publisher, proposal, request, apply, publish-files, coordination, recovery | Bound preview, fresh computation, request comparison, per-file atomic replacement, journal rollback and advisory locking |
| systura_request.py | request-validation, request | Saved request schema admission before publication dispatch |

The cli entity anchors the responsibility decomposition. Source rows are coverage
navigation, not an assertion that entities correspond one-to-one with modules.
Viewer modules, runtime instances, individual fields/parameters, and standard-library
or Git internals are outside this model. No complete call graph is claimed.

## Structural checks

Bounded one-off read-only checks passed for both authored working models. They checked
required fields, local vocabulary, IDs, model placement, regular files and symlink
exclusion, exact catalog columns/order/content, actual local endpoints, unique edges,
and Part of cycles. Source locator paths exist. Collection IDs are unique across
active and retired catalogs. All SCLI model-directory file digests are unchanged.

These checks are not a general parser or a shipped Entities validator. They do not
establish truth, model usefulness, runtime behavior, or protocol conformance of the
Decisions CLI. No CLI write, lock, journal, or recovery behavior was executed.

## Change and history checks

DCLI has a different purpose/boundary and new IDs; this is a new model, not a material
edit to SCLI. Revision 1 is the proposed initial allocation. A no-replacement Git
history query across refs and HEAD found no earlier content under systura/entities/.
This bounded search does not validate all possible historical identity reuse or exact
reference retrieval. Change/history validation remains incomplete. There is no
committed DCLI reference yet. No retirement/restoration operation was performed.

## Protocol observations

- Independent model identities let a whole-system model coexist with a detailed
  boundary model without shared definitions or cross-model links.
- A model can group data and behavior, such as Catalog/Record/Edge and History,
  while separately identifying selected operations whose contracts need references.
- Uses describes reliance on grouped services without claiming direct invocation.
  Calls is reserved here for apply directly invoking publish. Accepts and Returns
  express the request validator and proposal-producing operations without field nodes.
- Sequencing, advisory-lock limits, callback recomputation, and exception handling
  remain substantive prose. Part of does not encode execution order.
- The Decisions three-column relationship TSV and proposition revision rules are
  modeled subject behavior. They do not replace the Entities four-column indexes
  and whole-model revision rules used to store this model.

## Semantic review status

Author inspection found no concrete source mismatch or required new relation type
within the declared scope. Independent reviewer run `Review DCLI whole-CLI model`
is still running. Its outcome is not yet included; semantic review is incomplete.
The source-model trial does not establish task-wide requirement satisfaction.

The checked DCLI directory has SHA-256
`d460ef85dec211a1c2b863d841e0ecdb8622e967cc7a2bf11bb25b19f2171da7`.
The digest covers sorted regular files under the model directory, using each
repository-root-relative path, NUL, file bytes, and NUL. It identifies pending evidence,
not a protocol exact-commit reference. Source AST inspection also matched all 21
public command names: 14 review/authoring, two relationship, and five maintenance
routes. Apply flags are modes of those routes, not additional command names.

## Review follow-up

The independent review subsequently failed on overstated reindex lifecycle protection
and symlink-rejection responsibility. Both claims are corrected in pending DCLI
revision 2. See [correction evidence](whole-cli-model-corrections.md) for materiality,
source checks, the new digest, and remaining limits. This supersedes the earlier
in-progress review status; the original digest identifies only the reviewed draft.
