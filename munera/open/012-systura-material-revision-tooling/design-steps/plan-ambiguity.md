## Plan ambiguity review — 2026-11-13

- [x] Specify an executable cross-process preview/apply contract and its complete
      captured-input manifest (plan: Frozen preview token; S4; R22/D28).
      `apply-pin --token TOK` and `apply-revision --token TOK` receive only a SHA-256
      digest, while previews retain no state: neither operation arguments nor prior
      input bytes can be recovered from that digest. Select and document how the
      caller supplies the operation/capture needed for recomputation without preview
      writes. Define exact canonical serialization and bind source/read/write bytes,
      relevant refs/allocations, staged catalog and conflict inputs, not just the
      listed target blob. Name round-trip and stale-input tests, including source-only
      edits and ref movement with unchanged HEAD/index. This must preserve the shared
      lock and journal boundary, not create a second publication authority.

- [x] Complete the authoring invocation and validation sequence (plan: command
      inventory; S1/S4; R22/D27/D28). `init-marker` requires a token "after preview"
      but has no specified preview invocation; the ordinary catalog rejects its
      unnumbered input. Specify the bounded new-definition preparation path and when
      complete proposed-catalog validation occurs, without admitting partial adoption
      as normal input. Define how callers explicitly affirm reconciliation and
      classify the exact pending source: the pin command currently carries only edge
      and target-number arguments although S4 requires affirmation. State how an
      already prepared pending revision is recognized so repeated preparation cannot
      accidentally allocate again. Freeze CLI examples and tests for these cases.

- [x] Define known-conflict identity, applicability and command coverage (plan:
      Frozen known-conflict input; R20/R22, D26/D29). The proposed source/kind/target
      tuple identifies an edge, not a conflicting ID/revision; revision preparation
      and exact historical resolution have no such edge. Specify how a caller reports
      a material identity conflict and which affected resolution, reporting, pin,
      allocation and lifecycle operations reject it. Define validation of conflict
      JSON, revision scope, and how inputs reach apply for rechecking. Include a
      non-edge revision conflict and a known-conflict resolution test; do not infer
      conflicts from prose or same-number byte differences.

- [x] Make numbered-adoption detection a lineage/DAG algorithm rather than an
      undefined earliest/after ordering (plan: Frozen adoption boundary; S2; D26).
      Specify ancestry handling for an unnumbered branch continuing after a sibling
      adopts numbering, merges of those branches, multiple adoption roots, and
      moved/archived IDs resolved through historical indexes. Define catalog-level
      checks that distinguish valid pre-numbering history from partial adoption,
      initial malformed numbering, and later corruption; a per-ID first valid
      marker alone leaves those cases undecided. Freeze named real-Git tests and
      expected results independent of commit timestamps or enumeration order.

- [x] Complete snapshot capture boundaries for both selected states (plan: Frozen
      snapshot capture; S6; R27/D32). Define the file/path-set capture and recheck,
      including indexes, newly appearing/unindexed or ignored canonical definitions,
      deletions and replacements; checking only previously enumerated file stats
      leaves additions unspecified. Explain how exact read bytes are tied to the
      capture when size/mtime are unchanged. For HEAD reads specify immutable captured
      commit use versus repeated symbolic HEAD lookup, and how HEAD-state pending
      metadata is captured coherently from index/worktree without mixing their graph
      content. Name race tests for HEAD movement, file-set changes and changed bytes.

- [x] Finish the promised command/JSON inventory for independent callers (plan:
      Frozen command inventory/JSON contracts; S2–S6; R24/D27/D32). Freeze root
      selection and argument placement, status/validate state selection, all six kind
      spellings and result keys for current/history/show, node adjacency/content,
      validation diagnostics, preview diffs/apply/recovery and maintenance commands.
      Define committed versus selected/pending revision fields, especially for new
      uncommitted IDs, and how history exposes exact pins/metadata without guessing
      content. Map actual entry points: today build/check belong to
      `systura_relationships.py`, while `systura_maintain.py` has change, retire,
      restore, reindex and recover; the plan's "keeps build-index/check/repair"
      does not specify their final invocations or preview-bound apply. Provide
      subprocess contract examples/tests, including structured usage failures.


Resolved in [plan contracts](../plan.md) and [P1](../steps.md); named tests remain
implementation obligations, not executed evidence. See implementation record.
