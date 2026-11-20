# Task decisions

## T1 — Change CLI policy, not the protocol or adjacent workflows

- Subject: delivery boundary.
- Alternatives: change all approval mechanisms together; limit work to the CLI.
- Choice: cover the three Decisions CLI entry points and their governing model,
  tests, and maintained guidance. Leave viewer writes and workflow permissions alone.
- Rationale: task 021 established independent policy ownership; it did not authorize
  equivalent changes to every adopter.
- Consequences: no automatic staging/commit feature or new approval service.

## T2 — Use focused runtime and preservation evidence

- Subject: verification scope for a prototype write-interface change.
- Alternatives: documentation-only review; broad new acceptance framework; focused
  command integration coverage plus existing relevant regressions.
- Choice: cover each write family with real temporary repositories; concentrate
  failure tests on shared capture, publication, and recovery boundaries. Preserve
  direct evidence for unrelated bytes, Git index, HEAD, and retained history.
- Rationale: removing token transport must not remove semantic or execution safety.
- Consequences: document loss of cross-invocation binding as an intended behavior,
  not a regression to hide. Passing tests do not establish semantic approval.

## T3 — Retain viewer choices with explicit historical CLI notices

- Subject: documentation review of VIEW-D2 and VIEW-D3.
- Alternatives: change the viewer policy through replacement; clarify the historical
  external CLI basis while retaining the selected viewer obligations.
- Choice: add explicit historical applicability notices. The old CLI token references
  do not describe current transport; CLI-D2 and the current contract govern CLI use.
- Rationale: the review requests no change to viewer confirmation, expected-value
  binding, secret request tokens, or localhost defaults. This is a non-material
  external-basis clarification, not a new viewer choice or component.
- Consequences: retain revision 1, all outgoing relationships, and missing pins.
  Source-edit review leaves Addresses judgments unresolved, not approved; the
  notices supply no new satisfaction evidence. VIEW-D3's Related to VIEW-D1 delivery
  relationship is unchanged. Public-interface binding and write protection remain
  deferred work, not guarantees of direct apply.
