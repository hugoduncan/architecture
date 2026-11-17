# Design follow-ups

- [x] Compare the source head node's pin in the link-evidence agreement check.
  VIEW-R4 and VIEW-D2 require evidence to agree on the existing pin. The current
  "Pin: status entry vs requested basis revision" row is circular, because the
  basis read is requested with the status pin. The working-state status entry and
  the committed source definition can have different pins when the source is
  pending. Add a row that compares the status entry pin with the pin of the same
  edge key in the `node --state head` source read. Keep the resolve-result check
  as contract validation. Do not add reads or change scope.
- [x] Correct the traceability of project decision 8 (known-conflict files).
  VIEW-R6 requires known identity conflicts to block confirmation, not evidence.
  In this read-only viewer, the conflict is shown as an evidence error. State this
  in the rationale. Add the consequence that a matching conflict makes a whole
  `status` stream unavailable, as for `revision-unavailable` in decision 5, and
  relate it to VIEW-R4 ("blocks confirmation, not all exploration"). The design
  keeps the startup option; this only corrects the Systura handoff record.
- [x] Name the derived descriptions that the handoff must update.
  Acceptance item 12 names the README and Systura decisions only. These texts state
  the task-014 read subset and become stale: `ramora/systura-viewer.md`, the status
  text in `systura/systura-viewer/INDEX.md`, the "Implemented read boundary" and
  "Remaining decisions" sections of `systura/systura-viewer/INDEX/integration-boundary.md`
  (comparison layout and occurrence selection become decided), and `mementum/state.md`.
  Add them to the handoff so the derived descriptions match the authoritative model.
- [x] Define the filter behind each findings count, and the reach of list filters.
  The structural stream counts nodes, edges, reviewable edges, and incomplete items.
  Node, edge, and reviewable counts are not diagnostic categories, so "each count
  applies a category filter" has no defined result for them. For each count in both
  streams, state the filter it applies or state that it is not a control. Also
  state whether the entity, type, lifecycle, and search filters of the proposition
  list apply to findings. State whether search counts as a "current filter" for the
  "Hidden by current filters" relationship label.
- [x] Define the filter that a model-summary pending-state count applies.
  The summary counts pending state, but the facet filters are only entity, type,
  lifecycle, and search. Either add the pending filter to the facet filter set and
  its counts, or state that pending counts are not controls.
- [x] List the refresh regions and the reads that each state change issues.
  "Each region has its own generation counter" and "a failed read affects only its
  region" need a fixed list of regions. Example: list, detail node, detail status,
  structural findings, freshness findings, history, evidence. Also make the state
  change rule explicit. A full refresh includes open evidence reads, but "a state
  change does not affect history or evidence reads". State whether a state change
  reads evidence again, and whether it marks loaded history stale (task decision 5
  and the refresh rules mark history stale on every refresh).
- [x] Define the evidence reads when the status entry is absent, ambiguous, or failed.
  The basis read `resolve TGT@PIN` needs a pin, and the design takes the pin from
  the status entry. State which of the four evidence reads run when the status read
  fails, has no entry for the edge key, or has more than one. State whether the
  basis is then unavailable, and which agreement result shows.
- [x] Clarify the fixture states in acceptance item 4.
  "One fixture" must show unassessed, stale, and fresh freshness entries and also
  unavailable history. Unavailable history makes the whole `status --all` stream
  fail, so one repository state cannot show both in the freshness stream. State
  whether these are separate commits or states of one fixture, or which cases are
  checked through the detail `status ID` read.
- [x] Define how `--known-conflict FILE` paths resolve at startup.
  State the base for relative paths (current directory or `--root`). State whether
  a missing or unreadable file stops startup or passes to the CLI for its
  `invalid-conflict` error. The design says only that the service does not read or
  validate file contents.
- [x] Align the region intents with the supported entity/intent pairs.
  The evidence region defaults to `review`. It contains occurrences (basis list)
  and a freshness entry (edge facts), but Occurrence and Finding support only
  `list-item` and `detail`. Normal evidence display would therefore show the
  "Unsupported representation" fallback. Likewise, the retained-history list in
  the detail region resolves occurrences to `detail`, not `list-item`. Add the
  needed nested overrides to the region table, or extend the supported pairs, so
  that the fallback appears only for a real unsupported case.
- [x] Reconcile the neighborhood diagram source with the proposition identity fields.
  The diagram is built only from the `node` read. Its `incoming` and `outgoing`
  edges carry only source, kind, target, pin, and reviewable (checked against the
  CLI on 2026-11-17). Semantic presentation requires every proposition
  representation, including `overview`, to show ID, revision, lifecycle, and
  pending state. Either state that neighbor endpoints in the diagram are ID labels,
  not proposition representations, or name the source of their other fields.
- [x] Reconcile "same shared values in all representations" with fixed-state reads.
  Semantic presentation and acceptance item 7 require the same revision, lifecycle,
  and pending state in overview, list item, detail, and review. Invariant 6 fixes
  only ID and edge key. The review representation uses `node --state head`
  and the working status read. Detail uses the selected state. For a pending
  proposition in working state, detail and review show different revisions. State
  that shared values must match only within one observation (or one state), and
  write acceptance item 7 to match.
- [x] Replace "refine" in the decision 4 handoff rule with a Systura-valid relation.
  The completion handoff in `project-decisions.md` says "Decision 4 must refine, not
  silently rewrite, VIEW-D8". In the Systura protocol, Refines is a requirement-to-
  requirement relation only (`systura-protocol/relationships.md`). A decision cannot
  refine a decision. Decision 4 already lists "Depends on VIEW-D8" as a candidate
  link. State the handoff rule with that relation: record decision 4 as a new
  `systura-viewer` decision that depends on VIEW-D8 and supplies the defaults,
  overrides, precedence, and fallback that VIEW-D8 leaves open. Do not edit VIEW-D8
  silently. Do not change scope.
- [x] Define the count rule for overlapping categories in the list and summary.
  "The number hidden by each active filter and by search" has no rule for a
  proposition that more than one active filter hides. State whether each count is
  the number that the filter alone excludes (counts can overlap and their sum can
  exceed T − V), or a different attribution. Also define the model-summary
  pending-state counts. The graph gives `pending_states` as a list, so one
  proposition can have both `index` and `working`. State whether each count is the
  number of propositions whose list contains that value, and whether a
  "not pending" count shows. Acceptance item 2 needs exact expected numbers.
- [x] Define the commit that acceptance item 6 uses for "Evidence disagrees".
  "A commit between evidence reads shows 'Evidence disagrees'" is true only when
  the commit changes a compared value. VIEW-D2 says that a changed HEAD alone does
  not invalidate agreement, and the agreement check compares values only. State
  that the commit changes a compared value (for example, a material target revision
  committed after read 1 and before read 3), and that a commit that changes no
  compared value gives "Evidence reads agree on revisions and pin." State how the
  test places the commit between two reads of one evidence load.
- [x] Reconcile "one observation in one state" with the evidence endpoint fields.
  Semantic presentation says that revision, lifecycle, pending state, and pin "are
  values of one observation in one state". In the evidence region, an endpoint
  shows its revision from the `node --state head` read and its pending flags from
  the `status --state working` read ("Pending flags come from the working-tree
  status read"). Lifecycle is in both reads, and link evidence does not say which
  read supplies it. The two reads can differ, for example after an uncommitted
  retirement. Change the semantic-presentation rule so that each shared field
  keeps one named source observation, and allow the review representation to show
  fields from more than one observation with their states. Name the lifecycle
  source in link evidence. Keep acceptance item 7 aligned.
- [x] Correct "Four reads per evidence view" in project decision 1.
  Link evidence runs read 4 only when exactly one status entry exists and it has a
  pin. Decision 1 says that each evidence view uses four reads. Write "up to four
  reads" and state the condition for the basis read, so that the Systura handoff
  record matches the design.
- [x] Define how the viewer shows a structural error.
  The structural stream lists diagnostics with a count for each `severity`, and
  priority maps structural `error` to `high`. Acceptance item 4 needs "a structural
  error" as one finding case. But a successful `validate` read contains only
  `incomplete` diagnostics. A structural error (for example a malformed pin) makes
  the CLI fail the whole read with an `invalid-catalog` error envelope. That
  envelope has one `error` diagnostic. A working-tree error also makes every other
  read fail: `graph`, `node`, `status`, `history`, and `resolve` in both states
  (checked on the CLI 2026-11-17). State how the structural region shows a failed
  `validate` read. Say whether it lists the envelope diagnostic as a finding with an
  `error` count, or shows "Structural findings unavailable" with the CLI error
  (task-014 rule: error envelopes stay errors). State the expected display of the
  other regions in that case. Write acceptance item 4 to match. Do not add reads or
  change the CLI.
- [x] Align the evidence region statement with the edge facts.
  In `link-evidence.md`, the region states: "Committed definitions, revisions, and
  lifecycles are shown. Pending flags come from the working-tree status read." But
  the edge facts show "the status entry fields, as text". These include the working
  `source_revision`/`target_revision` and the working `source_lifecycle`/
  `target_lifecycle`. Displayed evidence also says "The edge facts show the
  working-state lifecycles of the status entry", and acceptance item 7 requires the
  working lifecycle in the edge facts. So the region statement is false for the edge
  facts, and VIEW-R4 requires provenance to be correct. Change the statement so that
  it limits "committed" to the endpoint and definition displays. Also state that
  the edge facts show working-state values from the status read. Keep acceptance
  item 7 aligned.
- [x] Record the catalog-error consequence in the project decisions for handoff.
  Read-boundary "Catalog errors" now states that one working-tree structural error
  (for example an uncommitted malformed pin) fails every read in every state, so
  all regions fail, the `head` selection included. The Systura handoff record does
  not say this. Decision 5 records only the freshness-stream consequence. Decision
  7 implies that `head` gives a committed view. Decision 8 says that `graph`,
  `node`, and `validate` stay available and that VIEW-R4 allows the failure because
  unavailable evidence "blocks confirmation, not all exploration". With a catalog
  error, all exploration stops. Add this as a consequence of decision 5 (and refer
  to it from decision 7): under current CLI behavior, a working-tree catalog error
  blocks all exploration, committed state included; the viewer shows explicit
  failures (VIEW-R12, VIEW-R18). State that this is a CLI limit, not a viewer
  choice, and relate it to VIEW-R4. Limit the decision 8 "stay available" sentence
  to the case without catalog errors. Do not change the CLI or scope.
  `project-decisions.md` is at 997 counted words: trim an equal amount, or split it
  by the ramora rule.
- [x] Define how acceptance item 4 makes history and evidence show a catalog error.
  Item 4 says that with an uncommitted malformed pin, "in both selected states",
  other regions, "history and evidence included, show their failed reads". The
  refresh rules do not say how these regions get a read in that case. With every
  read failing, graph, detail, and findings cannot supply a proposition or an
  "Inspect evidence" control, so history and evidence cannot open from a fresh
  start. A Refresh reads open evidence again, but it only marks loaded history
  stale and does not read it. A state change reads neither region. State the test
  sequence. Example: load a good state, select a proposition, open its evidence and
  load its history, add the malformed pin, then Refresh. Evidence then shows failed
  reads, with earlier content only as stale. History becomes stale and shows a
  failed read only after an explicit reload. Also state whether the history Load
  control and the "Inspect evidence" controls stay available while the detail node
  read has failed and shows only stale content. Say what "in both selected states"
  checks for the history and evidence regions, which a state change does not read.
- [x] Reconcile "Show no counts or partial list" with stale retention of findings.
  `exploration-and-findings.md` ("Failed stream read") says that a failed `validate`
  or `status --all` read shows "no counts or partial list", and acceptance item 4
  says the structural region shows "no counts". But read-boundary ("Catalog errors"
  and "Refresh rules"), link-evidence "Refresh", acceptance item 8, and the task-014
  failure rule keep an earlier good result after a failed read, with a stale label
  and the failure. After a good load and a failed Refresh, the two rules give
  different findings displays. State the one rule: the failed read supplies no
  counts or entries of its own; an earlier good result of that stream stays only
  with a stale label beside the error, or is removed. Write acceptance item 4 to
  match, including whether its fixture starts from a good load.
- [x] Define "earlier selection" in the failure retention rule for a state change.
  Read-boundary "Refresh rules" says: "A result for an earlier selection or edge
  key is not kept." The design also defines "State selection" as a concept, so
  "selection" can mean the selected state as well as the selected proposition or
  historical revision. The two readings give different displays after a state
  change whose reads fail. Example (acceptance item 4): after a good working load,
  a catalog error, and a switch to HEAD, the graph, detail, and findings regions
  either keep the working-state result as stale beside the `head` failure, or show
  only the failure. State which applies. Name the selections that the rule covers
  (proposition, historical revision, state). Write the HEAD step of acceptance
  item 4 to match. Also align acceptance item 8 ("Each region keeps its last good
  result only with a stale label after a failed read"): as written, it requires
  the earlier proposition's detail to stay stale after a failed read for a newly
  selected proposition, which the rule forbids. `read-boundary.md` is at 1000
  counted words: trim an equal amount.
- [x] Define how a findings category filter behaves across Refresh and state change.
  The facet filters have a rule: "If a selected value is absent after refresh, keep
  the filter and state that the value is not in the loaded graph." The findings
  category filters ("Summaries and filters" in `exploration-and-findings.md`) have
  no such rule. The structural stream has "one count for each `severity` value in
  the stream", so a new `validate` read can have no count for the active severity.
  Example: the filter is `incomplete`, and the user fixes the last incomplete pin,
  then refreshes. Either the filter stays with no matching count, or it clears.
  State whether an active category filter persists across Refresh and a state
  change, and what the stream list shows when its category is absent (VIEW-R12
  separates "no filter matches" from a valid empty result). Freshness statuses are
  a fixed set, so a zero count can stay. Add the case to acceptance item 4.
  `exploration-and-findings.md` is near the ramora 1000-word limit: trim an equal
  amount.
- [x] Limit the "selected state" rule for representations to the selected-state reads.
  `semantic-presentation.md` says: "The overview, list-item, and detail
  representations take these values [revision, lifecycle, pending state, pin] from
  one observation in the selected state." Other rules in the design use these
  intents with fixed-state reads:
  - Evidence region overrides: the source and current panes are `detail` from the
    `node --state head` reads. The basis pane (`detail`) and the basis list
    (`list-item`) come from the retained `resolve` read. The edge facts (`detail`)
    come from the `status --state working` read.
  - Detail region: the retained-history list (`list-item`) shows revision and
    lifecycle from the retained `history` read. The historical text comes from
    `resolve`.
  With working state selected, these representations do not use the selected
  state, so the rule is false for them. Change the rule so that each of these
  representations takes its values from one observation in the state of the read
  that supplies it (selected, `head`, `working`, or retained), and shows that state.
  Keep the review exception for values from more than one read. Keep acceptance
  item 7 ("in each selected state") limited to the selected-state regions.
- [x] State where a representation shows the state of its read.
  `semantic-presentation.md` ("Representation selection") says: "The
  representation shows that state." Acceptance item 7 says that "each fixed-state
  representation shows the state of its read", and it names list representations:
  the retained-history list and the basis occurrence list. But
  `state-filters-and-overview.md` says that "Every observation panel shows its
  state", which is one label for each region observation. Literally, the new rule
  puts a state label on every list item in the proposition list, the findings
  lists, and the history and basis lists. The two readings give different DOM and
  different test assertions. State whether one state label for each observation
  (region or nested part) is sufficient for the representations that it supplies,
  or whether each representation instance shows its own label. If labels are per
  observation, state where the label goes for a nested part that has a different
  state from its region. Examples: the edge facts (`working`) and the basis pane
  (`retained`) inside the evidence region, and the retained-history list inside the
  detail region (selected state). Write acceptance item 7 to match.
- [x] Define the values and the carrier element of the `data-state` hook.
  `priority-hooks-and-skill.md` lists `data-state` as a styling hook but gives
  no values. Two value sets in the design can use the name "state": the load
  frame (`loading`, `ready`, `stale`, `failed`, in "Vocabulary") and the read
  state (`working`, `head`, `retained`, in "Read-state label"). The vocabulary
  also has the review-step frame `inspect`, and no hook is named for it. The
  readings give different DOM and CSS. State which value set `data-state`
  carries, which element sets it (observation block, region, or part), and
  whether another hook (for example `data-frame`) carries the other set and the
  `inspect` step, or whether that set gets no hook. Do not use one hook for two
  value sets. Keep the visible text labels; the hooks are only styling inputs.
- [x] Remove the unused review-step frame `inspect`, or name what reads it.
  `vocabulary-and-regions.md` lists the frame "review step `inspect`", and the
  skill table in `priority-hooks-and-skill.md` counts "two frames". After the
  `data-state` resolution, no hook carries `inspect`, it has only one value, and
  no region sets it and no representation or priority rule reads it. So it is
  vocabulary with no use. This conflicts with the semantic-UI rules
  "small explicit vocabulary" and "grow incrementally from real use cases", and
  with the design's own rule for capability context ("with no write actions, it
  has no use. Add a context only when an actual workflow needs it"). Either remove
  the review-step frame and write "one frame" in the skill table (the write task can
  add review steps when it needs them), or name the region that sets `inspect` and
  the rule that reads it. Do not add a hook for it. Do not change scope.
- [x] Define the observation block of a part whose read does not run.
  The read-state label rule gives one observation block for each read, and the
  `data-state` rule gives each block "the frame of the latest read of that block".
  But link evidence has a case with no read: read 4 does not run when read 1 failed
  or gave no single entry, or the entry has no pin. Acceptance item 6 tests this
  case ("A failed evidence status read ... starts no basis read"). Item 7 requires a
  `retained` label at the start of the retained-basis part. On a first evidence
  open with no earlier basis content, no read has run for that part. So none of
  `loading`, `failed`, `stale`, or `ready` applies, and no reported state exists.
  The part still shows text such as "No pin. There is no retained basis to
  compare." State whether that part then has an observation block. If it has one,
  state its state label and its `data-state` value (or that it sets none). If it
  has none, state that item 7's `retained` label applies only when read 4 ran or
  earlier basis content is kept stale. Apply the same rule to a history part before
  its first Load. Also make item 7 refer to the `data-state` rule. "Load-state frame
  of its visible load status" can mean `stale` for a failed read with a kept stale
  result, but the rule gives `failed`.
- [x] Record the omitted review-step context in project decision 4 for handoff.
  VIEW-R9 lists the semantic contexts "available space, interaction mode,
  capabilities, loading state, and review step", and permits "only context needed
  by actual workflows". The ninth-round resolution removed the review-step frame
  (`vocabulary-and-regions.md`: "A review-step frame is not modeled"). Project
  decision 4 is the handoff record that "Addresses VIEW-R9". It records "Space is
  CSS only; no capability context until writes exist", but it does not record the
  review-step omission. So the Systura handoff does not trace this VIEW-R9 choice.
  In the chosen alternative of
  `project-decisions/4-resolve-representation-by-override-region-default-then-fallback.md`,
  state how the design handles each VIEW-R9 context: space by CSS only, interaction
  mode by native controls, load state as the only frame, and no capability or
  review-step context until the write task. Relate the omission to the VIEW-R9
  clause "Use only context needed by actual workflows". Do not change the design
  rule or scope.
- [x] Define the retained-basis text when read 4 does not run and a basis is kept.
  Link-evidence "Refresh" keeps an earlier basis stale when read 4 does not run.
  "Read-state label" gives the reason texts ("No pin. There is no retained basis to
  compare." and "Basis unavailable: no single status entry for this edge.") only
  for the case with no kept basis. It does not say whether the part also shows the
  reason text beside a kept stale basis. Example: after a good evidence load,
  an uncommitted edit removes the source pin, and the user refreshes. Read 1 gives
  an entry with no pin, and read 4 does not run. The basis part either shows the
  stale basis with no reason, or shows the stale basis and "No pin. There is no
  retained basis to compare.", which reads as false beside a shown basis. For a
  failed read, failure retention puts the stale label "beside the failure"; no rule
  gives the equivalent for a read that does not run. State which text shows with a
  kept stale basis in each no-read case (no pin; no single status entry; read 1
  failed), and adjust the wording if it shows beside a basis. Also state whether an
  earlier failed read 4 display counts as "an earlier result" that the part keeps
  (block `failed`), or whether the part then has no block. Add the Refresh case to
  acceptance item 6 or 7. Edit "Read-state label"; avoid growth in
  `link-evidence.md` (991 ramora words).
- [x] Define when a read has "started", and what a part shows while its read waits.
  "Read-state label" gives a part an observation block "only when its read has
  started for the latest change that loads the part". `data-state` `loading`
  means "the read is in progress". The change table lists each change's reads "in
  this order", and the service has "one serialized runner". The design does not
  say whether "started" means that the browser sent the request or that the
  service runner started the CLI process. It also does not say whether the browser
  waits for each response before it sends the next read, or sends all reads of a
  change together. The readings give different DOM and tests (acceptance item 7
  asserts where no `data-state` exists). Examples:
  - First evidence open: while read 1 runs, the source and current panes (reads 2
    and 3) either have `loading` blocks or have no block. With no block, they
    have no text defined, so they show blank. VIEW-R12 requires explicit loading
    states, not an unexplained blank view.
  - Refresh with evidence open and a good earlier basis: while reads 1–3 run, the
    basis block either keeps `ready` (its latest read 4) or shows `loading`, before
    it is known whether read 4 runs.
  Define "started" in one place ("Read-state label" or read-boundary "Execution and
  ordering"). State what a part shows from the change until its read starts, both
  with no earlier result and with a kept result. Keep the read 4 dependency: read 4
  cannot start before read 1 returns. Align acceptance item 7.
  `representation-selection.md` is at 987 ramora words: trim an equal amount.
- [x] Align the `stale` frame with a kept basis after a failed read 4.
  "Styling hooks" (`priority-hooks-and-skill.md`) says: "The value is the frame of
  the latest read of that block", and `stale` means "the read succeeded, but its
  result is marked stale". "Read-state label" (`representation-selection.md`)
  says that an earlier read 4 failure display is removed when read 4 does not run,
  and "A basis kept beside it stays as above", that is, with the frame `stale`.
  Example: a good evidence load (basis B), a Refresh where read 4 fails (frame
  `failed`, B stale beside the failure), then a Refresh after the source pin is
  removed (read 4 does not run). The latest read of the block is the failed read
  4, so "Styling hooks" gives `failed`. "Read-state label" gives `stale`, and no
  read succeeded since B. Change one rule so that both give the same frame, for
  example by stating the frame from the content that the block shows (a kept good
  result with no failure display gives `stale`). Add the case to acceptance item 7
  only if a test must assert it. `representation-selection.md` is at 987 ramora
  words: put any added text in `priority-hooks-and-skill.md` (405 `wc -w`).
- [x] Define the send order when a new change starts before an earlier change ends.
  Read-boundary "Execution and ordering" says that the browser sends the reads of
  one change one at a time, each after the previous one returns. It does not say
  what happens to the unsent reads of an earlier change when the user makes a new
  change, or how the reads of two changes are ordered. A Refresh can issue up to
  ten reads, so a user can select a proposition, change state, open evidence, or
  press Refresh again while it runs. Examples:
  - Refresh, then Select a proposition while the Refresh graph read runs. Either
    the Refresh still sends its detail node and detail status reads for the
    earlier proposition (their responses are then discarded by the generation
    counter), or it skips them. Either the new detail reads wait until the
    Refresh sequence ends, or they are sent at once and both sequences share the
    service runner. Task-014 `viewer/app.mjs` sends a selection read at once,
    while a refresh runs.
  - Refresh, then a state change. Either the Refresh still sends validate and
    status --all for the earlier state, or the state change replaces them.
  The readings give different read counts, different waiting times, and different
  “Waiting for earlier reads.” displays ("Read-state label" says "earlier reads"
  without saying whether they can belong to another change). State whether a new
  change cancels the unsent reads of an earlier change for the regions that it
  loads, and whether the sequences of different changes run one after the other or
  side by side. Keep the generation rule and the read 4 dependency. Align item 8
  ("Late responses do not replace newer state") if a test must show the order.
  `read-boundary.md` is at 998 ramora words: trim an equal amount, or put the rule
  in "Read-state label" (984) with the same constraint.
- [x] Align the historical-text read in "Retained history" with the read table.
  `design/exploration-and-findings/relationships-and-detail.md` ("Retained
  history") says that selecting a revision reads `resolve ID@N --content`. The
  read-boundary table ("Allowed CLI reads") gives `resolve --content -- ID@N`,
  and link-evidence read 4 uses the same form. The service "runs only these
  public reads". The eleventh-round trim removed "Each listed command accepts
  `--` before its positional argument", because "the table shows it", so the
  table is now the only statement of argument form, and the detail text gives a
  different one (flag after the positional, no `--`). Write the detail text as
  `resolve --content -- ID@N`, or as the short form `resolve ID@N` that the
  refresh-regions table uses, with a link to the read table. Word-neutral.
- [x] Assign read scheduling to the browser in "Ownership and invariants".
  `design.md` ("Ownership and invariants") gives the service "serialized
  execution" and gives the browser "only disposable state" (state selection,
  filters, selection, Back history, open evidence, occurrence choice). Task
  decision 8 and read-boundary "Execution and ordering" now give the browser a
  cross-change read queue: send order, one read at a time, dropping the unsent
  reads of older generations, and one generation counter for each region. The
  ownership statement, which is the design's component split, does not assign this
  responsibility. An implementer can then put the drop rule or the ordering in the
  service, which would need a new service behavior. Add read scheduling (the queue
  and the region generations) to the browser's responsibilities. Keep "serialized
  execution" with the service as the CLI-lock guarantee. Edit `design.md` only (896
  ramora words, room to add); refer to read-boundary, do not restate the rule.
- [x] Define what Close of the evidence region does to its queued and running reads.
  Link-evidence "Opening and identity" gives the region a Close control, but the
  read-boundary change table ("Reads for each change") does not list Close as a
  change. "Execution and ordering" drops unsent reads only for regions whose
  generation a change starts ("each region that it loads or removes"). So it is
  not stated whether Close removes the four evidence regions: whether it starts
  new evidence generations, whether the unsent evidence reads of an Inspect or a
  Refresh still go to the CLI, and whether their late responses are discarded.
  Example: the item 6 entry barrier holds read 1, and the user closes the region.
  One reading sends reads 2–4 later; the other drops them. Task decision 8 gives
  "exact read counts" as its reason, so the count must be defined. Recommended:
  Close is a change that removes the evidence regions (new generations, unsent
  evidence reads dropped, sent reads not withdrawn, late responses discarded).
  Reopening always reads again (Inspect evidence). If a test must show it, add
  the case to item 6 or 8. Task decision 8 is user-confirmed: extend its rule only
  by this case, without changing its choice. Word budget (ramora measure):
  read-boundary 1000 (trim an equal amount for a table row), link-evidence 992.
- [x] Align the waiting-part definition with the cross-change read queue.
  "Read-state label" (`design/semantic-presentation/representation-selection.md`)
  defines a waiting part as "a part that the latest change loads". The block rule
  in the same section uses "the latest change that loads the part", and
  read-boundary "Execution and ordering" keeps the queued reads of an earlier change
  when a later change does not load their regions. Example: Inspect evidence, then
  Select a proposition before read 1 is sent. The evidence reads stay queued, but
  the latest change (Select) does not load the evidence parts. So they are not
  waiting parts, and with no kept result they have no block. They then show no
  text, against "Never show an empty region without a reason" (same file) and task
  decision 8 ("a defined 'Waiting for earlier reads.' display"). Use the block
  rule's wording ("the latest change that loads the part") in the waiting-part
  definition. Word-neutral: representation-selection is at 996 ramora words.
  Check item 7 (`design/acceptance/evidence-and-presentation.md`) still agrees.
- [x] Define the reads of the initial open in the change table.
  Read-boundary "Reads for each change" lists every change that sends reads, and
  "Execution and ordering" queues reads only by that table. The table has no row
  for opening (or reloading) the viewer page. So the reads, their order, and the
  generations of the first load are not stated. Example: one reading sends only
  `graph` (task-014 behavior), and the findings regions then show no read until the
  first Refresh. The other sends the Refresh list (graph, validate, status --all).
  The waiting-part and no-block rules ("Read-state label") also depend on which
  parts the first change loads. Recommended: an "Open the viewer" row with the
  Refresh-control reads for the default state and no selection (graph, validate,
  status --all). Also say in the "Select a proposition" row that relationship,
  evidence endpoint, and Back controls are that change (task-014 Back "restores
  the prior selection"; the table does not name it). Read-boundary is at 998
  ramora words: trim an equal amount. Align acceptance item 4 or 8 if a test must
  show the first-load order.
- [x] Define selection of the proposition that is already selected.
  The read-boundary row "Select a proposition (any control, …)" now includes
  evidence endpoint and findings source/target controls. The evidence source
  endpoint is often the selected proposition: “Inspect evidence” from the detail of
  SRC does not change the selection (link-evidence "Opening and identity"), and its
  source endpoint control then selects SRC again. A list click on the selected item
  is the same case. The row says that "the earlier proposition's history list and
  historical text are removed", but here the earlier proposition is the same one.
  Not stated: (a) whether the change runs at all (detail node and status read
  again, new detail generations, unsent detail reads dropped); (b) whether a loaded
  history list and historical text for that same ID are removed, kept, or marked
  stale; (c) Back history (task-014 `select` in `viewer/app.mjs` pushes only when
  the ID differs, and still reads the node again). Recommended: the change runs
  (task-014 reads again), Back history is unchanged (task-014), and the history
  regions are removed only when the ID differs. Record the choice in task
  decisions. Read-boundary is at 998 ramora words: trim an equal amount, or put the
  rule in `design/exploration-and-findings/relationships-and-detail.md` and refer to
  it. Add the case to item 8 if a test must show it.
- [x] Define "Inspect evidence" while an evidence region is already open.
  Link-evidence "Opening and identity" says "One evidence region is open at a
  time", and the read-boundary row "Inspect evidence" lists reads 1–4 with no
  other effects. Not stated:
  (a) Same edge key (for example the user activates “Inspect evidence” again on
  that edge in detail or findings): whether this is a fresh open that clears the
  occurrence choice, or a re-read that keeps it by commit list, as link-evidence
  "Refresh" does. Project decision 2 requires an explicit choice. The two readings
  give a different basis pane and test (two same-revision occurrences, occurrence
  2 chosen, then Inspect again).
  (b) Different edge key: whether the region and the occurrence choice are
  replaced at once (the earlier results removed, as for Close), or the earlier
  content stays until the new reads return. Failure retention keeps no result for
  another edge key, but it covers failed reads only.
  Recommended: (b) replaces at once, as Close then Inspect; for (a) state the
  choice and its reason (compare task decision 9 for same-ID selection). Record it
  in task decisions. Word budget (ramora measure): link-evidence 994, read-boundary
  998; trim an equal amount, or refer from the change-table row.
- [x] Define where Close puts focus when the opening control no longer exists.
  Link-evidence "Opening and identity" says Close "returns focus to the control
  that opened it", and that endpoint controls in the region select a proposition in
  detail while the region stays open. After the user selects the target endpoint,
  detail shows another proposition, so a “Inspect evidence” control opened from the
  earlier detail is gone. A Refresh or state change can also re-render the
  findings list, or remove the edge from it, so a control opened from findings
  can be gone or replaced. A second Inspect on another edge (step above) also
  changes which control "opened it". Acceptance item 10 requires keyboard use
  with visible focus, so the Close target must be testable. State the fallback
  target (for example the matching “Inspect evidence” control for the same edge
  key, if one is shown, else the detail heading or the findings region), and
  whether "the control that opened it" means the latest Inspect. Add the case to
  item 10 if a test must show it. Task-014 sets focus only for Clear search
  (`viewer/app.mjs`).
- [x] Move the dated "Planning review — 2026-11-17" section out of plan.md.
  plan.md says: "Record dated evidence and unexpected CLI limits in
  implementation.md". Under the Munera split, plan.md holds approach, decisions,
  and risks, and implementation.md holds discoveries. All 17 earlier review rounds
  wrote their outcomes in implementation.md. But plan.md ends with a dated review
  log. That log claims "No blocking ambiguity or inconsistency found" before the
  plan-review session ran, and its "30 checked documents" check has no entry in
  implementation.md. A later reader can take it for a plan-review result. Remove
  the section from plan.md. If its link check is worth keeping, put one dated line
  in implementation.md ("Plan reviews"), such as "planner self-check: local links
  resolve". Do not change the approach, the slices, or the risks.
