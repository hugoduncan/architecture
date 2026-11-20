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
