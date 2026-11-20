# Plan

## Approach

1. Inventory the three parsers, shared invocation boundary, public process callers,
   test helpers, and maintained command guidance. Separate current instructions from
   frozen task evidence and historical entity-model descriptions.
2. Establish the required positional `decisions` boundary before repository admission.
   Keep existing operation parsers and execution responsibilities where possible.
   Preserve help, global-option ordering, and operation-level `--` handling.
3. Update current callers and tests together, including the viewer's six public reads.
   Preserve the result contract and all existing operation semantics.
4. Update help, maintained guides, and CLI orientation. Record the breaking syntax
   change and partial delivery of CLI-D3. Record enduring choices under Systura rules;
   do not change established decision meaning through an editorial edit.
5. Run focused command-process tests and relevant CLI/viewer regressions. Review the
   diff for unrelated changes and historical evidence rewrites. Record evidence and
   limitations against each acceptance criterion.

## Decisions

See [project decisions](project-decisions.md) and [task decisions](task-decisions.md).
This plan selects a bounded argument change, not a generic routing framework.
No code is implemented by creation of the task.

## Risks and controls

- Shared helpers can conceal missing protocol arguments: test raw public process
  invocations as well as migrated helpers.
- Early help handling can consume option-like IDs: retain explicit `--` tests.
- Repository errors can mask invalid protocol selection: test argument failures
  outside Git and against lock/journal barriers.
- Viewer requests can remain on old syntax: exercise the real process adapter.
- Broad textual replacement can rewrite history evidence: classify each caller or
  document before editing it.
- Safety tests may still exercise internal paths only: retain public-dispatch tests
  for lock ownership and publication, using the existing test budget.
