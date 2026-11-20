# Implementation notes

## 2026-11-19 — Task creation and orientation

Read mementum/state.md, munera/plan.md, the Decisions protocol entry point and
versioning rules, task 021's design/audit/review, CLI requirements and publication
choices, maintained command/result guides, and the three public CLI argument paths.
The worktree was clean before task creation. Task 022 is the next unused task ID.

Observed mandatory token-bound apply in authoring, navigation/lifecycle maintenance,
and relationship build. Recovery already uses one explicit `recover --apply` call.
The result contract explicitly says tokens bind inputs, not authorization or
reconciliation. CLI-R4/R11, CLI-D1, D14, and task-012 allocations require explicit
applicability review; D39 alone does not change them.

Selected task design: preview by default, direct `--apply`, no saved-preview mode,
required semantic inputs, unchanged execution-time publication protections. Optional
previews will not bind later writes. No runtime, protocol, model proposition, or
workflow has been changed. No implementation tests have been run for this task.

## 2026-11-19 — Pre-implementation review and interface slice

No actor-step handoff data was supplied beyond the requested task path. Confirmed
the repository worktree at /Users/duncan/projects/hugoduncan/architecture and a clean
starting state. Reviewed the requested coding/testing skills; this slice changes
Markdown only, so no Clojure-specific checks apply.

Recorded model dispositions and exact command/result mapping in design-review.md
and interface-plan.md. Model reconciliation remains open, not implicitly completed
by this review. Next slice must inspect retained allocations before replacing
CLI-D1/D14 or advancing CLI-R4/R11. Task-012 choices remain historical allocations;
the current CLI successor must explicitly delimit their applicability.

Key implementation finding: saved-preview transport and execution capture share the
request structure. Remove the public request/token payload and saved-request loader,
not the capture baseline or pre-publication recomputation. Omitted conflict files
will mean an empty invocation-local list, not inherited saved paths.

Verification: `python3 -m unittest tests.test_systura_review
tests.test_systura_viewer_contract` passed 20 tests (8.124 s), using existing tests.
This is baseline read/obsolete-event evidence only; no new write behavior is tested
or implemented. No dependencies, runtime APIs, or model propositions changed.


## 2026-11-19 — Continuing requirement revision slice

No additional actor-step path, worktree, or PR metadata was supplied. Revised
CLI-R4/R11 materially to revision 2; identities, titles, paths, and links stay intact.
`python3 scripts/systura_review.py history CLI-R4` and the same command for CLI-R11
each returned two retained exact occurrences, all at revision 1, with no diagnostics.
Thus 2 is the next unused retained revision for each continuing requirement.

Reviewed CLI-R4's Related to CLI-R1 and CLI-R11's Refines CLI-R4 against their
proposed meanings: reliable caller-directed maintenance and the more specific safe
write obligation remain appropriate. Incoming CLI-R12/CLI-R17 refinements remain
compatible with navigation and invocation-local coordination. R22's refinement
remains historical task-012 allocation, not evidence for the new interaction. No
direct incoming Addresses or Depends on edges target either changed requirement;
no pins were changed. CLI-D1/D14 still conflict and need replacement next; this
slice does not claim complete model reconciliation or runtime conformity.

Verification: `python3 scripts/systura_relationships.py check` exited 0: 182 nodes,
455 edges, exact index match, only CLI-R4/R11 pending. It reports 163 existing
unassessed links, not approval. `git diff --check` passed. No runtime or test code
changed; no new tests or Clojure checks apply to this Markdown-only slice.

## 2026-11-19 — Governing decision replacement slice

Recorded CLI-D2 as the single product successor to CLI-D1 and D14. Both predecessors
are retired at revision 2, with their meaning and existing pins preserved. History
queries returned two CLI-D1 and four D14 exact occurrences, all at revision 1 and
without diagnostics. Retained filename and index-history searches found no CLI-D2
allocation. The existing maintenance CLI performed retirements and navigation repair;
its token interface remains in force until the runtime slice. Temporary preview files
were outside the repository. No historical task files were changed.

Outgoing review dispositions: the two Replaces edges describe the selected change;
the five Addresses edges express intended contributions to safe low-effort writes,
explicit apply, coordination, mechanical maintenance, and relationship integrity.
Their bases remain unassessed, not copied from predecessors. D10 remains the selected
authority dependency, also unassessed; retired D12 is not a dependency of the new
choice because current material-revision rules supersede its compact-SHA contract.
Q2 remains affected without a savings claim. Existing predecessor outgoing links
retain their historical meaning and pins. D33/D39 path repairs retain their logical
targets and meaning, so their revisions remain unchanged. No incoming pin was advanced.
Task-012 R22/R23/D27/D28 applicability is explicit in CLI-D2, not rewritten in task 012.

Verification: `python3 scripts/systura_relationships.py check` passed with 183 nodes,
464 edges, exact index match, and 169 unassessed links (six added by CLI-D2).
`python3 -m unittest tests.test_systura_review tests.test_systura_viewer_contract`
passed 20 tests in 8.323 s. `git diff --check` passed. This Markdown/model slice adds
no runtime tests or dependencies; Clojure standards do not apply. Structural checks
and existing read tests do not establish semantic approval or new write behavior.
Next slice starts at direct guarded publication using interface-plan.md; current
commands still require saved previews and tokens. Model reconciliation is complete
with reviewable successor edges explicitly unassessed.

## 2026-11-19 — Invocation-local publication boundary

Added `systura_publish.apply_proposal(root, proposed, compute)` within the existing
publisher. It accepts a validated invocation-local Proposal, refuses an unfinished
journal, and recomputes against its capture immediately before publication. A changed
capture returns `capture-race`; failed rechecks remove the newly created journal.
No-op proposals also recheck. Existing atomic publication and recovery are unchanged.

This is an internal integration slice, not a second public publication mode. Public
commands still use the old publisher. Next slice must switch all three callers and
their fixtures together, then remove `apply`, `load_preview`, request-schema import,
and token presentation. The new callback returns a Proposal, not the old tuple.
No dependencies, components, or public result schemas changed. Clojure checks do not
apply to these Python changes. No additional actor-step or PR handoff was supplied.

Verification: `python3 -m unittest tests.test_systura_direct_publication` passed
3 tests using real Git/catalogs without mocks. They cover preview/edit/current apply,
HEAD/index preservation, execution-time edit refusal including no-op proposals, and
unfinished-journal refusal. `python3 -m unittest tests.test_systura_capture
tests.test_systura_revision tests.test_systura_operation_lock
tests.test_systura_viewer_contract` passed 46 tests. `git diff --check` passed.
These checks do not establish new public command behavior; family integration,
semantic rejection coverage, maintained guidance, and full acceptance review remain.


## 2026-11-19 — Direct proposal integration verification

Added real-Git tests for pin, init-marker, change, retire, restore, and reindex
proposals through `apply_proposal`. Each publication preserves HEAD, the Git index,
and unrelated unstaged bytes. Assertions cover pin text, marker/index insertion,
lifecycle state, title repair, and exact relationship-index output. No mocks,
dependencies, runtime changes, or new components were added. Clojure standards do
not apply to these Python tests.

The first test run confirmed that restore must not follow an uncommitted retirement:
`lifecycle_revision` requires the pending transition to be committed first. The test
now commits between lifecycle operations, outside the publisher. Reindex is a no-op
on this valid catalog; drift repair remains covered by existing maintenance tests.

Verification: `python3 -m unittest tests.test_systura_direct_publication
tests.test_systura_capture tests.test_systura_operation_lock
tests.test_systura_viewer_contract` passed 35 tests in 16.668 s.
`git diff --check` passed. This slice extends internal integration evidence only.
Next slice still needs the coordinated three-entry-point and fixture migration,
legacy transport removal, public family/rejection tests, and maintained guidance.
Relationship-build direct integration and recovery acceptance evidence remain open.

## 2026-11-19 — Relationship-build publication slice

Extracted the existing relationship-build computation as
`systura_relationships.proposal(root, head, operation)`. The public dispatcher uses
this same builder; public syntax and saved-preview behavior are unchanged. This
reuses the existing component, without a new dependency or policy choice. No extra
actor-step, worktree, or PR handoff was supplied.

The direct-publication test now covers relationship-index drift repair, non-mutating
proposal construction, and preservation of HEAD, staged bytes, and unrelated working
bytes. It uses real Git and catalogs without mocks. Next slice can switch all three
entry points using their proposal builders; legacy transport removal still needs
coordinated fixture and public-test changes. No Clojure files changed, so the requested
Clojure standards require no language-specific verification.

Verification: `python3 -m unittest tests.test_systura_direct_publication
 tests.test_systura_review tests.test_systura_operation_lock
 tests.test_systura_viewer_contract` passed 33 tests in 15.641 s.
`git diff --check` passed. Public direct-apply behavior, recovery acceptance review,
and maintained-interface guidance remain open; these tests do not establish them.

Follow-up inspection found a local preview variable that shadowed the extracted
builder. Renamed it before handoff. The real `python3 scripts/systura_relationships.py
build` preview passed, and the same 33 tests passed again in 14.573 s. No model or
index files were written by the preview.

## 2026-11-19 — Direct-proposal recovery verification

Added two state-based recovery tests using a real maintenance proposal and Git
repository, without mocks. A constructed partial-publication journal restores exact
working bytes and preserves HEAD and staged state. A later edit blocks all rollback
and retains the exact journal. This tests recovery from a representative interrupted
state, not process termination during publication. No runtime, dependencies, or
components changed; Clojure-specific checks do not apply. No additional actor-step
or PR metadata was supplied.

Initial tests showed that revision and pin proposals in this fixture change only one
file. The tests now use a title-change proposal to exercise multi-file recovery.
The coordinated public-entry-point and fixture migration remains the next runtime
slice; do not treat this internal evidence as completion of the public acceptance
criteria or removal of token transport.

Verification: `python3 -m unittest tests.test_systura_direct_publication
 tests.test_systura_capture tests.test_systura_operation_lock
 tests.test_systura_viewer_contract` passed 38 tests in 18.620 s.
`git diff --check` passed.


## 2026-11-19 — Invocation input-change verification

Added direct-publisher refusal tests for changed HEAD, an unrelated staged file,
a new retained ref, and changed conflict-file bytes. Each uses real Git and the
revision proposal builder, with no mocks. Refusal preserves the external change,
working files, HEAD, and index, and removes the newly created journal. The conflict
case changes bytes without changing its assertions, so it checks exact-input binding.

The public migration remains coordinated work across all three entry points and
the saved-preview fixtures; this pass does not change public behavior or remove
transport. No new component, dependency, schema, or policy choice was needed.
No additional actor-step or PR handoff was supplied. Clojure checks do not apply
to the Python-only test changes.

Verification: `python3 -m unittest tests.test_systura_direct_publication
 tests.test_systura_capture tests.test_systura_operation_lock
 tests.test_systura_viewer_contract` passed 42 tests in 18.233 s.
`git diff --check` passed. These are deterministic boundary tests, not concurrent
process timing tests or evidence of the planned public direct-apply interface.


## 2026-11-19 — Public recovery boundary

Moved the two direct-proposal recovery checks to the real maintenance CLI process.
They now verify the public recovery result and error envelopes as well as exact
rollback, unchanged HEAD/index/unrelated bytes, and journal preservation after a
later edit. The journal still represents a constructed interruption state, not a
killed publisher. Existing internal recovery behavior is exercised through the CLI;
no mocks, dependencies, runtime behavior, or components were added.

No additional actor-step or PR metadata was supplied. Clojure-specific checks do
not apply to these Python tests. The next runtime slice remains the coordinated
three-entry-point/fixture migration and token removal; public recovery is already
explicit and does not need a new command interface. Do not mark the remaining
public safety acceptance review complete from these checks.

Verification: `python3 -m unittest tests.test_systura_direct_publication
 tests.test_systura_operation_lock tests.test_systura_viewer_contract` passed
38 tests in 15.431 s. `git diff --check` passed.


## 2026-11-19 — Unsafe destination replacement verification

Added a real-filesystem direct-publication check for a destination replaced by an
external symlink after proposal capture. It returns `invalid-catalog`, preserves
the symlink and external target bytes, HEAD, index, and remaining working files,
and removes the newly created journal. No mocks, runtime changes, dependencies,
or components were added. Clojure-specific checks do not apply.

Inspected the coordinated public migration and discarded partial runtime edits:
its saved-request fixture and token assertions must migrate together with all three
entry points. That remains the next runtime slice; no mixed public interface is
left in this pass. No additional actor-step or PR metadata was supplied.

Verification: `python3 -m unittest tests.test_systura_direct_publication
 tests.test_systura_capture tests.test_systura_operation_lock
 tests.test_systura_viewer_contract` passed 43 tests in 19.574 s.
`git diff --check` passed. This deterministic capture-boundary test does not prove
protection against arbitrary external edits after the final execution-time check.


## 2026-11-19 — Shared execution boundary integration

Routed the existing saved-preview adapter through `apply_proposal`. All current
writers now use the invocation-local execution recheck; saved-preview validation
still occurs first. A change after that comparison returns `capture-race`, rather
than `stale-preview`. Earlier preview mismatches retain their old errors until the
coordinated public migration removes the adapter. No new component or dependency
was added. The public command syntax is unchanged.

Added a deterministic real-repository check that changes source bytes after the
adapter's first computation. Refusal preserves those bytes and removes the journal.
This temporary adapter test must be removed with the legacy adapter; direct-publisher
race tests remain. Next slice still needs all three command parsers, their saved-file
fixtures, result presentation, and maintained guidance migrated together.

Verification: `python3 -m unittest tests.test_systura_direct_publication
 tests.test_systura_authoring tests.test_systura_revision tests.test_systura_pin
 tests.test_systura_init tests.test_systura_maintain tests.test_systura_conflicts
 tests.test_systura_operation_lock tests.test_systura_viewer_contract` passed
173 tests in 169.486 s. `git diff --check` passed. Tests use real Git and files,
without mocks. Clojure checks do not apply to this Python-only slice. No additional
actor-step, worktree, or PR metadata was supplied. Public interface acceptance and
legacy transport removal remain incomplete.


## 2026-11-19 — Pin semantic rechecks during direct publication

Added two real-repository tests that change a target body or source revision after
pin proposal capture. Recomputing refuses the now-pending target (`invalid-pin`)
or the now-inapplicable source classification (`prepared-revision-required`).
These semantic errors precede generic capture comparison. Both preserve the exact
external edit, index, and HEAD, and remove the new journal. No runtime, dependency,
component, or public-interface change was made. Clojure checks do not apply.
No additional actor-step or PR handoff was supplied.

Verification: `python3 -m unittest tests.test_systura_direct_publication
 tests.test_systura_pin tests.test_systura_viewer_contract` passed 54 tests in
24.388 s. Initial HEAD assertions needed newline normalization; the corrected run
passed. `git diff --check` passed. Next slice still needs the coordinated public
migration and saved-preview fixture removal. These internal checks do not establish
public direct-apply acceptance or test argument-parser affirmation requirements.


## 2026-11-19 — Public semantic-input admission tests

Added state-based public CLI checks for omitted affirmation/classification, invalid
pin kind/revision, prepared-revision pairing, and revision classification/reason
rules. Each case preserves exact working/index state and HEAD and creates no
journal. Tests use real Git and subprocesses, without mocks. Legacy saved-request
tests remain until transport removal; the new tests require only command-name
changes during migration. No runtime, schema, dependency, or component changed.
Clojure-specific checks do not apply. No additional actor-step or PR handoff was
supplied.

The coordinated runtime migration remains open. Inspection confirms that several
legacy suites inspect request internals, not just fixture methods; changing fixture
helpers alone is insufficient. This slice adds independent semantic admission
coverage without leaving a mixed runtime interface or broken legacy tests.

Verification: `python3 -m unittest
 tests.test_systura_authoring.SemanticInputUsageTests
 tests.test_systura_direct_publication tests.test_systura_viewer_contract` passed
38 tests in 17.959 s. These tests exercise current preview parsers, not direct apply.
The full `tests.test_systura_authoring` suite also passed 23 tests in 16.956 s.
`git diff --check` passed.


## 2026-11-19 — Direct publication lock lifetime

Added a real-process check for competing reads and maintenance during the direct
publisher's recheck and after publication while the caller still holds the lock.
Both receive `writer-busy`; a public read succeeds after release. Publication
preserves HEAD and the staged index and leaves no journal. Existing unfinished
journal refusal tests also pass. No mocks, runtime changes, components, or
dependencies were added. Clojure checks do not apply to this Python test slice.
No additional actor-step or PR handoff was supplied.

Verification: `python3 -m unittest tests.test_systura_direct_publication
 tests.test_systura_operation_lock tests.test_systura_viewer_contract` passed
43 tests in 21.383 s. `git diff --check` passed. This verifies the existing caller-held
lock contract, not a public direct-apply interface. The coordinated three-entry-point
migration, saved-request test migration, transport removal, and maintained guidance
remain the next runtime slice; no blocker or new policy decision was found.


## 2026-11-19 — Shared direct-result boundary

Added `systura_cli.proposal_result` in the existing CLI component. It computes a
proposal, optionally applies it through the guarded publisher, and returns the
planned token-free payload. Write results obtain pending IDs and diagnostics from
the post-write catalog. The caller must retain the operation lock. Public dispatchers
remain unchanged; the next slice must connect all three and migrate legacy fixtures
together. No new component, dependency, or policy choice was introduced.

A real-repository test verifies non-mutating preview, current-input application,
result modes/diffs, internal capture data, pending state, and HEAD/index preservation.
An initial assertion incorrectly expected unchanged body text inside the bounded
unified diff; the corrected assertion checks the resulting file. No mocks were used.
Clojure checks do not apply to these Python changes. No additional handoff metadata
was supplied.

Verification: `python3 -m unittest tests.test_systura_direct_publication
 tests.test_systura_operation_lock tests.test_systura_viewer_contract` passed
44 tests in 18.298 s. `git diff --check` passed. This is internal integration evidence,
not public-interface acceptance.


## 2026-11-19 — Canonical direct-result operation names

Found that the shared result helper exposed legacy `preview-*` authoring names.
It now copies the operation descriptor with the canonical scope as its name; captured
proposal data stays unchanged. Expanded existing real-repository family checks to
exercise both result modes for pin, init-marker, change, retire, restore, reindex,
and build. Revision coverage also checks the canonical name. No-op reindex still
reports explicit write mode with no changed files. No mocks, components, or
dependencies were added; Clojure checks do not apply to these Python changes.

Verification: `python3 -m unittest tests.test_systura_direct_publication
 tests.test_systura_operation_lock tests.test_systura_viewer_contract` passed
44 tests in 22.256 s. `git diff --check` passed. No additional actor-step or PR
metadata was supplied. Public dispatchers still use legacy transport; the next
slice must migrate all three and their saved-request tests together. This result
boundary correction is not public-interface completion.


## 2026-11-19 — Preserve proposals through the transport adapter

Commit cfcddb7 changes the internal `publish.apply` callback and return contract
from request/before/after tuples to `Proposal`. All three callers and the adapter
race test use that contract. This removes discarded context and reconstruction.
Public syntax and results remain unchanged. No component or dependency was added.
No additional actor-step or PR metadata was supplied. Clojure checks do not apply.

Next slice can connect proposal callbacks to `proposal_result` without another
conversion. Coordinated parser/test migration and transport removal remain open.
Verification: `python3 -m unittest tests.test_systura_direct_publication
 tests.test_systura_authoring tests.test_systura_maintain tests.test_systura_pin
 tests.test_systura_revision tests.test_systura_init tests.test_systura_viewer_contract`
passed 159 tests in 179.789 s using real Git/files without mocks. The adapter race
test retains execution-time refusal coverage. `git diff --check` passed. This is
not evidence of public direct apply. A task-note update script had a syntax error;
the corrected update is committed separately from the verified runtime change.


## 2026-11-19 — Public direct-apply migration

All three public dispatchers now use the shared direct-result boundary. Authoring
uses pin/revision/init-marker; all ordinary writers preview by default and accept
--apply. Omitted conflicts mean an empty list. Removed the saved-request adapter,
loader, presentation/token helpers, Proposal tuple helper, and request-schema module.
No dependencies or components added. Entry-point help now describes direct apply.
No additional actor-step/PR metadata was supplied; Clojure checks do not apply.

Public real-process tests now cover every ordinary write family, preview preservation,
current-input revision apply, pending results, unchanged HEAD/index/unrelated bytes,
and obsolete-syntax refusal. Existing capture/recovery tests remain; the temporary
adapter test was removed. Tests use real Git/files, not mocks.

Deviation: runtime and public-family migration is committed before the remaining
legacy suite conversion. Those suites still call removed commands and inspect
request/token fields. Next slice must migrate tests/systura_fixtures.py and affected
suites listed in interface-plan.md, not reintroduce compatibility transport. Maintained
guides and broad acceptance review remain open.

Verification: python3 -m unittest tests.test_systura_direct_publication
 tests.test_systura_authoring.SemanticInputUsageTests tests.test_systura_review
 tests.test_systura_viewer_contract passed 41 tests in 25.902 s. Relationship check
and git diff --check passed. Full unittest discovery failed in legacy suites and
was stopped by the 120-second tool timeout; no full-suite success is claimed.


## 2026-11-19 — Revision suite migration

Migrated all 17 revision tests to explicit `revision` inputs and direct `--apply`.
Edits and retained allocations added after preview now succeed against current state;
execution-race refusal remains covered in the direct-publication suite. Obsolete
apply syntax is checked for usage refusal and repository preservation. History damage,
prepared revision, materiality, and conflict checks retain real Git/files, without mocks.
No runtime, component, dependency, or policy change; no Clojure-specific checks apply.
No additional actor-step or PR metadata was supplied.

Next slice must migrate the other legacy suites and shared fixtures; this pass does
not make full regression pass. Revision helpers now return the result directly and
apply accepts operation arguments, not a saved path/token. Maintained guides and
acceptance review remain open.

Verification: `python3 -m unittest tests.test_systura_revision` passed 17 tests
(16.119 s). `python3 -m unittest tests.test_systura_direct_publication
tests.test_systura_viewer_contract` passed 38 tests (25.840 s). `git diff --check`
passed. No full regression success is claimed.


## 2026-11-19 — Init-marker suite migration

Migrated init-marker tests from saved files/tokens to explicit ID/path inputs.
Edits after preview now initialize the current draft. Rejection cases run in both
preview and apply modes and check exact repository preservation and journal absence.
Added direct apply without prior preview, HEAD/index/unrelated-byte preservation,
and obsolete-syntax refusal that preserves the caller's saved file. Real Git and
subprocesses are used without mocks. No runtime, component, dependency, or policy
change; Clojure checks do not apply. No additional actor-step or PR handoff was supplied.

Next slice must migrate the remaining legacy suites and shared fixtures. These
changes do not establish full regression success; maintained guides and acceptance
review remain open. Init helpers now return results directly and apply accepts
explicit operation inputs, not saved paths or tokens.

Verification: `python3 -m unittest tests.test_systura_init` passed 13 tests
(9.339 s). `python3 -m unittest tests.test_systura_revision
 tests.test_systura_direct_publication tests.test_systura_viewer_contract` passed
55 tests (36.407 s). `git diff --check` passed.


## 2026-11-19 — Pin suite migration

Migrated 18 pin tests to explicit inputs and direct apply. Source and catalog edits
after preview now use current state; pending targets still fail. Conflict files are
explicit per-invocation inputs, not inherited from preview. Semantic rejection checks
exercise both modes and preserve repository state. Obsolete saved syntax leaves the
caller file untouched. Publication checks preserve HEAD and unrelated staged/working
bytes. Tests use real Git and subprocesses without mocks.

Pin helpers are local to this suite; shared legacy fixtures remain unchanged because
other unmigrated suites still use them. Next slice must migrate those suites and
fixtures, then update maintained guidance and run full regression. No runtime,
component, dependency, or policy changed. Clojure-specific checks do not apply.
No additional actor-step, worktree, or PR metadata was supplied.

Verification: `python3 -m unittest tests.test_systura_pin` passed 18 tests (15.149 s).
`python3 -m unittest tests.test_systura_revision tests.test_systura_init
 tests.test_systura_direct_publication tests.test_systura_viewer_contract` passed
68 tests (48.784 s). `git diff --check` passed. Full regression remains open.


## 2026-11-19 — Conflict suite migration

Replaced build saved-request binding assertions with current conflict-file application
and explicit per-invocation path checks. A missing explicit file fails without writes;
omitting that path applies without inheriting preview inputs. Preview checks preserve
working bytes, HEAD, and index; successful build checks preserve HEAD/index. Existing
read conflict rules and execution-time conflict capture tests remain. Tests use real
Git, files, and processes without mocks. No runtime, dependency, component, or policy
changed; Clojure-specific checks do not apply. No additional handoff metadata was supplied.

Next slice must migrate the remaining authoring, maintenance, relationship-build,
lock, and other legacy callers and shared fixtures. Maintained guidance and full
regression remain open. The conflict suite no longer uses the legacy fixture preview
or apply helpers; those helpers remain for other suites.

Verification: `python3 -m unittest tests.test_systura_conflicts
 tests.test_systura_direct_publication tests.test_systura_viewer_contract` passed
53 tests (35.217 s). `git diff --check` passed. No full regression success is claimed.

## 2026-11-19 — Operation-lock suite migration

Updated lock admission tests to use current revision, relationship-build, and reindex
preview/apply commands. Valid direct writes return `writer-busy` under contention;
obsolete authoring commands and saved-preview options return `usage` before lock
acquisition. Both checks preserve repository bytes. Existing process-exit release,
read lock lifetime, recovery admission, and independent-worktree checks remain.
Tests use real Git, files, pipes, and subprocesses without mocks.

Next slice must migrate remaining authoring, maintenance, relationship-build and other
legacy callers and shared fixtures. No runtime, dependency, component, or policy
changed; Clojure-specific checks do not apply. No additional actor-step or PR metadata
was supplied. The worktree is /Users/duncan/projects/hugoduncan/architecture.

Verification: `python3 -m unittest tests.test_systura_operation_lock
 tests.test_systura_direct_publication tests.test_systura_viewer_contract` passed
44 tests (23.862 s). `git diff --check` passed. Full regression and maintained-guide
updates remain open; this slice does not establish complete task acceptance.


## 2026-11-19 — Relationship-build test migration

Migrated relationship-build round-trip, input-change, and writer safety tests and
BuildRepository helpers to direct apply. Preview returns a result; apply takes only
an optional expected exit code. Removed saved-request tampering assertions in this
family; obsolete options now fail without changing repository or caller-file bytes.
Changes after preview use current source, staged state, and refs. Existing capture
race, invalid-catalog, contention, and recovery checks remain. No runtime, component,
dependency, or policy change; Clojure checks do not apply. Tests use real Git/files
and subprocesses without mocks. No additional actor-step or PR data was supplied.

Next slice must migrate the remaining classes in test_systura_authoring.py (shell
examples, authoring writers, request-schema checks), maintenance tests, and remaining
legacy fixtures. The whole authoring module is not yet migrated or passing.

Verification: the RoundTripTests, TamperTests, and WriterTests classes plus
`tests.test_systura_conflicts` passed 28 tests (12.867 s).
`python3 -m unittest tests.test_systura_direct_publication
 tests.test_systura_viewer_contract` passed 38 tests (22.983 s).
`git diff --check` passed. Full regression and maintained guidance remain open.


## 2026-11-19 — Remaining authoring test migration

Migrated the shell example and authoring lock/journal checks to direct operation
inputs. Replaced removed request-schema tampering tests with obsolete-option refusal
and exact caller-file preservation. Semantic usage cases now run in both preview
and apply modes. Tests use real Git, files, and subprocesses without mocks. No runtime,
component, dependency, or policy changed; Clojure-specific checks do not apply.
No additional actor-step or PR metadata was supplied.

Next slice must migrate maintenance tests and remaining legacy fixture helpers.
The whole authoring module now passes; maintained guides and full regression remain
open. Shell commands in this test use current syntax, but this does not establish
that maintained documentation has been updated.

Verification: `python3 -m unittest tests.test_systura_authoring` passed 20 tests
(11.582 s). `python3 -m unittest tests.test_systura_direct_publication
 tests.test_systura_operation_lock tests.test_systura_viewer_contract` passed
44 tests (28.094 s). `git diff --check` passed. No full regression success is claimed.


## 2026-11-19 — Maintenance suite migration

Migrated maintenance preview/apply helpers and all maintenance tests to direct inputs.
Preview returns the result only; apply no longer performs a preliminary preview.
Edits, arguments, staged state, and refs changed after preview use current inputs.
Removed request-loader assertions and replaced them with obsolete-option refusal that
preserves the caller file. Navigation, lifecycle, invalid-input, and recovery checks
remain. Tests use real Git, files, and subprocesses without mocks. No runtime,
component, dependency, or policy changed; Clojure checks do not apply. No additional
actor-step or PR metadata was supplied.

Next slice must remove or migrate remaining shared legacy fixture helpers and callers,
then update maintained guidance and run full regression. Maintenance helpers are local
to test_systura_maintain.py; shared helpers have not changed. No full regression success
is claimed.

Verification: `python3 -m unittest tests.test_systura_maintain` passed 52 tests
(105.628 s). `python3 -m unittest tests.test_systura_direct_publication
 tests.test_systura_viewer_contract` passed 38 tests (21.117 s).
`git diff --check` passed.


## 2026-11-19 — Shared fixture and remaining caller migration

Removed unused saved-pin helpers from PinRepository. Migrated line-ending,
index/directory safety, numeric admission, model/storage, and catalog tests to current
commands and direct inputs. These checks retain real Git/files and state assertions,
without mocks. No runtime, component, dependency, or policy changed. Clojure-specific
checks do not apply. No additional actor-step or PR metadata was supplied.

Verification: the line_endings, index_modes, directory_modes, model_migration,
storage_layout, and decimal_limits modules passed 27 tests (152.675 s).
The authoring, direct_publication, and viewer_contract modules passed 58 tests
(39.581 s). The catalog module passed 32 tests (9.561 s). All commands used
`python3 -m unittest tests.test_systura_<module>`. `git diff --check` passed.

Full `python3 -m unittest discover -s tests` ran for over ten minutes without a
summary and was terminated. A fail-fast verbose run identified its first failure:
the catalog test still expected direct build apply to fail. That assertion now
checks write mode and exact published bytes; the catalog module passes. Full
regression is not established. Next slice must update maintained guidance and run
bounded CLI regression separately from browser discovery, then finish acceptance
review. Remaining old command spellings in tests are deliberate refusal cases.


## 2026-11-19 — Maintained authoring guide

Updated the revision-tooling guide to direct pin/revision/init-marker inputs and
relationship build apply. It distinguishes edits after optional preview from
execution-time races and states semantic caller responsibilities, pending results,
obsolete-syntax refusal, and inert saved files. No runtime, component, dependency,
or policy changed. No additional actor-step or PR metadata was supplied.

Next slice must update navigation-maintenance and result-contract pages, audit
remaining current-policy descriptions, then complete bounded regression and safety
acceptance review. Historical evidence is unchanged. Existing real-repository tests
cover this documentation slice; no mock or source-text assertion was added. Clojure
checks do not apply to Markdown-only changes.

Verification: inspected public authoring help for all three operations.
`python3 -m unittest tests.test_systura_authoring
 tests.test_systura_direct_publication tests.test_systura_viewer_contract` passed
58 tests (31.069 s). `git diff --check` passed. Full regression remains unverified.


## 2026-11-19 — Maintained navigation guide

Updated navigation-maintenance to CLI-D2, optional preview, and direct apply. Removed
saved-token examples and obsolete pin command references. The guide separates edits
after preview from invocation-local checks and retains classification, pin preservation,
pending-state, and recovery limits. No runtime, component, dependency, or policy changed.
No additional actor-step, worktree, or PR metadata was supplied. The design is unchanged;
result-contract pages and the current-policy audit are next, followed by regression
and acceptance review.

Verification: inspected maintenance top-level and change help.
`python3 -m unittest tests.test_systura_maintain tests.test_systura_viewer_contract`
passed 71 tests (104.552 s), using existing real-repository tests without mocks.
`git diff --check` passed. No new tests are needed for this documentation-only slice;
Clojure-specific checks do not apply. Full regression remains unverified.


## 2026-11-19 — Result-contract documentation

Updated operation payloads and publication compatibility to token-free default preview
and direct apply. Removed the obsolete stale-preview error and changed coordination
authority to CLI-D2. Read envelopes, conflict-file format, and recovery remain unchanged.
Checked the descriptions against the shared result boundary and interface plan. No
runtime, dependency, component, or policy changed. No extra actor-step or PR metadata
was supplied. Clojure checks do not apply to this Markdown-only slice.

Verification: `python3 -m unittest tests.test_systura_authoring
 tests.test_systura_direct_publication tests.test_systura_viewer_contract` passed
58 tests (32.196 s), using existing real-repository tests without mocks.
`git diff --check` passed. No new tests were needed for this documentation change.
Next slice must audit remaining current-policy descriptions, then complete bounded
regression and public safety acceptance review. Full regression is not established.


## 2026-11-19 — Current-policy guidance audit

Corrected CLI model navigation to cite CLI-D2 and describe the implemented interface.
Updated viewer integration guidance without changing its confirmation or request-token
policy. No propositions, pins, runtime, components, or dependencies changed. No extra
actor-step or PR metadata was supplied. Clojure checks do not apply to Markdown.

Next slice must address obsolete command names in systura_authoring.py diagnostics
and the independent DCLI Entities trial model, which still describes removed request
validation and saved apply. Do not silently edit its recorded revision or treat it as
current runtime evidence. Historical task/archived choice text remains unchanged.
These findings are follow-up work, not a human blocker.

Verification: `python3 -m unittest tests.test_systura_authoring
 tests.test_systura_direct_publication tests.test_systura_viewer_contract` passed
58 tests (35.888 s), using existing real Git/files without mocks. No new tests were
needed for these guidance corrections. `git diff --check` passed. Full regression
and public safety acceptance review remain open.


## 2026-11-19 — Authoring diagnostic correction

Changed the uncommitted-identity diagnostic to name `init-marker`, not its removed
preview command. Updated proposal docstrings. Inspected internal operation descriptors:
they are invocation-local capture data, not dispatch commands or public results. Their
private names remain unchanged; the shared result boundary already uses canonical names.
No schema, component, dependency, or policy changed. No additional actor-step or PR
metadata was supplied. Clojure checks do not apply to these Python changes.

Extended the real-repository uncommitted-ID check to both preview and apply. It checks
the actionable diagnostic, unchanged working/index bytes and HEAD, and no journal,
without mocks. `python3 -m unittest tests.test_systura_revision
 tests.test_systura_direct_publication tests.test_systura_viewer_contract` passed
55 tests (36.503 s). `git diff --check` passed. Full regression remains unverified.
Next slice must resolve the DCLI historical-scope notice or model revision, then finish
bounded regression and public safety acceptance review.

## 2026-11-19 — DCLI historical-scope notice

The family index now explicitly limits DCLI revision 2 to its recorded pre-task-022
source baseline and directs current callers to the maintained CLI guide. The working
state links that notice. No Entities model bytes, revision, runtime, component,
dependency, or policy changed. This selects the planned historical-notice option,
not a claim that the independent model has been synchronized. No additional actor-step,
worktree, or PR metadata was supplied. Clojure checks do not apply to Markdown.

Verification: `python3 -m unittest tests.test_systura_authoring
 tests.test_systura_direct_publication tests.test_systura_viewer_contract` passed
58 tests (35.122 s), using existing real-repository tests without mocks. No new tests
were needed for the orientation notice. `git diff --check` passed. Next slice must
complete bounded regression and the public safety acceptance review; neither is
established by this documentation slice.


## 2026-11-19 — Bounded regression verification

Ran all 22 non-viewer `tests/test_systura_*.py` modules plus
`tests.test_systura_viewer_contract` in one `python3 -m unittest` invocation:
331 tests passed in 356.651 s. Module selection was sorted filesystem discovery
excluding names containing `_viewer_`, followed by the contract module.
`python3 -m unittest tests.test_systura_viewer_process` passed 18 tests in 12.913 s.
These existing tests use real repositories and processes; no new tests or mocks
were needed for this verification slice. No runtime, dependency, component, or
policy changed; Clojure checks do not apply. No additional handoff data was supplied.

`python3 scripts/systura_relationships.py check` exited 0: 183 nodes, 464 edges,
exact index match, no pending records, and 169 incomplete-pin diagnostics without
errors. These unassessed links are not semantic approval. `git diff --check` passed.
The earlier full-discovery timeout is not a current CLI regression failure; this
pass deliberately excludes browser discovery and makes no full-browser claim.
Next slice must finish public safety and acceptance review, including help/error
alignment, before marking implementation complete. Maintained guidance is complete.


## 2026-11-19 — Final implementation acceptance review

Completed criterion-level review in acceptance-review.md. Clarified maintenance
help so recovery is not described as previewable, and relationship help so conflict
capture is invocation-local. No runtime behavior, schema, dependency, component,
or policy changed. No extra actor-step or PR metadata was supplied.

The 64 authoring/direct-publication/operation-lock/viewer-contract tests passed
in 29.281 s using real repositories without mocks. All three help outputs were
inspected. Relationship check passed with exact indexes and 169 unassessed links;
`git diff --check` passed. Prior bounded regression evidence remains in force.
Clojure-specific checks do not apply. All implementation checklist items are done;
no next implementation slice is required. Task closure and semantic approval are
not claimed. Recovery and external-write evidence limits remain explicit in the review.

## 2026-11-19 — Independent implementation review

- Added 2 steps to be addressed.

## 2026-11-19 — Review follow-up: decision guidance

- Addressed 1 review step: removed transient runtime status from CLI-D2.
- Non-material correction; revision 1 and the selected choice are unchanged.
  Outgoing relationships retain their meaning and unassessed status; no pins changed.
- Verification: relationship check and `git diff --check` passed.

## 2026-11-19 — Review follow-up: module guidance

- Addressed 1 review step: documented the current result/publication boundary and
  invocation-local recheck. Runtime behavior is unchanged.
- Verification: authoring, direct-publication, and viewer-contract suites passed
  (58 tests); `git diff --check` passed. No review follow-ups remain unchecked.

## 2026-11-19 — Independent implementation re-review

- No new actionable issues. The 82 authoring, direct-publication, operation-lock,
  viewer-contract, and viewer-process tests passed.

## 2026-11-19 — Independent test review

- Added 3 steps to be addressed.

## 2026-11-19 — Semantic rejection review follow-up

- Addressed 1 review step: each rejection mode checks bytes, index, HEAD, and journal independently. The 82 revision, maintenance, and init tests pass. No runtime or policy change.

## 2026-11-19 — Dispatcher lock review follow-up

- Addressed 1 review step: a traced child pauses the real dispatcher at publication recheck and post-write envelope construction. Real competing reads and maintenance calls are refused at both pauses and admitted after release. The targeted test passes. No collaborator replacement, test-owned lock, or runtime change.

## 2026-11-19 — Public write-family review follow-up

- Addressed 1 review step: explicit command cases now check fixture-derived arguments, changed paths, diffs, and exact output bytes. No production proposal or diff helper supplies expectations.
- The 44 direct-publication, operation-lock, and viewer-contract tests pass; `git diff --check` passes. All 3 test-review steps are complete. No runtime, component, or policy change.

## 2026-11-19 — Independent test re-review

- Added 1 step to be addressed.

## 2026-11-19 — Duplicate rejection-call review follow-up

- Addressed 1 review step: removed four duplicate apply-only helper calls. Separate error and preservation checks for preview and apply remain unchanged. All 52 maintenance tests pass; `git diff --check` passes. No runtime, component, or policy change.

## 2026-11-19 — Identity-conflict test review

- Added 1 step to be addressed.

## 2026-11-19 — Identity-conflict review follow-up

- Addressed 1 review step: source, target, prior-pin, prepared-source, and revision-allocation conflicts now check preview and direct apply separately, including conflict identity, working bytes, index, HEAD, and journal absence. Unrelated-conflict success cases remain.
- All 35 pin and revision tests pass; `git diff --check` passes. No runtime, component, or policy change.

## 2026-11-19 — Pin rejection test review

- Added 1 step to be addressed.

## 2026-11-19 — Pin rejection review follow-up

- Addressed 1 review step: pin precondition and usage checks now verify the expected error code and reason, working bytes, index, HEAD, and journal absence separately for preview and apply. Identity-conflict checks are unchanged.
- All 18 pin tests pass; `git diff --check` passes. No runtime, component, or policy change.

## 2026-11-19 — Numeric admission test review

- Added 1 step to be addressed.

## 2026-11-19 — Numeric admission review follow-up

- Addressed 1 review step: oversized pin inputs now include all required semantic
  arguments and assert the numeric diagnostic in preview and apply. Allocation
  overflow runs in both modes. Each invocation checks working bytes, index, HEAD,
  and journal absence; existing read checks remain.
- Both decimal-limit tests pass; `git diff --check` passes. No runtime, component,
  or policy change.

## 2026-11-19 — Final test re-review

- No new actionable issues. The 199 focused CLI and viewer contract/process tests passed.

## 2026-11-19 — Test-shaper verification pass

- No new actionable issues. Fresh runs passed 147 focused tests in 86.364 s and
  52 maintenance tests in 97.492 s.


## 2026-11-19 — Independent documentation review

- Added 4 steps to be addressed.

## 2026-11-19 — Documentation follow-up

- Addressed 1 review step: updated bundled-tool policy and breaking-interface guidance; retained acceptance limits. Checked wording against the current contract and `git diff --check`.

## 2026-11-19 — Documentation follow-up

- Addressed 1 review step: scoped the migration statements and linked current direct-apply guidance; no viewer behavior or verification claim changed. `git diff --check` passes.

## 2026-11-19 — Documentation follow-up

- Addressed 1 review step: cited CLI-D2 as current policy and linked scoped implementation evidence. D14 remains historical; acceptance limits remain explicit. `git diff --check` passes.

## 2026-11-19 — Documentation follow-up

- Addressed 1 review step: added explicit historical CLI applicability notices to VIEW-D2/D3 without changing viewer choices, revisions, or relationships. Expected-value binding remains deferred; outgoing links retain their unresolved assessment status. Documentation links and `git diff --check` pass.

## 2026-11-19 — Independent documentation re-review

- No new actionable documentation issues. The 58 authoring, direct-publication,
  and viewer-contract tests passed.

## 2026-11-19 — Code-shaper review

- Added 1 step to be addressed.

## 2026-11-19 — Proposal invariant review follow-up

- Addressed 1 review step: refuse byte-map/digest disagreement before journal creation.
  Tests cover altered before/after maps for write and no-op proposals, with unchanged
  working bytes, index, HEAD, and no journal. The regression failed before the fix.
- All 121 focused publication, capture, lock, viewer-contract, maintenance, and authoring
  tests pass; `git diff --check` passes. No new component or policy change.

## 2026-11-19 — Code-shaper re-review

- No new actionable issues. The 69 direct-publication, authoring, capture,
  operation-lock, and viewer-contract tests passed.

## 2026-11-20 — Closure on user instruction

Closed as completed after the implementation-review workflow reported no remaining
actionable issues and all checklist items were complete. Knowledge extraction
committed two memories and one memory update (`cb0aca8`, `6adc73a`, `fca03ba`).
Moved the task to munera/closed, removed its scheduled entry, and updated maintained
links and working state. No runtime or model proposition changed during closure.
Existing verification evidence and its limits remain; closure does not establish
semantic approval, resolve unassessed relationships, or imply production readiness.
