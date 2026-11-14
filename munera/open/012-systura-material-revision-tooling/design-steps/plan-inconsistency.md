## Plan inconsistency review — 2026-11-13

- [x] Align error exits with the selected requirements/decisions (plan: Frozen
      command inventory, conflict input and snapshot capture; S3/S4/S6).
      The plan assigns domain errors exit 1, including known conflicts and capture
      races, whereas R21/D27 require report errors to exit 2 and D32 requires
      invalid/missing graph inputs to exit 2; the read/maintenance protocols likewise
      specify error exit 2. Correct the plan and eventual subprocess assertions rather
      than silently changing these governing contracts. Outstanding valid reports
      must still exit 0, without approval implications.

- [x] Reconcile the frozen freshness schema/status enum with R21/D27 and the
      reporting protocol (plan: command inventory/status-edge JSON; S3).
      `retired-endpoint` is not a replacement freshness status: lifecycle is separate
      metadata, so retired endpoints can still be pending/unassessed/stale/fresh.
      Invalid/unavailable bases are edge-identifying errors, not ordinary successful
      status entries. Restore source revision, both lifecycle states and endpoint
      pending flags alongside target revision/pin; include relationship-freshness
      scope and separate dependency/Addresses entries. Test retired endpoints with
      each applicable freshness state and error precedence. This corrects a selected
      meaning, not merely the missing field inventory from the ambiguity review.

- [x] Restore material-revision resolution semantics alongside exact selection
      (plan: `show`/`history`, removal of old `resolve`; S2/S4; R20/R24, D27).
      The only revision-specific query currently promises one exact state or an
      ambiguity error. R20 requires resolution to all retained occurrences with
      provenance, metadata and optional content; legitimate multiple exact states
      sharing a number are not a failed resolution. Provide that operation and keep
      full-commit exact selection distinct, with historical index paths and ID/number
      validation. Command spelling may change, but removing SHA fallback must not
      remove numbered resolution. Test two same-number states as a successful
      occurrence result and explicit exact selection, not only ambiguity rejection.

- [x] Correct replacement-object handling in the history plan and S2 checklist.
      S2 directs shallow/grafted/replace objects to `history-unavailable`; R20 and
      the versioning protocol instead require ignoring replacement objects while
      rejecting synthetic replacement provenance and genuinely unavailable history.
      Disable replacement interpretation for Git reads and retain original reachable
      provenance; do not reject an otherwise valid repository just because a replace
      ref exists. Add a real-Git fixture with original history retained and a replace
      ref, plus rejection of a requested synthetic/mismatched occurrence. Preserve
      shallow/graft refusal. This is separate from adoption-boundary ordering.

- [x] Expand the S7 actual-repository smoke coverage to meet R25's explicit
      criterion. The checklist names only validate/status/find/graph, but R25 also
      requires current, numbered resolution and history against recorded revision-1
      history. Include those read operations (under the reconciled command names),
      record selected IDs/revisions/commits and complete outcomes on the same clean
      snapshot, and map them in the acceptance matrix. Fixture coverage alone cannot
      stand in for this required real-repository historical retrieval check; do not
      author pins or clear outstanding relationships to make it pass.

Resolved in [plan contracts](../plan.md) and [P1](../steps.md); named tests remain
implementation obligations, not executed evidence. See implementation record.
