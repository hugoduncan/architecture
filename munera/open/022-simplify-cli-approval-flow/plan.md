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
   Public family and semantic-input checks pass. Legacy fixture and caller migration
   is complete, including line-ending, unsafe-mode, numeric, model/storage, and catalog
   checks. Shared saved-request helpers are removed. The bounded CLI and viewer-contract run now passes 331 tests; the viewer process
   suite passes 18 tests. Full browser discovery is not required for this CLI slice. Preserve capture
   and recovery validation. Do not restore compatibility transport for tests.
4. Align all write families with default preview and explicit `--apply`. Keep
   recovery explicit, semantic inputs required, and obsolete forms non-mutating.
   The revision-tooling authoring guide now describes direct inputs, optional preview,
   obsolete-syntax refusal, and execution-time safety. Navigation-maintenance now agrees
   with direct apply and preserves recovery guidance. Result-contract pages now describe
   token-free results, current inputs, and CLI-D2 coordination. The current-policy audit corrected CLI model navigation and viewer integration
   guidance. Authoring diagnostics now name current commands. Internal capture descriptors
   remain private; the result boundary supplies canonical public operation names. The family index now marks
   DCLI revision 2 as historical and directs current callers to the CLI guide. No
   Entities model revision or historical task document was changed.
5. Verify each command family and the shared safety boundaries. Internal recovery
   tests now cover public `recover --apply` rollback and later-edit refusal using a real
   maintenance proposal; direct-publication checks also cover HEAD, index, retained-ref, and conflict-file
   changes between capture and publication. A destination replaced by an external symlink
   after capture is also refused without target changes or a remaining journal.
   Pin rechecks also refuse a newly pending target or a source marker that now needs
   prepared-material classification, preserving the external changes.
   Public semantic-input usage tests now cover missing affirmation, classification,
   prepared-revision pairing, and materiality reasons without saved requests. They
   use the migrated commands in both preview and apply modes.
   Direct-publication tests also verify that competing public read and maintenance
   processes receive `writer-busy` during recheck and result handling, then can
   enter after lock release. Public-interface acceptance review is complete (acceptance-review.md). CLI regressions, bounded viewer read-contract/process checks, and model/index/link
   validation now pass. Help and obsolete-syntax alignment are verified. Evidence limits remain explicit
   in acceptance-review.md; no implementation follow-up remains.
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

## Test review follow-up verification

Public write-family tests use explicit commands and fixture-derived output bytes,
not production proposals. A synchronized child executes the real dispatcher and
pauses at recheck and post-write result construction to test lock contention.
Semantic rejection helpers check preview and apply preservation separately.
Internal capture tests remain separate. No production behavior changes are needed.

## Code review follow-up verification

Before journal creation, compare publication byte-map digests with the captured
proposal digests. Retain the existing capture recheck and no-op path. Real-repository
regressions cover altered before/after maps for write and no-op proposals; existing
publication and recovery tests remain in force. No new component or policy is needed.
