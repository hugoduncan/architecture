# Plan

1. Model reconciliation is complete through CLI-D2; retain the recorded review limits. CLI-R4/R11 are now materially revised to revision 2.
   Review the selected design against the protocol and current model. Record the
   CLI policy decision and explicit dispositions for CLI-R4/R11, CLI-D1, D14, and
   task-012 R22/R23/D27/D28. Use requirement revisions or decision replacement as
   applicable; preserve historical evidence and unresolved relationship reviews.
2. Use the reviewed [interface mapping](interface-plan.md) and
   [model dispositions](design-review.md). Inventory writer entry points, callers, help, saved-request handling, and tests.
   Specify the exact command/result mapping before code changes. Keep `systura/2`
   read envelopes unchanged; document changed write payloads and obsolete syntax.
3. Implement direct publication through the existing shared publication boundary.
   The internal `apply_proposal` boundary is implemented and tested with revision,
   pin, init, change, retire, restore, reindex, and relationship-build proposals.
   Relationship build now exposes its existing proposal construction for reuse.
   All three public dispatchers now use `systura_cli.proposal_result`; the saved
   request loader, adapter, token presentation, and schema module are removed.
   Public family and semantic-input checks pass. Next, migrate the remaining legacy
   fixtures and tests (revision, init-marker, pin, conflict, and lock suites migrated; relationship-build fixture and publication tests migrated; authoring and maintenance modules migrated), replacing transport-tampering assertions with direct-input
   or execution-capture checks. Do not restore compatibility transport for tests.
   This separates runtime migration from the larger fixture conversion; the full
   suite is not yet passing. Preserve capture and recovery validation.
4. Align all write families with default preview and explicit `--apply`. Keep
   recovery explicit, semantic inputs required, and obsolete forms non-mutating.
   Update maintained guidance and examples; preserve historical task documents.
5. Verify each command family and the shared safety boundaries. Internal recovery
   tests now cover public `recover --apply` rollback and later-edit refusal using a real
   maintenance proposal; direct-publication checks also cover HEAD, index, retained-ref, and conflict-file
   changes between capture and publication. A destination replaced by an external symlink
   after capture is also refused without target changes or a remaining journal.
   Pin rechecks also refuse a newly pending target or a source marker that now needs
   prepared-material classification, preserving the external changes.
   Public semantic-input usage tests now cover missing affirmation, classification,
   prepared-revision pairing, and materiality reasons without saved requests. They
   still use current preview command names; migrate those names with the parsers.
   Direct-publication tests also verify that competing public read and maintenance
   processes receive `writer-busy` during recheck and result handling, then can
   enter after lock release. Public-interface acceptance review remains open. Run relevant CLI
   regressions and a bounded viewer read-contract check. Validate model/index/link
   changes. Record exact commands, results, and evidence limits in implementation.md.
6. Review the diff against all acceptance criteria. Update current-state guidance
   only when behavior has changed. Leave closure and commits to applicable policy.

## Risks and controls

- Removing input binding by accident: explicitly remove only cross-invocation
  binding; test capture/publication races separately from edits after preview.
- Treating invocation as semantic approval: retain affirmation and classification
  inputs, pending-state rules, and explicit documentation of caller responsibility.
- Two publication modes surviving: reject old syntax and remove unused saved-preview
  paths rather than adding a bypass around existing gates.
- Model conflict: reconcile current obligations before claiming conformity; keep
  replacement identity and historical task allocation separate.
- Safety refactor expansion: reuse shared responsibilities and limit changes to
  this interaction. Do not introduce a service, framework, or new storage format.
