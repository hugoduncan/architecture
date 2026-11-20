# Plan

## Approach

1. Inventory entry parsers, operation dispatch, help handling, recovery admission,
   public and imported callers, test builders, viewer process arguments, and maintained
   instructions. Classify historical references before changing them. Capture the
   existing operation/result mapping and run a focused baseline.
2. Fix parser composition and in-process dispatch around one guarded invocation.
   Separate operation-parser registration and validation from public entry handling
   where needed. Preserve the recovery discriminator used by journal admission.
   Keep dependencies directed from the public router to capability handlers and
   shared services; avoid callbacks that re-enter public dispatch or import cycles.
3. Add `scripts/systura.py` with `decisions review|maintain|relationships` routing and
   level-specific help. Migrate the operation modules from independent executable
   interfaces to internal capabilities. Remove temporary compatibility paths before
   completion. Do not implement routing by launching the old tools.
4. Migrate fixtures, raw command calls, embedded process programs, dispatcher ownership
   tests, and the viewer adapter. Keep raw negative tests independent of helpers that
   automatically insert protocol/group arguments.
5. Record the enduring interface and routing-component choices. Replace and retire
   CLI-D4 under the protocol rules, preserve incoming references for explicit review,
   and retain CLI-D3/CLI-D2 meanings. Create a narrowly scoped current Entities model
   for unified invocation, with purpose, boundary, vocabulary, origin, and modeled
   responsibility/relationships. Use P3's selected UCLI identity and routing boundary;
   recheck active, archived, and retained catalogs before creation and report any new
   collision. Record source-baseline evidence and leave historical DCLI/SCLI unchanged.
6. Update maintained instructions and orientation. Audit old script names and direct
   module entry routes; classify internal names and retained evidence explicitly.
7. Run focused admission/routing, operation-family, lock/recovery, viewer, and isolation
   checks, followed by the relevant existing regressions. Record criterion-level
   evidence and limits. Review all staged and unstaged changes for unintended scope.

## Verification scope

Use real temporary Git repositories and real CLI processes. Retain direct Git traces
with positive controls for admission tests and real-dispatch ownership tests for
locking. Test all supported operation paths through existing suites, not only the
three example commands. Reuse publication and recovery tests; ensure their public
paths now enter the unified dispatcher. Verify recovery from existing-format journal
bytes rather than only journals produced after consolidation.

Run the filesystem-discovered non-viewer `test_systura_*.py` suites plus the viewer
contract suite. Run viewer process, preservation, and launcher suites separately;
launcher signal tests run in the foreground. Record exact modules, counts, exit
codes, failures, and exclusions rather than copying task 023's counts. A new browser
feature matrix is not required for unchanged viewer behavior.

## Risks and controls

- Dispatching through old `main` functions can double-lock or emit multiple results:
  dispatch operations under one shared owner and test raw processes.
- Group identifiers can overwrite operation destinations, especially `recover`:
  verify parsed routing and journal admission separately.
- Help can consume literal operands: test each depth and the first `--` boundary.
- Migrated helpers can conceal unsupported legacy routes: keep raw executable tests.
- Removing entry interfaces can break internal tests or viewer launchers: inventory
  imported callers as well as shell strings.
- New component modeling can expand into a complete runtime inventory: limit the model
  to unified invocation and its required responsibilities; preserve historical trials.

See [project decisions](project-decisions.md) and [task decisions](task-decisions.md).
No implementation or verification is complete at task creation.
