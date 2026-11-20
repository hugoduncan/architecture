# Plan

## Approach

Implement the complete [design](design.md), including all four linked sections.
Keep P1–P3 in [project-decisions.md](project-decisions.md) and T1–T4 in
[task-decisions.md](task-decisions.md) as the selected choices. This plan selects
implementation order, not a different public contract.

Use `scripts/systura.py` as the only public Decisions entry. Compose the existing
operation parsers and validators beneath `decisions review|maintain|relationships`.
Route in-process to capability handlers under the existing shared invocation
responsibility in `scripts/systura_cli.py`. Do not invoke legacy `main` functions,
launch forwarding subprocesses, or introduce a second execution lifecycle.

Separate parser registration and argument validation from executable entry handling
only where composition requires it. Keep protocol, group, and operation selectors
separate from handler fields: review/relationships currently use `args.command`,
while maintenance and recovery admission use `args.operation`. Select recovery only
for validated `decisions maintain recover --apply`. Preserve argument defaults,
semantic checks, result scopes, `systura/2`, and publication behavior.

Build help selection from the same command and global-option definitions used by
execution. Apply T4 before repository admission: recognize only the leading path,
consume global values, stop at a broken path or the first `--`, and never resume by
scanning later command words. Operation arguments cannot change selected help depth.
Invalid non-help input must produce one JSON usage error and exit 2 before Git,
conflict-file, lock, or journal admission.

Retain capability modules when needed by internal imports, but remove their public
`main` routes. Direct execution of a retained module must fail nonzero without
repository access. Removed paths may use Python's missing-file failure. No aliases
or temporary forwarding routes may remain at acceptance.

## Slice order

### 1. Inventory and baseline

Map all 18 operations to parsers, validators, handlers, result scopes, and tests.
Inventory imported entry calls, raw subprocesses, embedded child programs, fixtures,
viewer arguments, skills/workflows, and guidance. Classify historical evidence before
editing it. Run a focused pre-change baseline and retain existing-format journal
fixture provenance. Record commands, source commit, results, and limitations in
[implementation.md](implementation.md).

Slice 1 evidence is in [baseline-inventory.md](baseline-inventory.md). Fixed recovery
bytes are under `tests/fixtures/systura/task024/`; migrate the retained-journal test
command in slice 3 without regenerating those bytes. No interface change was needed.

### 2. Unified routing and argument admission

Compose the public parser and capability handlers under one guarded boundary. Add
hierarchical help and raw public process tests for every operation path, all design
help examples, invalid execution arguments, globals, and literal operands. Migrate
only the test support needed for this slice. Remove old executable routes and test
removed paths separately from retained internal modules.

Parser composition and unified routing are implemented. `scripts/systura.py` calls
capability handlers through the shared invocation owner. T4 help uses the composed
parser paths and shared global-option names. Focused outside-Git process tests pass.
All 18 operation paths now have real-process fixture coverage with result-scope
checks. The outside-Git help and raw rejection matrices now pass. Literal operands and
repeated root options also pass through real repository calls. Execution-time repeated conflict globals and Git-trace admission tests beside lock
and journal barriers now pass. Legacy public entry functions and standalone parsers are now removed. All three
capability files remain internal modules; direct execution fails without Git access.
Executable callers are now migrated and audited in slices 3–4. Old routes remain
only in intentional rejection tests, not as supported operation interfaces.

### 3. Execution safety and operation contracts

Migrate dispatcher ownership tests and operation suites to the unified entry. Verify
one lock through publication and result construction, release on success/failure,
journal barriers, and explicit recovery from a pre-consolidation journal. Retain
capture checks, optional preview/direct apply, semantic inputs, error contracts,
revision/pin rules, and unrelated-work preservation. Verify Decisions operations
with missing and malformed unrelated Entities data.

Lock and direct-publication suites now use unified dispatch, including trace-based
child barriers during publication recheck and result construction. Fixed retained
journal recovery and later-edit refusal pass without changing fixture bytes.
The shared PinRepository and Repo review helpers and review/maintenance suite helpers
now use the unified entry. Capture, status, retained history, graph, and revision
regressions pass, including raw shallow-history and actual-repository calls. Storage-layout and model-migration helpers now select explicit capability groups through
the unified entry. Their 20 non-viewer tests pass, including absent/malformed Entities
isolation and exact retained-content checks. The storage-layout viewer test remains
for slice 4. Authoring, relationship-build, and conflict helpers now use explicit unified groups,
including independent shell examples. Their suites plus pin/init pass (66 tests).
Catalog, decimal-limit, and line-ending helpers now use explicit unified groups;
their 36 tests pass with existing assertions unchanged. The imported-call audit found
removed `module.arguments` calls in protocol-scope tests, which also retain legacy
process paths. Those protocol-scope callers now use the unified entry and parser. The shared
`scoped_args` helper now requires a capability group. Safety tests now select explicit capability groups, and all transitional legacy-path
fixture constants are removed. The affected safety, recovery, and legacy rejection
suites pass (30 tests). The bounded preservation/history run now passes (196 tests); see
[preservation-verification.md](preservation-verification.md) for guarantees and limits.
The final full regression run remains open.

### 4. Maintained callers and viewer

Migrate remaining helpers, imported test dispatch, embedded process programs, and
maintained automation. Change `scripts/systura_viewer_process.py` to invoke the new
entry with `decisions review` for all six reads. Verify real processes, unchanged
viewer launch syntax, result decoding, and repository preservation. Do not add viewer
features or use private capability imports in the adapter.

The viewer adapter and socket-barrier child now use the unified entry with explicit
`decisions review`. All six reads, ordered globals, unchanged launcher syntax,
process lifetime, decoded errors, and preservation pass the focused viewer suites.
The previously excluded storage-layout viewer case also passes. Safety-test legacy constants are now removed. The executable caller audit is complete; see [caller-audit.md](caller-audit.md).
No further caller changes were needed. Maintained guidance remains in slice 5,
and the final repository-wide reference audit remains in slice 6.

### 5. Decisions, component model, and guidance

Check unused Decisions IDs and retained allocations. Record the enduring interface
and component choices; replace CLI-D4 explicitly and retire it at its next unused
revision. Follow the Decisions field, relationship, version, lifecycle, and maintenance
rules. Repair navigation without redirecting logical targets or reconciling pins.

Commit the implemented source baseline before authoring UCLI. Recheck active,
archived, and retained Entities catalogs for UCLI uniqueness; stop on collision.
Read the Entities authoring, vocabulary, relationship, storage, revision, and validation
rules. Create `Unified CLI routing` at `systura/entities/unified-cli-routing/` with
P3's purpose, membership rule, exclusions, local vocabulary, and direct contracts.
Record source commit/locations and bounded verification. Leave historical DCLI/SCLI
records unchanged. Update maintained guidance and current orientation, not historical
claims. Keep prototype maturity and unsupported Entities/analysis explicit.

Allocation and committed source inspection are recorded in
[record-allocation-and-source.md](record-allocation-and-source.md). CLI-D5/CLI-D6
are unused in reachable indexed history; CLI-D4 retirement next uses revision 2.
The existing f83d8a0 commit supplies the UCLI source baseline. CLI-D5/CLI-D6 now
record P1/P2/P3; CLI-D4 is retired at revision 2 with navigation repaired and
logical targets preserved. UCLI uniqueness was rechecked at 2b855ed: current and reachable retained catalogs
allocate only DCLI and SCLI. See the allocation record for scope and limits.
UCLI revision 1 now contains 9 entities and 19 local relationships; structural,
source, and historical-model preservation checks pass within the limits in
[ucli-verification.md](ucli-verification.md). Maintained guidance now uses the unified grammar; skills/workflows contain no legacy
script references. Historical observation records remain unchanged. Final reference
classification and full acceptance runs remain in slice 6.
The three new Addresses links remain explicitly unassessed.

### 6. Acceptance evidence and final audit

Run the complete relevant regression set, classify remaining old-name references,
and map design acceptance criteria 1–8 to evidence. Review the final diff for scope,
model/history preservation, unsupported aliases, and unresolved review pins. Record
limits rather than treating test success or model presence as semantic approval.

## Verification scope

Use real temporary Git repositories and real CLI processes. Keep raw negative calls
independent of helpers that insert command words. Observe Git access directly with
`GIT_TRACE` and valid-call positive controls, including outside Git and beside lock
or journal barriers. Empty traces do not prove absence of every filesystem read.

Use deterministic synchronization of production-dispatch child processes for lock
ownership; do not substitute a lock held by the test. Reuse existing publication,
recovery, history, conflict, preservation, and operation suites through the new entry.

Run filesystem-discovered non-viewer `tests/test_systura_*.py` modules plus
`tests.test_systura_viewer_contract` with `python3 -m unittest`. Separately run viewer
process, preservation, and launcher suites in the foreground. Record exact module
lists, test counts, exit codes, failures, and exclusions. No new browser feature
matrix is required for unchanged viewer behavior.

## Risks and blockers

- Nested dispatch can double-lock or duplicate output: keep one invocation owner.
- Parser destinations can hide recovery: test routing and journal admission together.
- Help can mistake values/operands for commands: cover T4's full boundary cases.
- Migrated helpers can hide legacy support: retain independent raw process checks.
- Internal entry imports can survive string replacement: inspect callers and child programs.
- Model work can expand scope: apply P3's membership rule, not a full call graph.
- Historical allocations can collide: recheck before authoring; report conflicts.
- Lifecycle maintenance can touch historical navigation: inspect each repair and retain
  citation meaning, original pins, and unchanged DCLI/SCLI content.

No design blocker is known. Module layout and new Decisions IDs remain implementation
choices constrained above; neither changes the selected interface or UCLI identity.

## Planning review — 2026-11-19

Reviewed plan ambiguity with `steps.md` read-only. The source-baseline step can record
an existing implementation commit; it does not require an empty commit. Checked all
design sections against P1–P3, T1–T4, governing propositions, and protocol rules.
No unresolved design ambiguity or inconsistency was found. Runtime checks remain
implementation work.

## Final implementation status

All six slices are complete. The final 358-test regression and 24-test viewer run
pass without exclusions beyond the planned viewer boundary. See
[acceptance-verification.md](acceptance-verification.md) for exact modules, reference
classification, acceptance mapping, and limits. Earlier slice descriptions retain
their local evidence scope; final verification supersedes their pending-run notes.
Design and selected decisions are unchanged. Independent review and closure are separate.
