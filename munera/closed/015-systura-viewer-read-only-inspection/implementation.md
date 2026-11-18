# Implementation notes

## Design review

- 2026-11-17 architecture review added 3 new design steps.
  - `ramora/META.md` and `doc/architecture.md` do not exist in this repository.
    Architecture sources used: `AGENTS.md`, `systura.md`, the viewer product model
    (`systura/systura-viewer/`), `systura/systura/revision-tooling.md`, and
    `ramora/systura-viewer.md`.
  - The CLI docs show `status --all` without `--state`; the read boundary says
    the CLI was checked on 2026-11-17. Contract tests must confirm this.
  - The pin finding is classed as architectural because it concerns conformance to
    the VIEW-R4/VIEW-D2 agreement value set, not wording.
- 2026-11-17 ambiguity review added 6 new design steps.
- 2026-11-17 inconsistency review added 3 new design steps and extended the
  refresh-regions step to cover history staleness on a state change.
  - Checked against the CLI: `status --all --state head` works; `node` edges carry
    no endpoint revision, lifecycle, or pending fields; `validate` reports
    `node_count`, `edge_count`, `reviewable_count`, `incomplete_count`.

- 2026-11-17 second architecture review (after all 12 steps were resolved) added
  1 new design step.
  - The resolved design fits VIEW-R4/R6/R9/R12, VIEW-D2/D5–D10, and the semantic-UI
    skill. The agreement check omits repository/worktree, but VIEW-D6 binds one
    worktree per service, so the value cannot differ between reads.
  - Finding: the decision 4 handoff uses "refine", a Systura relation that only
    links requirements. Classified as architectural because it concerns conformance
    of the Systura handoff to the protocol, not wording.
  - All task files are under the ramora 1000-word split limit (counted words:
    project-decisions.md 968, exploration-and-findings.md 961).

- 2026-11-17 second ambiguity review added 2 new design steps.
  - Graph nodes carry `pending` (bool) and `pending_states` (list); checked on
    the CLI 2026-11-17. The current repository has no pending propositions.

- 2026-11-17 second inconsistency review added 2 new design steps.

- 2026-11-17 third architecture review (after all 17 steps were resolved): no
  architectural review feedback.
  - Checked the second-round changes against VIEW-D2/VIEW-R4/VIEW-R6, the
    semantic-UI skill, and `systura-protocol/relationships.md` and
    `definition-fields.md`. The agreement rows cover the VIEW-D2 review values.
    Lifecycle is not in that set, so not comparing it fits. All candidate links use
    valid relation and type pairs.
  - The acceptance item 6 seam fits testing-without-mocks: `cli_barrier` always
    continues into the real CLI. The helper sends only the PID, so read 3 must be
    found from its arguments (planning detail, not a design misfit).
  - `wc -w` gives more than 1000 for `exploration-and-findings.md` (1032) and
    `project-decisions.md` (1056), because table pipes and dashes count as words.
    The ramora measure recorded above (tokens with a letter or digit) gives under
    1000. Do not file this again unless real prose grows.
- 2026-11-17 third ambiguity review added 1 new design step (structural error display).
  - CLI facts: `CatalogError` is raised while the catalogs load, and
    `read_capture` loads both states for every read. So a structural error in the
    working tree fails all reads, `--state head` and `history` included. In a
    successful read, `validate` and `status` diagnostics are only
    `incomplete-pin`/`incomplete`. A duplicate edge key fails the catalog
    (`invalid-catalog`), so detail freshness cannot get two entries for one key.
- 2026-11-17 third inconsistency review added 1 new design step (evidence region statement).
- 2026-11-17 fourth architecture review (after the third-round steps were resolved)
  added 1 new design step (catalog-error consequence in project decisions).
  - The new design text fits VIEW-R4/R12/R19 and the task-014 failure rule. Showing
    the reported error-envelope state is faithful to the CLI; it is not a misfit.
  - Finding: the handoff record (decisions 5, 7, 8) does not state that a
    working-tree catalog error stops all exploration, `head` included. Decision 8
    claims the opposite for its case. Classified as architectural because it
    concerns the traceability of the Systura handoff to VIEW-R4, not wording.
- 2026-11-17 fourth ambiguity review added 1 new design step (catalog-error test
  sequence for history and evidence).
- 2026-11-17 fourth inconsistency review added 1 new design step (failed-stream
  display vs stale retention).
  - Acceptance item 12 section names match the headings in
    `integration-boundary.md` (checked).
- 2026-11-17 fifth architecture review (after the fourth-round steps were
  resolved): no architectural review feedback.
  - Checked the failure retention rule against VIEW-R12 and the task-014 rule, the
    catalog-error record (decisions 5, 7, 8) against VIEW-R4, and the ramora splits
    of `project-decisions.md` and `acceptance.md` (index plus section directory).
    Candidate links stay valid (Related to permits any types).
  - Recording the catalog-error limit under decision 5 was the fourth-round
    guidance; do not refile it as a traceability misfit.
- 2026-11-17 fifth ambiguity review added 1 new design step (retention after a
  state change).
  - The fourth-round resolution note meant "proposition or historical revision" by
    "earlier selection", but the design text does not say so.
- 2026-11-17 fifth inconsistency review added no new step; it extended the
  retention step to align acceptance item 8 with the earlier-selection rule.
  - Checked task decisions, semantic-presentation priority, and project decision 1
    against the fourth-round retention and catalog-error text: consistent.
- 2026-11-17 sixth architecture review (after the fifth-round step was resolved):
  no architectural review feedback.
  - Retention across a state change fits VIEW-R12 (stale labeling) and VIEW-R4
    (requested and reported state both shown). It does not conflict with project
    decision 7 ("cannot be shown side by side"): a stale result beside a failure is
    not a second view. It is task-014 failure policy, not a new handoff decision.
- 2026-11-17 sixth ambiguity review added 1 new design step (findings category
  filter across refresh).
- 2026-11-17 sixth inconsistency review added 1 new design step (selected-state
  rule vs fixed-state `detail`/`list-item` representations).
- 2026-11-17 seventh architecture review (after the sixth-round steps were
  resolved): no architectural review feedback.
  - The `retained` state label is CLI-reported: successful `history` and `resolve`
    envelopes carry `state: retained` (checked 2026-11-17), so the read-state rule
    shows the reported state (VIEW-R4). Category filters as browser state fit the
    ownership split. The exploration-and-findings split left no links to old anchors.
- 2026-11-17 seventh ambiguity review added 1 new design step (where a
  representation shows its read state).
- 2026-11-17 seventh inconsistency review: no inconsistency review feedback.
  - `node --state head` also carries `pending`/`pending_states` (checked
    2026-11-17). So the source and current panes (`detail`, head read) can show
    pending state beside the endpoint pending flags from the status entry. This is
    not a conflict: each value shows its read (invariant 2).

- 2026-11-17 eighth architecture review (after the seventh-round step was
  resolved): no architectural review feedback.
  - One visible state label for each read, with the other provenance in a
    disclosure, fits VIEW-R4 (task-014 already collapsed repository/HEAD/scope)
    and the semantic-UI "set high, act low" rule. Read state is provenance data,
    not a semantic frame, so the vocabulary does not grow.
  - The undefined `data-state` value set (read state or load frame) is an
    ambiguity, not an architectural misfit; left for the ambiguity turn.
  - No links point to the old `semantic-presentation.md` anchors after its split.

- 2026-11-17 eighth ambiguity review added 1 new design step (`data-state`
  values and carrier).
  - Task-014 `viewer/` sets no `data-*` hooks, so no current behavior decides
    the value set.

- 2026-11-17 eighth inconsistency review: no inconsistency review feedback.
  - Checked the read-state label rule against detail freshness ("provenance
    separately"), link-evidence endpoints (review exception), acceptance items 1
    and 7, project decision 4, and the task-014 provenance rule. No stale
    "observation panel" text remains.

## Guidance for addressing the design steps

- Principles: resolve each step without changing scope, adding CLI reads, or
  changing the CLI. Keep one source observation per displayed value. Show
  cross-read differences as comparisons and never pick a value. Make no verdict.
  Keep VIEW-D8 direct inputs (no context store).
- Edit the design file that owns the topic (`design/*.md`); edit `design.md` only
  for invariants and concepts. When a step changes a product choice, update the
  matching entry in `project-decisions.md`. Keep `acceptance.md` aligned.
- Related steps: resolve the evidence-read step (absent or failed status entry)
  together with the agreement-check pin step. Resolve the identity-fields step
  together with the neighborhood-diagram step (both concern which proposition
  fields each representation can show).
- The `validate` diagnostics have `severity` (for example `incomplete`) and `code`
  (for example `incomplete-pin`). Use these as candidate filter categories for the
  findings-count step. The count fields are model totals, not categories.
- Check claims against the real CLI: `python3 scripts/systura_review.py <cmd> ... --state head`
  run from the repository root (read-only; it can create the Git-metadata lock file).
- Handoff targets for the derived-description step: `ramora/systura-viewer.md`,
  `systura/systura-viewer/INDEX.md`,
  `systura/systura-viewer/INDEX/integration-boundary.md`, `mementum/state.md`,
  `viewer/README.md`.
- Task-014 rules that still apply: `munera/closed/014-systura-viewer-skeleton/design/`.

## Design step resolution

- 2026-11-17 all 12 design steps resolved; none was a `SCOPE_QUESTION:`.
  - Choices made (no scope change): pending-state summary counts are text, not a
    filter; structural severity counts are viewer-counted from listed diagnostics;
    a state change re-reads only selected-state regions (evidence and history keep
    results, not stale); selecting a proposition removes the earlier history results.
  - CLI facts used: `--known-conflict` paths resolve against the CLI's cwd
    (`systura_conflicts.absolute`); a missing file yields `invalid-conflict` per
    read; duplicate resolved paths yield a `usage` error. The task-014 service
    resolves `--root` against its cwd (`canonical_root`) and passes no conflict
    options yet (`ReadAdapter.read` in `scripts/systura_viewer_process.py`).
  - `validate.incomplete_count` is `len(diagnostics)` of the selected catalog, not a
    severity filter. `node`/`graph`/`validate` do not resolve identities, so a
    known conflict cannot fail them.
  - Status entries also carry a `comparison` field (for example `missing`); the
    design does not use it.
  - `project-decisions.md` is near the ramora 1000-word limit (~970 words).

## Guidance for the second-round design steps

- The earlier guidance principles still apply. Resolve each step in the file that
  owns the topic. Do not reopen the 12 resolved steps.
- Related steps: resolve the "one observation in one state" step with the
  "up to four reads" step. Both change `link-evidence.md`, `semantic-presentation.md`,
  project decision 1, and acceptance items 6–7. Keep invariant 2 (one source
  observation for each displayed field). Show a value from each read as a
  comparison or a labeled field, and never merge two reads into one value.
- Refines step: the protocol rule is in `systura-protocol/relationships.md`
  ("Refines requires requirement source and target"). VIEW-D8's Consequences
  paragraph (`systura/systura-viewer/decisions/VIEW-D8-use-direct-semantic-inputs-before-a-context-framework.md`)
  names the defaults, overrides, precedence, and fallback that decision 4 supplies.
- Count step: count from the one graph observation only. Node fields are `pending`
  (bool) and `pending_states` (list of `index`, `working`).
- Commit-between-reads step: the rule is in VIEW-D2 Consequences ("Unrelated commits
  or a changed HEAD alone do not invalidate revision-level agreement"). Tests use no
  mocks (`.psi/skills/testing-without-mocks/SKILL.md`). The task-014 seam is
  `ProcessRunner.run` (one serialized lock) under `ReadAdapter` in
  `scripts/systura_viewer_process.py`. `ReadAdapter.cli` is a fixed path to
  `scripts/systura_review.py`. Name the test method in acceptance; do not add a
  service route or option for it.
- `project-decisions.md` has 968 counted words. Keep edits word-neutral, or split
  it by the ramora rule if it goes above 1000 words.

## Second-round design step resolution

- 2026-11-17 all 5 second-round steps resolved; none was a `SCOPE_QUESTION:`.
  - Choices made (no scope change): each hidden count is what that filter or search
    alone excludes (counts overlap); summary counts cover the whole graph; pending
    counts are `index`, `working`, "Not pending" (empty `pending_states`). Evidence
    endpoint revision and lifecycle come from the head node read; working lifecycles
    show only in edge facts; lifecycles are not compared.
  - CLI facts used: status entries carry `source_lifecycle`/`target_lifecycle`
    (working record) and boolean `source_pending`/`target_pending`, not
    `pending_states`. Use the `pending_states` field only for graph nodes.
  - Commit-between-reads test: the task-014 helper `cli_barrier`
    (`tests/systura_viewer_barriers.py`) reports only the PID. To find read 3, the
    test must get its arguments, for example from `ps -o args= -p PID`, or by
    extending the helper to send argv. The read-boundary change table issues
    evidence reads in order 1–4; arguments still identify read 3 without a count.
  - Word counts (tokens with a letter or digit, the ramora measure):
    `exploration-and-findings.md` 999, `project-decisions.md` 997. Any addition
    needs an equal trim, or a split by the ramora rule.

## Guidance for the third-round design steps

- Principles: the earlier guidance still applies (no scope, CLI, or read changes;
  one source observation for each value; no verdict). Do not reopen the 17 resolved
  steps. Edit the file that owns the topic and keep `acceptance.md` aligned.
- Structural-error step:
  - Task-014 failure rule (`munera/closed/014-systura-viewer-skeleton/design/exploration-and-observations.md`,
    "Observations and failures"): show supplied diagnostics separately. Never turn
    a failure into an empty model. Keep data only with a stale label. Read-boundary
    "Contract validation" also keeps error envelopes as errors.
  - CLI sources: `CatalogError` and its `error` diagnostic are in
    `scripts/systura_catalog.py`. The envelope is `error_result` in
    `scripts/systura_cli.py`. The catalogs of both states load at
    `capture.read_capture` in `run`, `scripts/systura_review.py`. The viewer
    contract (`scripts/systura_viewer_contract.py`) already accepts severity
    `incomplete` or `error`.
  - Consequences to resolve: evidence and history regions fail too, although
    their states are fixed. A severity count from a successful read can only be
    `incomplete`. The `error` priority entry in `semantic-presentation.md` then
    applies only to a listed envelope diagnostic or a failed read. Acceptance item 4
    needs a separate fixture state for the structural error, as for unavailable
    history. To reproduce it, put an uncommitted malformed pin (`ID@x`) in a
    working-tree definition.
- Evidence-statement step: a status entry has working fields (`source_revision`,
  `target_revision`, lifecycles, pending flags) and committed fields
  (`source_committed_revision`, `target_committed_revision`), all from one
  working-state read. Word the statement for this mix. Do not call the edge facts
  "working only".
- Word budget (ramora measure): `exploration-and-findings.md` 999 and
  `link-evidence.md` near 1000. Trim an equal amount for each addition, or split
  the file by the ramora rule.

## Third-round design step resolution

- 2026-11-17 both third-round steps resolved; none was a `SCOPE_QUESTION:`.
  - Choice made (no scope change): a failed `validate` shows “Structural findings
    unavailable” with the envelope error and diagnostic; the envelope diagnostic is
    not a finding and gets no `error` count. Cross-region rule is in
    read-boundary “Catalog errors”.
  - CLI fact (checked 2026-11-17): an error envelope has scope `null` and state
    `error.detail.input_state` if supplied, else the requested state
    (`error_result`, `scripts/systura_cli.py`). A working-tree catalog error
    therefore reports `state: working` for `--state head`, `history`, and `resolve`.
    The task-014 validator (`scripts/systura_viewer_contract.py`, `validate`)
    accepts only `working` or `null` as failed state. The extended validator must
    accept the reported state on error envelopes, not raise `incompatible-output`.
  - Word budget held by trimming restated task-014 rules (pin labels, Refines,
    traversal) and the removed acceptance closing line (still in `design.md`).
    Ramora measure: acceptance 998, exploration-and-findings 995, read-boundary 973,
    link-evidence 981, project-decisions 997.

## Guidance for the fourth-round design steps

- Principles: the earlier guidance still applies (no scope, CLI, or read changes;
  one source observation for each value; no verdict). Do not reopen the 19
  resolved steps.
- Related steps: resolve the stale-retention step before the acceptance-item-4
  sequence step. Both edit acceptance item 4, and the retention rule decides what
  "Refresh after a good load" shows. State the retention rule once, in
  read-boundary "Catalog errors" or "Refresh rules". Make "Failed stream read" in
  `exploration-and-findings.md` refer to it; do not restate it.
- Retention authority favors keeping the stale result, not removing it:
  - VIEW-R12 (`systura/systura-viewer/requirements/VIEW-R12-make-loading-and-failure-states-explicit.md`):
    "Keep the last usable view only with explicit stale or snapshot labeling" and
    "Do not clear selections or findings in a way that presents a failed read as
    success".
  - Task-014 rule (`munera/closed/014-systura-viewer-skeleton/design/exploration-and-observations.md`,
    "Observations and failures"): retain only with a stale label and a retry action.
  So "no counts" can only mean "no counts from the failed read".
- Catalog-error consequence step: VIEW-R4
  (`systura/systura-viewer/requirements/VIEW-R4-identify-model-state-and-evidence-scope.md`)
  says unavailable evidence "blocks confirmation, not all exploration". VIEW-R18
  accepts "an explicit failure" after an external edit. Record the catalog-error
  limit as a CLI limit (the CLI loads both catalogs on every read), as decision 5
  does for `revision-unavailable`. Do not present it as a viewer choice.
- Word budgets (ramora measure) from the third-round note still apply:
  acceptance 998, exploration-and-findings 995, project-decisions 997. Trim an
  equal amount for each addition. Candidate trims: the decision 8 "stay available"
  sentence (rewrite, do not extend), and acceptance item 4 text that restates
  read-boundary.

## Fourth-round design step resolution

- 2026-11-17 all 3 fourth-round steps resolved; none was a `SCOPE_QUESTION:`.
  - Choices made (no scope change): the one failure retention rule is in
    read-boundary "Refresh rules"; other files refer to it. A result for an earlier
    selection (proposition or historical revision) or edge key is not kept stale.
    A basis read that does not run (read 1 failed or gave no single pinned entry)
    keeps earlier basis content stale. Controls in stale content stay available;
    each starts its own read.
  - Files split by the ramora rule: `project-decisions.md` is now an index with one
    file per decision in `project-decisions/` (numbers 1–8 unchanged; handoff text
    stays in the index). `design/acceptance.md` is now an index; items 1–12 keep
    their numbers in `design/acceptance/*.md` (item 4 is in
    `exploration-and-findings.md` there, not the design file of that name).
  - Ramora measure after edits: read-boundary 1000 (at the limit; any addition
    needs a trim or a split), exploration-and-findings 997, link-evidence 991.

## Guidance for the fifth-round design step

- Principles: the earlier guidance still applies (no scope, CLI, or read changes;
  one source observation for each value; no verdict). Do not reopen the 22 resolved
  steps. State the retention rule once, in read-boundary "Refresh rules"; other
  files refer to it.
- Files to edit: `design/read-boundary.md` ("Refresh rules"),
  `design/acceptance/exploration-and-findings.md` (item 4, "Switch to HEAD"
  sentence), `design/acceptance/failures-safety-and-handoff.md` (item 8).
- Authority for the state-change case:
  - VIEW-R12 (`systura/systura-viewer/requirements/VIEW-R12-make-loading-and-failure-states-explicit.md`)
    favors keeping the last usable view with explicit stale labeling.
  - VIEW-R4 is met either way if the stale result keeps its own state label
    (`working`) beside the failure. Under a catalog error, the `head` failure also
    reports state `working` (read-boundary "Catalog errors"), so name the selected
    state in the failure display to avoid two `working` labels with no `head` cue.
  - The fourth-round resolution meant proposition and historical revision only;
    keeping state out of "earlier selection" matches that intent.
- Item 8 fix: qualify "last good result" as the result for the same selection
  (and edge key), so it matches the rule.
- Word budget (ramora measure): `read-boundary.md` 1000. Trim an equal amount.
  Candidate trims: "A relative `--root` and the CLI's path resolution use this base
  too." (startup), or "The user's focus loads first." (reads for each change).

## Fifth-round design step resolution

- 2026-11-17 the fifth-round step resolved; it was not a `SCOPE_QUESTION:`.
  - Choice made (no scope change): failure retention matches on proposition,
    historical revision, and edge key only, not on state. After a state change, a
    failed region keeps the earlier-state result stale with its own state label.
    Every failure display shows the reported state beside the requested state
    (read-boundary "Contract validation"), so a catalog-error `head` failure
    reporting `working` still shows `head`.
  - Implementation consequence: the browser must keep the requested state with
    each region result and failure, not only the envelope state.
  - Trims in read-boundary (now 996, ramora measure): removed the relative
    `--root` sentence (still task-014 behavior, `canonical_root`), the "focus
    loads first" sentence (the change table gives the order), and two "checked
    on 2026-11-17" notes (facts recorded above in this file).

## Guidance for the sixth-round design steps

- Principles: the earlier guidance still applies (no scope, CLI, or read changes;
  one source observation for each value; no verdict). Do not reopen the 23
  resolved steps. The browser owns filters as disposable state (design.md
  "Ownership and invariants").
- Category-filter step:
  - Model the rule on the facet-filter rule ("Facet filters and counts" in
    `design/exploration-and-findings.md`). Edit "Summaries and filters" there.
  - A successful `validate` has only severity `incomplete`, so the severity count
    list can become empty. Freshness counts are a fixed set of four and can show 0.
  - Authority: VIEW-R12
    (`systura/systura-viewer/requirements/VIEW-R12-make-loading-and-failure-states-explicit.md`):
    "valid empty" and "no filter matches" need distinct explanations.
  - Add the case to acceptance item 4 (`design/acceptance/exploration-and-findings.md`).
  - Word budget (ramora measure): `exploration-and-findings.md` 997. Trim an
    equal amount, or split the file by the ramora rule.
- Selected-state step:
  - Edit "Representation selection" in `design/semantic-presentation.md` (710
    words, room to add) and item 7 in `design/acceptance/evidence-and-presentation.md`.
  - The state of each region's read is already listed in read-boundary
    "Refresh regions". Refer to that table; do not restate it.
  - Identity fields are defined only for Proposition and Relationship. Occurrence
    and Finding values (history list, basis, edge facts) still need one named source
    observation (invariant 2).
  - "Shows that state" must agree with read-boundary "Contract validation": a
    failure shows the reported state beside the requested state.

## Sixth-round design step resolution

- 2026-11-17 both sixth-round steps resolved; none was a `SCOPE_QUESTION:`.
  - Choices made (no scope change): an active category filter stays across Refresh
    and state change, whatever the result; an absent severity gets no count and the
    note “Severity S is not in this read”. “No items match this filter” shows only
    when the stream has items; an empty stream shows its valid empty text (new
    freshness text: “status reported no relationship freshness entries.”). Each
    overview/list-item/detail representation shows the state of the read that
    supplies it, per the read-boundary "Refresh regions" table.
  - `design/exploration-and-findings.md` split by the ramora rule into an index and
    `design/exploration-and-findings/` (`state-filters-and-overview.md`,
    `relationships-and-detail.md`, `findings.md`); section headings and anchors
    unchanged. Ramora measure: findings 513, semantic-presentation 799.
  - Implementation consequence: keep the category filter outside each stream's
    result, so a new read or a failure does not reset it.

## Guidance for the seventh-round design step

- Principles: the earlier guidance still applies (no scope, CLI, or read changes;
  one source observation for each value; no verdict). Do not reopen the 25
  resolved steps. State the rule once, in `design/semantic-presentation.md`
  ("Representation selection"). Other files refer to it.
- Files to align: `design/semantic-presentation.md`,
  `design/exploration-and-findings/state-filters-and-overview.md` ("State
  selection": "Every observation panel shows its state"), and item 7 in
  `design/acceptance/evidence-and-presentation.md`.
- Authority for a per-observation label: the task-014 rule
  (`munera/closed/014-systura-viewer-skeleton/design/exploration-and-observations.md`,
  "Observations and failures") shows repository, HEAD, state, scope, and
  load status "for each result", which is one provenance block for each read. The
  semantic-UI skill (`.psi/skills/semantic-ui/SKILL.md`, "set high, act low")
  also favors one label at the observation level. Do not put a state on each list item.
- Keep the review exception: endpoint values from more than one read keep a state
  for each value (`design/link-evidence.md`, "Displayed evidence").
- `data-state` is listed as a styling hook in semantic-presentation, but its
  values are not defined. If the resolution uses it, state whether it carries the
  read state or the load frame (`loading`/`ready`/`stale`/`failed`). Do not use
  one hook for both.
- Word budget (ramora measure): semantic-presentation 799,
  state-filters-and-overview 387, evidence-and-presentation 415. Each has room.

## Seventh-round design step resolution

- 2026-11-17 the seventh-round step resolved; it was not a `SCOPE_QUESTION:`.
  - Choice made (no scope change): one observation block for each read, at the
    start of the part that the read supplies; representations and list items show
    no state label of their own. Exceptions: review values from several reads, and
    detail freshness entries when their status block state differs from the
    detail node block (stale from an earlier state). Rule in
    `design/semantic-presentation/representation-selection.md` ("Read-state label").
  - `design/semantic-presentation.md` split by the ramora rule into an index and
    `design/semantic-presentation/` (`vocabulary-and-regions.md`,
    `representation-selection.md`, `priority-hooks-and-skill.md`); headings
    unchanged. Ramora measure: representation-selection 679.
  - Implementation consequence: task-014 `viewer/index.html` puts the whole graph
    observation (state included) in a collapsed `<details>`. The state must move
    out of the disclosure; the other provenance fields can stay in it.
  - `data-state` values are still undefined (read state or load frame). The
    resolution does not use the hook; the state label is visible text.

## Guidance for the eighth-round design step

- Principles: the earlier guidance still applies (no scope, CLI, or read changes;
  one source observation for each value; no verdict). Do not reopen the 26
  resolved steps. One hook carries one value set. Hooks are styling inputs only:
  visible text keeps all meaning (VIEW-R11, "not through color alone").
- Files to edit: `design/semantic-presentation/priority-hooks-and-skill.md`
  ("Styling hooks"; the skill table says "two frames"), and
  `design/semantic-presentation/vocabulary-and-regions.md` ("Vocabulary", if a
  hook name or value set is added). Refer to "Read-state label" in
  `representation-selection.md`; do not restate it. Add a hook check to item 7
  (`design/acceptance/evidence-and-presentation.md`) only if the hook carries
  meaning that tests must see.
- Authority: the semantic-UI skill (`.psi/skills/semantic-ui/SKILL.md`) lists
  `loading` and `workflow-step` as frames, so the load state and `inspect` are
  frames. The read state (`working`/`head`/`retained`) is provenance data, not a
  frame (eighth architecture review). The vocabulary must not grow
  (`¬inflate(vocabulary)`).
- Current code: task-014 `viewer/` (`render.mjs`, `presentation.mjs`,
  `viewer.css`) sets no `data-*` hooks. No current behavior constrains the choice.
- Word budget (ramora measure): priority-hooks-and-skill 222,
  vocabulary-and-regions 182. Both have room.

## Eighth-round design step resolution

- 2026-11-17 the eighth-round step resolved; it was not a `SCOPE_QUESTION:`.
  - Choice made: `data-state` carries only the load-state frame (`loading`,
    `failed`, `stale`, `ready`), set only on each observation block (a failure
    display in the block's place counts as the block). Read state and the
    `inspect` step get no hook; no hook name added, vocabulary unchanged. Rule in
    `design/semantic-presentation/priority-hooks-and-skill.md` ("Styling hooks");
    hook check added to acceptance item 7.
  - Implementation consequence: a failed read with a kept stale result gives
    `failed`, not `stale`; `stale` is only a good result marked stale and not read
    again (history after Refresh). Detail freshness entries carry no hook; only
    their status block does.
  - Ramora measure (wc -w): priority-hooks-and-skill 405,
    evidence-and-presentation 487.

- 2026-11-17 ninth architecture review (after the eighth-round step was
  resolved) added 1 new design step (unused `inspect` frame).
  - The `data-state` rule fits the semantic-UI skill: one hook, one value set,
    `loading` is a skill frame, and CSS reads no meaning.
  - Finding: `inspect` is now a frame with one value, no setter, no reader, and
    no hook (grep of the design gives only the vocabulary line and the "no hook"
    sentence). Classified as architectural because it is unused vocabulary
    against the semantic-UI and the design's own grow-from-use rule, not wording.
- 2026-11-17 ninth ambiguity review added 1 new design step (observation block
  when read 4 does not run).
  - A kept earlier basis after a read 4 that does not run already fits `stale`.
    Only the case with no earlier content has no defined block or frame.
- 2026-11-17 ninth inconsistency review: no inconsistency review feedback.
  - Checked the `data-state` frames against the read-boundary change table
    (Refresh marks history stale; a state change does not), failure retention,
    link-evidence refresh (a kept basis gives `stale`), and project decision 4.
    The two open steps (`inspect` frame, item 7 wording) already cover the gaps.

## Guidance for the ninth-round design steps

- Principles: the earlier guidance still applies (no scope, CLI, or read changes;
  one source observation for each value; no verdict). Do not reopen the 27
  resolved steps. One hook carries one value set; visible text keeps all meaning.
  Do not add a frame, hook, or state value only to fill the no-read case. A part
  with no read has no reported state to show (VIEW-R4: show only reported state).
- `inspect` step: edit "Vocabulary" in
  `design/semantic-presentation/vocabulary-and-regions.md`, the "two frames" row
  and the closing `inspect` sentence in "Styling hooks" in
  `priority-hooks-and-skill.md`. Authority: `.psi/skills/semantic-ui/SKILL.md`
  (`small_explicit_vocabulary`, `grow_incrementally_from(real_use_cases)`), and
  the capability-context sentence in the same "Vocabulary" section. Project
  decision 4 does not name frames, so it needs no change.
- No-read block step: the rule belongs in "Read-state label"
  (`design/semantic-presentation/representation-selection.md`) and "Styling
  hooks" (`priority-hooks-and-skill.md`); refer to them, do not restate. The
  no-read texts are in `design/link-evidence.md` ("Displayed evidence", Retained
  basis list). History before Load is in
  `design/exploration-and-findings/relationships-and-detail.md` ("Retained
  history"). Align item 7 in `design/acceptance/evidence-and-presentation.md`
  and check item 6 (failed status read, no basis read) against the result.
- A kept basis after read 4 does not run already gives `stale`; only the first
  open with no earlier content is undefined.
- Word budget (ramora measure, tokens with a letter or digit): `read-boundary.md`
  996 and `link-evidence.md` near 1000; avoid edits there. Room in
  representation-selection (`wc -w` 703), priority-hooks-and-skill (405),
  vocabulary-and-regions (216), evidence-and-presentation (487).

## Ninth-round design step resolution

- 2026-11-17 both ninth-round steps resolved; none was a `SCOPE_QUESTION:`.
  - Choices made (no scope change): the review-step frame is removed; the load
    state is the only frame. A part has an observation block only when its read
    has started or it keeps an earlier result; otherwise no block, no state label,
    no `data-state` (rule in "Read-state label"). A kept basis when read 4 does not
    run gives `stale`.
  - Implementation consequence: render the basis part and the history parts
    without a block element until their first read starts, so a test can assert
    that no `data-state` exists there. While read 1 runs on a first open, the basis
    part also has no block. Removing history on a new selection returns the
    history parts to no block.
  - Ramora measure (wc -w): representation-selection 870, evidence-and-presentation 565.

- 2026-11-17 tenth architecture review (after the ninth-round steps were
  resolved) added 1 new design step (review-step context in decision 4).
  - The no-block rule for a part with no read fits VIEW-R4 (show only reported
    state) and the semantic-UI skill. Removing the review-step frame fits VIEW-R9
    ("Use only context needed by actual workflows").
  - Finding: decision 4 records the omitted capability context but not the
    omitted review-step context, although VIEW-R9 lists both. Classified as
    architectural because it concerns the traceability of the Systura handoff to
    VIEW-R9, not wording. The ninth-round guidance said decision 4 needed no
    change because it names no frames; this review overrides that note, because
    VIEW-R9 names review step as a context.
  - Ramora measure (tokens with a letter or digit): read-boundary 996,
    link-evidence 991; all other task files are under 900.
- 2026-11-17 tenth ambiguity review added 1 new design step (retained-basis text
  beside a kept stale basis when read 4 does not run).
- 2026-11-17 tenth inconsistency review: no inconsistency review feedback.
  - Checked the ninth-round no-block rule and single-frame vocabulary against
    link-evidence (reads, retained-basis texts, Refresh), read-boundary (refresh
    regions, failure retention), state-filters-and-overview, acceptance items 6–8,
    and task/project decisions. The open steps (decision 4 contexts, kept-basis
    reason text) cover the remaining gaps.

## Guidance for the tenth-round design steps

- Principles: the earlier guidance still applies (no scope, CLI, or read changes;
  one source observation for each value; no verdict; no new frame, hook, or state
  value). Do not reopen the 29 resolved steps. Do not change the design rule that
  removed the review-step frame; only record it.
- Decision 4 step: edit only "Chosen alternative" (and, if needed, "Rationale") in
  `project-decisions/4-resolve-representation-by-override-region-default-then-fallback.md`
  (140 words, room to add). Authority:
  `systura/systura-viewer/requirements/VIEW-R9-adapt-representation-to-semantic-context.md`
  (context list and "Use only context needed by actual workflows"). The design
  sources are "Vocabulary" in
  `design/semantic-presentation/vocabulary-and-regions.md` (space by CSS,
  interaction mode by native controls, no capability or review-step context) and
  the skill table in `priority-hooks-and-skill.md`. The handoff text in
  `project-decisions.md` ("Completion handoff") needs no change.
- Kept-basis text step: put the rule in "Read-state label"
  (`design/semantic-presentation/representation-selection.md`, 870 `wc -w`) and
  refer to it. `design/link-evidence.md` is at 991 (ramora measure; 1038 `wc -w`):
  do not add text there. Change a reason text there only word-neutrally.
  - Related rules to stay consistent with: failure retention in
    `design/read-boundary.md` ("Refresh rules", stale label "beside the failure");
    the `stale` and `failed` frames in `priority-hooks-and-skill.md` ("Styling
    hooks"); link-evidence "Refresh" and "Retained basis" list.
  - Authority: VIEW-R12
    (`systura/systura-viewer/requirements/VIEW-R12-make-loading-and-failure-states-explicit.md`)
    requires explicit stale labeling and no failure shown as success. VIEW-R4
    shows only reported state. A reason text beside a kept basis must not claim
    that no basis is shown.
  - The status entry pin is visible in the edge facts, so the reason "No pin" can
    also be traced there.
  - Add the Refresh case to item 6 or 7 in
    `design/acceptance/evidence-and-presentation.md` (565 `wc -w`).

## Tenth-round design step resolution

- 2026-11-17 both tenth-round steps resolved; none was a `SCOPE_QUESTION:`.
  - Decision 4 now lists each VIEW-R9 context (space, interaction mode, loading
    state, capabilities, review step) in "Chosen alternative" and traces the
    omissions to "Use only context needed by actual workflows" in "Rationale".
  - Choice made (no scope change): with a kept basis when read 4 does not run, the
    first-open reason texts do not show. The block shows “Basis not read again:
    …” beside the stale label (no single status entry, read 1 failed included; or
    no pin). An earlier read 4 failure display is not a kept result and is removed.
    A part has a block only when its read started for the latest change that loads
    it, or it keeps an earlier good result. Rule in "Read-state label"; Refresh
    case added to item 7.
  - Implementation consequence: the basis part keeps its last good result apart
    from its last failure display, so a no-read Refresh can drop the failure and
    keep the basis. Removing a source pin also makes the pin agreement row
    disagree (status `null` vs head pin).
  - Ramora measure: representation-selection 987, link-evidence 992 (the
    link-evidence Refresh state-change sentence lost its read-boundary link to
    stay word-neutral). Any addition there needs an equal trim or a split.

- 2026-11-17 eleventh architecture review (after the tenth-round steps were
  resolved): no architectural review feedback.
  - Decision 4 now traces each VIEW-R9 context, and it matches "Vocabulary"
    (one load-state frame; no capability or review-step context). The kept-basis
    rule ("Basis not read again: …" beside the stale label; a read 4 failure
    display is not a kept result) fits VIEW-R12 (stale labeling, no failure shown
    as success) and VIEW-R4 (block only for a read that started or a kept result).
  - Ramora measure: representation-selection 987, link-evidence 992,
    read-boundary 996. All are under the limit, but the next addition to any of
    them needs a trim or a split.
- 2026-11-17 eleventh ambiguity review added 1 new design step (meaning of
  "started" and the display of a part whose read waits).
  - Task-014 requires announced loading status (VIEW-R12), so the no-block rule
    must not leave a waiting part blank.
- 2026-11-17 eleventh inconsistency review added 1 new design step (`stale`
  frame vs "latest read" after a removed read 4 failure display).
  - The link-evidence "Retained basis" texts without a kept-basis condition are
    not a conflict: link-evidence "Refresh" links to the kept-basis texts.
    Acceptance item 7 lacks "for the latest change"; the open "started" step
    already covers aligning item 7.

## Guidance for the eleventh-round design steps

- Principles: the earlier guidance still applies (no scope, CLI, or read changes;
  one source observation for each value; no verdict; no new frame, hook, or state
  value). Do not reopen the 31 resolved steps. State each rule once and refer to it.
  A waiting part must never be blank (VIEW-R12); a part shows a state label only
  for a read that exists (VIEW-R4).
- "Started" step, facts from task-014 code:
  - The browser cannot see when the CLI process starts. `ProcessRunner.run`
    (`scripts/systura_viewer_process.py`) waits on one `threading.Lock` under a
    `ThreadingHTTPServer` (`scripts/systura_viewer_http.py`). Requests sent
    together wait in the service. So only "the browser sent the request" is
    observable in the DOM and testable.
  - `viewer/app.mjs` sends reads one after another (`await readGraph()`, then
    `loadSelection`). It shows the wait as `role="status"` text ("Loading ID…",
    "Loading graph. Retained list is stale.") in `viewer/index.html`.
  - Read 4 waits for read 1 by data, not only by order. Only read 4 has a
    dependency; reads 2 and 3 do not.
  - Put the rule in read-boundary "Execution and ordering" (996 ramora words: trim
    an equal amount) or "Read-state label" (987: trim an equal amount). Align item 7
    (`design/acceptance/evidence-and-presentation.md`) and the "`loading`" line in
    "Styling hooks".
- `stale` frame step: edit "Styling hooks"
  (`design/semantic-presentation/priority-hooks-and-skill.md`, 405 `wc -w`). Keep
  "a failed read with a kept stale result gives `failed`" (eighth-round choice);
  only the case with the failure display removed changes. Resolve after the
  "started" step, because both edit the frame list.

## Eleventh-round design step resolution

- 2026-11-17 both eleventh-round steps resolved; none was a `SCOPE_QUESTION:`.
  - Choices made (no scope change): a read starts when the browser sends it; the
    browser sends the reads of one change one at a time in change-table order
    (read-boundary "Execution and ordering"), as task-014 `viewer/app.mjs` does.
    A waiting part shows “Waiting for earlier reads.”: with no kept result it has
    no block; with a kept result it keeps its block, stale label, frame `stale`.
    A `loading` block shows the requested state. A change that loads a part removes
    its earlier failure display (task-014 `refresh` clears `graph-failure`).
    `data-state` now follows what the block shows (first match: `loading`,
    `failed`, `stale`, `ready`), not "the latest read".
  - Implementation consequence: sequential sends keep the item 6 barrier test
    deterministic (reads 1 and 2 finish before read 3 waits). Item 7 now asserts
    the waiting display while the barrier holds read 1.
  - Trims (facts kept here): read-boundary dropped "`--` accepted before the
    positional argument" (the table shows it), "`node` supplies the `current`
    fields", and the 2026-11-17 CLI-check note. Ramora measure: read-boundary 998,
    representation-selection 984. Both need a trim or a split for any addition.

- 2026-11-17 twelfth architecture review (after the eleventh-round steps were
  resolved): no architectural review feedback.
  - Sequential browser sends ("a read starts when the browser sends it") fit the
    ownership split: the service still owns serialized execution, and the browser
    adds only send order (read 4 depends on read 1 by data). The content-based
    `data-state` and the “Waiting for earlier reads.” text add no frame, hook, or
    state value; they fit VIEW-R12 (readable loading text, kept view only with a
    stale label) and VIEW-R4 (no state label for a read that has not started).
    VIEW-R11 requires no spoken announcement, so no live-region rule is needed.
  - The trims dropped only references (task-014 failure rule, CLI limit, CLI-check
    date). The base clause in design.md keeps task-014 behavior, so no behavior
    or traceability to an authority is lost.
  - Ramora measure: read-boundary 998, representation-selection 984,
    link-evidence 992 (`wc -w` 1147, 1014, 1039). Any addition needs a trim or a split.
- 2026-11-17 twelfth ambiguity review added 1 new design step (send order of
  overlapping changes).
  - The eleventh-round "one at a time" rule covers one change only. Task-014
    `app.mjs` is no guide for overlap: it runs a selection read at once beside a
    refresh, with one generation counter per region.
- 2026-11-17 twelfth inconsistency review added 1 new design step (historical
  `resolve` argument form in "Retained history" vs the read table).
  - Checked the eleventh-round rules (sequential sends, waiting display,
    content-based `data-state`, failure display removal) against link-evidence
    "Reads" (read 4 after read 1), failure retention, item 6 barrier, item 7, and
    decisions 1 and 4, and task decision 5: consistent. Overlapping changes are
    already covered by the ambiguity step.

## Guidance for the twelfth-round design steps

- Principles: the earlier guidance still applies (no scope, CLI, or read changes;
  one source observation for each value; no verdict; no new frame, hook, or state
  value). Do not reopen the 33 resolved steps. State each rule once and refer to
  it. Keep the generation rule (late responses discarded per region) and the read
  4 dependency on read 1.
- Overlapping-changes step, facts from task-014 code:
  - `viewer/app.mjs`: `refresh()` awaits the graph read, then
    `loadSelection(selected)`. A list click or Back calls `loadSelection` at once,
    with no wait for a running refresh. Each of the two functions has its own
    generation counter (`graphGeneration`, `selectionGeneration`).
  - The service queues requests that are sent together:
    `scripts/systura_viewer_process.py` (`self._serial` lock) under
    `ThreadingHTTPServer` (`scripts/systura_viewer_http.py`). Reads sent side by
    side therefore do not contend for the CLI. The cost is only runner time
    spent on reads whose responses are discarded.
  - A sent read cannot be withdrawn from the service queue (there is no cancel
    route, and none may be added). So "cancel" can only mean that the browser
    does not send the unsent reads of a superseded change.
  - Put the rule in read-boundary "Execution and ordering" (998 ramora words:
    trim an equal amount) or "Read-state label"
    (`design/semantic-presentation/representation-selection.md`, 984). Align the
    "Waiting for earlier reads." meaning there. Item 8 is in
    `design/acceptance/failures-safety-and-handoff.md` (291 `wc -w`, room to add).
- Historical `resolve` step: edit only "Retained history" in
  `design/exploration-and-findings/relationships-and-detail.md` (311 `wc -w`).
  The authority is the read table in `design/read-boundary.md`; do not edit it.
- Ramora measure: count tokens that contain a letter or digit
  (`tr -s '[:space:]' '\n' < f | grep -c '[[:alnum:]]'`).

## Twelfth-round design step resolution

- 2026-11-17 both twelfth-round steps resolved; none was a `SCOPE_QUESTION:`.
  - Choices made (no scope change): one browser queue for the reads of all
    changes, sent one at a time (changes never run side by side). A change starts
    a new generation for each region that it loads or removes (Select removes the
    history regions, so it also discards a pending history read of the earlier
    proposition). It drops the unsent reads of older generations, then appends its
    own reads. Sent reads are not withdrawn (no cancel route); their responses are
    discarded by generation. History results from reads that have not returned at
    a Refresh also become stale.
  - Implementation consequence: this replaces task-014 `app.mjs` behavior, where
    `loadSelection` runs at once beside a running `refresh()`. A new detail
    selection now waits behind the remaining reads of a running Refresh. Item 8
    asserts the CLI read order with the entry barrier.
  - Trims (facts kept elsewhere or implied): read-boundary dropped the read list
    in "Catalog errors" (the table has it), "although their states are fixed",
    "Presentation decides how to show them" (commit lists), and "That read shows
    its own result" (stale-content controls). The catalog-loading cause stays.
  - Ramora measure: read-boundary 1000, representation-selection 996,
    link-evidence 992. Any addition needs a trim or a split.

## User confirmation of the queueing change

- 2026-11-17 the user confirmed the twelfth-round queueing choice: one browser
  queue for the reads of all changes. This replaces the task-014 `app.mjs`
  behavior, where `loadSelection` runs at once beside a running `refresh()`.
  Recorded as [task decision 8](task-decisions.md). The design files did not change.
  The `a18e73f` edits still need a design review.

- 2026-11-17 thirteenth architecture review (after the twelfth-round steps and
  task decision 8) added 1 new design step (read scheduling in the ownership split).
  - `ramora/META.md` and `doc/architecture.md` still do not exist; same sources as
    the first review.
  - The browser queue fits VIEW-D6/VIEW-D7 (service serialization stays; no cancel
    route or new option) and VIEW-R12. Slower detail response during a Refresh
    does not conflict with an authority: the integration boundary claims no
    latency target.
  - Finding: the queue and region generations are a browser responsibility that
    the design.md ownership statement does not list. Classified as architectural
    because it concerns the component split, not wording.
  - Not filed: the queue is a task decision, not a project decision. The user
    confirmed that classification (task decision 8).
  - For the ambiguity turn: Refresh does not start a history generation, so an
    unsent history read stays queued before the Refresh reads. It then reads the
    repository after the Refresh click, but the change table labels it stale.
- 2026-11-17 thirteenth ambiguity review added 1 new design step (evidence Close
  and the read queue).
  - Not filed: an unsent history read queued before a Refresh is not dropped
    (Refresh starts no history generation). It runs after the click but still
    gets the stale label ("also when their reads have not returned"). The text
    decides this case, and the label is conservative (VIEW-R12).
  - Not filed: a read 4 entry is queued with reads 1–3 and is skipped when its
    turn comes, because read 1 has returned by then. Item 8 order (graph, validate,
    status --all, new node, new status) follows from the drop rule.
- 2026-11-17 thirteenth inconsistency review added 1 new design step
  (waiting-part definition vs the cross-change queue).
  - Checked the twelfth-round edits against task decisions 5 and 8, item 8, the
    `stale` frame ("history after Refresh"), and failure retention: consistent.

## Guidance for the thirteenth-round design steps

- Principles: the earlier guidance still applies (no scope, CLI, or read changes;
  one source observation for each value; no verdict; no new frame, hook, or state
  value). Do not reopen the 35 resolved steps. Task decision 8 is user-confirmed:
  do not change its choice (one browser queue, drop unsent reads of older
  generations, no withdrawal). State each rule once and refer to it.
- Service stays as in task 014: serialized runner in
  `scripts/systura_viewer_process.py`, routes in `scripts/systura_viewer_http.py`.
  No route, option, or cancel behavior may be added, so the queue, the drop rule,
  and the generations are browser-only (`viewer/app.mjs` today has
  `graphGeneration` and `selectionGeneration`).
- Order: resolve the Close step first. It adds a change that removes regions, and
  the waiting-part wording must then cover it.
- Ownership step: edit only the ownership paragraph in `design.md` ("Ownership and
  invariants"). Link to read-boundary "Execution and ordering" and "Refresh
  regions"; do not restate the queue rule.
- Close step: Close is in `design/link-evidence.md` ("Opening and identity").
  Task 014 has no evidence region, so no current behavior decides it. Opening
  evidence for another edge key already is "Inspect evidence" (loads the evidence
  regions, so it starts new generations). If Close becomes a table row, put it in
  read-boundary "Reads for each change" with reads "—". Item 6 (barrier on read 1)
  is in `design/acceptance/evidence-and-presentation.md`; item 8 is in
  `design/acceptance/failures-safety-and-handoff.md` (room to add).
- Waiting-part step: the block rule wording is in the same "Read-state label"
  section. With Close resolved, a part removed by a change is neither waiting nor
  blocked; it shows nothing because the region is gone (not an empty region).
- Word budgets (ramora measure, `tr -s '[:space:]' '\n' < f | grep -c '[[:alnum:]]'`):
  read-boundary 1000, representation-selection 996, link-evidence 992, design.md
  896. Trim an equal amount for each addition in the first three, or split by the
  ramora rule.

- 2026-11-17 thirteenth-round design steps resolved (3/3; no `SCOPE_QUESTION:` items).
  - Ownership: design.md now gives the browser read scheduling (queue, send order,
    drop rule, region generations). The service has no queue or drop rule.
    `systura_viewer_process.py` serializes with a plain `threading.Lock`, which is
    not FIFO. So the design claims no service order; the browser sends one read at
    a time, and the order comes from that.
  - Close: new read-boundary row "Close evidence" (reads —). It removes the
    evidence regions and their results, so the existing generation and drop rules
    apply: unsent reads 2–4 are dropped, and a late read 1 response is discarded.
    Reopening is Inspect evidence (no kept stale content). Item 8 asserts it with
    the entry barrier. Task decision 8 text was not changed (the row only extends
    its rule).
  - Waiting part: now "a part whose read for the latest change that loads the part
    is queued". A dropped read is not queued, so a part removed by a later change
    is not waiting.
  - Trims: read-boundary dropped "with every state argument" (catalog errors; the
    next sentence covers head and retained), "or verdict" (invariant 3), and "keep
    their results and labels" (state-change row; implied). representation-selection
    merged two sentences.
  - Ramora measure: read-boundary 998, representation-selection 994,
    link-evidence 994, design.md 954.

- 2026-11-17 fourteenth architecture review (after the thirteenth-round steps were
  resolved): no architectural review feedback.
  - Browser read scheduling in the ownership paragraph fits VIEW-D7 (bounded
    subprocesses, no automatic retry; the queue only drops unsent reads) and
    VIEW-D6 (the service keeps serialization; no route, option, or cancel added).
    "Do not contend for the CLI lock" covers viewer reads only. External CLI
    operations can still give `writer-busy`, which item 8 covers.
  - The "Close evidence" row (reads —) adds no read or service behavior; it only
    applies the existing generation and drop rules.
  - Ramora measure: design.md 954, read-boundary 998, representation-selection 994,
    link-evidence 994.

- 2026-11-17 fourteenth ambiguity review added 1 new design step (reads of the
  initial open; Back as a selection change).
  - Task-014 opens with a graph read only (`refresh()` in `viewer/app.mjs`), so
    current behavior does not decide whether findings load on open.

- 2026-11-17 fourteenth inconsistency review: no inconsistency review feedback.
  - Checked the thirteenth-round edits (ownership paragraph, "Close evidence" row,
    waiting-part wording) against "Execution and ordering", failure retention,
    link-evidence "Opening and identity" and "Refresh", items 7–8, and task
    decisions 5 and 8: consistent. The item 8 Refresh order and Close case follow
    from the drop rule.

## Guidance for the fourteenth-round design step

- Principles: the earlier guidance still applies (no scope, CLI, or read changes;
  one source observation for each value; no verdict; no new frame, hook, or state
  value). Do not reopen the 38 resolved steps. Task decision 8 is user-confirmed;
  an open row only applies its queue, drop, and generation rules. State the rule
  once, in the read-boundary change table; other files refer to it.
- Task-014 facts (`viewer/app.mjs`): page open calls the same `refresh()` as the
  Refresh control (module-level `refresh();`), and that function reads only
  `graph`. The Back button pops the browser history and calls `loadSelection`, the
  same path as a list click. So with task 015 rules, Back is "Select a
  proposition" (it removes the earlier history regions). Task-014 Back rule:
  `munera/closed/014-systura-viewer-skeleton/design/exploration-and-observations.md`
  (traversal and Back request the endpoint by ID). That file also requires a
  distinct "initial loading" display (VIEW-R12).
- An open row has no selection and no evidence, so its read list is the Refresh
  list without the detail and evidence entries, in the default state ("Working
  tree", `state-filters-and-overview.md`). With no kept results, the parts on open
  follow the no-block and waiting rules in "Read-state label"
  (`design/semantic-presentation/representation-selection.md`, 994 ramora words).
- Word budget: `design/read-boundary.md` is 998 (ramora measure). Add the row with
  an equal trim, or split the file by the ramora rule. Possible trims: "Search
  stays a browser filter over the graph observation." (task-014 rule), and the
  ID clause "The service never interprets an ID beyond syntax."
- If a test must show the open order, add it to item 8
  (`design/acceptance/failures-safety-and-handoff.md`, which has room).

## Fourteenth-round design step resolution

- 2026-11-17 the fourteenth-round step resolved; it was not a `SCOPE_QUESTION:`.
  - Choice made (no scope change): new read-boundary row "Open or reload the viewer
    page": graph; validate; status --all, in the default state, no selection, no
    evidence. "Select a proposition" now covers any selecting control (list,
    relationship, evidence endpoint, Back; findings source/target controls too).
    Item 8 asserts the open order.
  - Implementation consequence: replaces task-014 open behavior (module-level
    `refresh()` reads only `graph`). With no selection, no evidence, and no
    history, the Refresh list gives the same three reads, so open can reuse the
    task-015 Refresh path. On open, the findings parts are waiting parts (no block, “Waiting for earlier
    reads.”) until their reads start. Detail keeps the task-014 “Select a
    proposition.” text with no block. Task-014 Back is disabled when its history is
    empty, so Back always selects a proposition.
  - Trims in read-boundary (facts kept elsewhere): the `find`/`current`/`--commit`
    exclusion (task decision 2; the allowlist rejects them), "Search stays a
    browser filter" (task-014 rule; facet filters), "never interprets an ID beyond
    syntax", and the serialized-runner sentence (now a link to design.md ownership).
    Ramora measure: read-boundary 998. Any addition needs a trim or a split.

- 2026-11-17 fifteenth architecture review (after the fourteenth-round step was
  resolved): no architectural review feedback.
  - The "Open or reload the viewer page" row fits the ownership split: reload
    discards browser-owned disposable state (task-014 Back history is an
    in-memory array in `viewer/app.mjs`, not URL state), and saved preferences are
    out of scope. Findings reads on open support VIEW-R1/R10 and add no service
    behavior. Back as "Select a proposition" fits VIEW-R2 (return to prior selection).
  - The trims lose no authority: the allowlist and task decision 2 exclude
    `find`/`current`/`--commit`; ownership gives model interpretation to the CLI.
- 2026-11-17 fifteenth ambiguity review added 1 new design step (selection of the
  already-selected proposition).
  - Made prominent by the fourteenth-round "any control" wording: the evidence
    source endpoint is usually the selected proposition.
  - Not filed: reload while reads are sent (the page and its queue go away; the
    service finishes a sent read, and no browser reads its response). Initial loading
    stays distinct: the graph part has a `loading` block with no kept result.
- 2026-11-17 fifteenth inconsistency review: no inconsistency review feedback.
  - Checked the open row and "any control" row against item 8 (open order; Refresh
    plus selection order follows from the drop rule), the default state, task
    decisions 2, 5, 6, and 8, link-evidence "Opening and identity", findings
    source/target controls, and the design.md ownership anchor: consistent. The
    same-ID selection gap is the open ambiguity step.

## Guidance for the fifteenth-round design step

- Principles: the earlier guidance still applies (no scope, CLI, or read changes;
  one source observation for each value; no verdict; no new frame, hook, or state
  value). Do not reopen the 39 resolved steps. Task decision 8 is user-confirmed;
  the same-ID case only applies its queue, drop, and generation rules. State the
  rule once and refer to it.
- Task-014 facts (`viewer/app.mjs`): `select(id)` pushes the earlier ID onto Back
  history only when it differs, then always calls `loadSelection(id)` (node read
  again). Back calls `loadSelection` directly and never pushes. Task-014 Back rule:
  `munera/closed/014-systura-viewer-skeleton/design/exploration-and-observations.md`.
- Consequences to check for each option:
  - Generations: "a change starts a new generation for each region that it loads
    or removes" (read-boundary "Refresh regions"). If a same-ID select keeps the
    history regions, it starts no history generation, so a queued history read for
    that ID stays queued. If it removes them, that read is dropped.
  - Analogy: Refresh reads detail again and marks history stale (change table).
    If same-ID select keeps history, state whether it is marked stale too.
  - Failure retention already keeps the detail result stale for the same ID.
- Where: the change-table row in `design/read-boundary.md` (998 ramora words: trim
  an equal amount) or "Retained history" in
  `design/exploration-and-findings/relationships-and-detail.md` (300). Record the
  choice in `task-decisions.md` (decision 6 boundary: task-014 behavior changes are
  explicit). Item 8 is in `design/acceptance/failures-safety-and-handoff.md` (391).
- Ramora measure: `tr -s '[:space:]' '\n' < f | grep -c '[[:alnum:]]'`.

## Fifteenth-round design step resolution

- 2026-11-17 the fifteenth-round step resolved; it was not a `SCOPE_QUESTION:`.
  - Choice made (no scope change; task decision 9): a same-ID selection runs the
    "Select a proposition" change (detail node and status again, new detail
    generations), adds no Back entry, and keeps the history list and historical
    text as they are (no generation, no stale label; a stale history stays stale).
    Rule in "Same-ID selection" (`relationships-and-detail.md`); the read-boundary
    row links to it word-neutrally. Item 8 asserts the list-click case.
  - Implementation consequence: task-014 `select` (`viewer/app.mjs`) and Back set
    `selected` before they call `loadSelection`, so compare the IDs before that
    assignment (as `select` does for its Back push), not in `loadSelection`. Back
    never gives a same-ID selection: the top of the Back stack always differs from
    the current ID.
  - Ramora measure: read-boundary 998, relationships-and-detail 426,
    failures-safety-and-handoff 433.

- 2026-11-17 sixteenth architecture review (after the fifteenth-round step was
  resolved): no architectural review feedback.
  - Same-ID selection (task decision 9) fits the ownership split: it changes only
    browser-owned scheduling and disposable state, with no new read, route, or
    service behavior. Keeping history fits the `retained` read state: history and
    historical text do not depend on the selected state or on a detail re-read, so
    each displayed value keeps its own source observation (invariant 2).
  - Checked "Back never gives a same-ID selection": task-014 pushes only a
    different ID, so adjacent Back entries differ and the top differs from the
    current ID (induction over push and pop).

- 2026-11-17 sixteenth ambiguity review added 2 new design steps (Inspect evidence
  while evidence is open; Close focus when the opening control is gone).
  - Both follow from the fourteenth/fifteenth-round lifecycle rules: the evidence
    region outlives the detail and findings that opened it, and the same-key case
    mirrors task decision 9 (same-ID selection).
  - Not filed: a different-ID selection removes history and drops its queued
    reads (the "loads or removes" generation rule covers it); Back is never same-ID.

- 2026-11-17 sixteenth inconsistency review: no inconsistency review feedback.
  - Checked the fifteenth-round edits (same-ID section, change-table row, task
    decision 9, item 8 list-click case) against the generation and failure
    retention rules, task decision 6, link-evidence "Opening and identity", and the
    exploration index: consistent. The open evidence-lifecycle gaps are the two
    sixteenth ambiguity steps.

## Guidance for the sixteenth-round design steps

- Principles: the earlier guidance still applies (no scope, CLI, or read changes;
  one source observation for each value; no verdict; no new frame, hook, or state
  value). Do not reopen the 40 resolved steps. Task decision 8 (queue, drop,
  generations) is user-confirmed: an Inspect-while-open rule only applies it. A
  new Inspect starts new generations for the four evidence regions, so unsent
  reads of the earlier Inspect or Refresh are dropped already; only content,
  occurrence choice, and focus need a rule. State each rule once and refer to it.
- Analogies to keep consistent: Close (change table: regions and results removed);
  link-evidence "Refresh" (occurrence choice kept by commit list unless the
  occurrence set changes); task decision 9 (same-ID selection keeps valid results).
  Project decision 2 forbids a default occurrence, not keeping a user's choice.
  Record the choices as task decision 10 (task-014 has no evidence, so decision 6
  is not involved), unless a choice changes project decision 2.
- Focus facts (task-014 `viewer/render.mjs`, `viewer/app.mjs`): detail and the list
  re-render with `replaceChildren`, so every re-render replaces control elements.
  Any "return to the control" rule must find the control again by identity (edge
  key and location), not keep an element reference. The detail heading is an `h2`
  with the ID (`render.mjs`); it is not focusable now (no `tabindex`). Task-014 sets
  focus only for Clear search.
- Where: "Opening and identity" in `design/link-evidence.md` (994 ramora words:
  trim an equal amount); the "Inspect evidence" row in `design/read-boundary.md`
  (998: link word-neutrally); item 10 in
  `design/acceptance/failures-safety-and-handoff.md` (433) and item 6 in
  `design/acceptance/evidence-and-presentation.md` (698) for test cases.

## Sixteenth-round design step resolution

- 2026-11-17 both sixteenth-round steps resolved; none was a `SCOPE_QUESTION:`.
  - Choices made (no scope change; task decision 10): Inspect of the open edge key
    reads the evidence again as a Refresh does (occurrence choice kept by commit
    list). Inspect of another edge key removes the earlier results and choice at
    once, as for Close. Close focus: the “Inspect evidence” control of the latest
    Inspect, found again by edge key and location (detail or freshness findings),
    first in document order; else the location itself.
  - `design/link-evidence.md` split by the ramora rule into an index (Purpose) and
    `design/link-evidence/` (`opening-and-refresh.md`, `reads-and-agreement.md`,
    `displayed-evidence.md`); section headings unchanged, links updated. "Read-state
    label" kept-basis rule no longer says "on a Refresh" (same-key Inspect also
    keeps a basis).
  - Implementation consequences: the focus fallback needs the detail region and
    the freshness findings stream to accept programmatic focus (`tabindex="-1"`);
    task-014 `index.html` sections have none. Store the opening control as (edge
    key, location), not an element: `render.mjs` re-renders with `replaceChildren`.
    An incoming reviewable edge in detail has its own “Inspect evidence” control,
    so focus after an endpoint selection usually finds a control.
  - Ramora measure: read-boundary 999, representation-selection 991, link-evidence
    files under 470. Any read-boundary addition needs a trim or a split.

- 2026-11-17 seventeenth architecture review (after the sixteenth-round steps were
  resolved): no architectural review feedback.
  - Task decision 10 fits the ownership split: open evidence, occurrence choice,
    and the opening control (edge key, location) are browser-owned disposable
    state; no read, route, or service behavior is added. Removing another edge's
    content at once keeps one source edge per region (invariants 2 and 6). Keeping
    the choice on a same-key Inspect matches link-evidence "Refresh" and project
    decision 2 (no default, not "no kept choice").
  - Close focus by (edge key, location) fits VIEW-R11 (keyboard, visible focus) and
    the `replaceChildren` re-render. "Detail or freshness findings" matches
    findings.md: only freshness entries have “Inspect evidence”.
  - Task decision 10 as a task decision (not a project decision) follows the
    task decisions 8–9 pattern; not filed.
- 2026-11-17 seventeenth ambiguity review: no ambiguity review feedback.
  - Checked task decision 10, "Inspect while open", and "Close and focus" against
    the change table, generation and failure retention rules, "Read-state label",
    and items 6 and 10.
  - Not filed: focus when “Inspect evidence” opens the region. The design sets no
    programmatic move, so focus stays on the control, as for every task-014
    control except Clear search. Item 10 passes either way.
  - Not filed: Close while the target detail read is pending. Rule 1 uses
    whatever the location shows at Close time ("rendered"), so the result is
    determined.
- 2026-11-17 seventeenth inconsistency review: no inconsistency review feedback.
  - All relative links and anchors in the task files resolve after the
    link-evidence split (checked by script).
  - Checked task decision 10 and "Inspect while open"/"Close and focus" against
    failure retention (no result for another edge key), the generation rule, the
    `stale` frame and kept-basis rule (a different-key Inspect keeps no basis),
    findings.md (only freshness entries have “Inspect evidence”), and items 6 and
    10: consistent.

## Seventeenth-round outcome

- 2026-11-17 all three seventeenth-round reviews gave no feedback, and no design step
  is open (42 resolved). The design is stable for `create-task-plan`.
- For the plan: the "Implementation consequence" bullets in each resolution
  section above list the task-014 code changes the design requires
  (`viewer/app.mjs`, `viewer/render.mjs`, `viewer/index.html`). Read them first.
- If a later review reopens the design: read-boundary is at 999 (ramora measure).
  Any addition there needs an equal trim or a split by the ramora rule.

## Plan reviews

- 2026-11-17 first plan ambiguity review: no ambiguity review feedback.
  - Checked plan.md and steps.md against design.md, the read boundary (read
    table, region table, change table, refresh rules), link evidence, same-ID
    selection, task decisions 8–10, acceptance items 1–12, and the task-014 code
    (`scripts/systura_viewer*.py`, `viewer/app.mjs`, `viewer/reads.mjs`,
    `tests/systura_viewer_barriers.py`).
  - Not filed: HTTP route paths and parameter names for the new reads. The design
    fixes only the CLI arguments; the plan fixes GET, the allowlist, and "ID or
    all, never both". Implementation picks names. Task-014 `parse_qs` allows at
    most 2 fields (`max_num_fields=2`); every new read needs 2 or fewer (for
    example node: id and state; resolve: id and revision).
  - Not filed: steps.md slice 1 has no commit item, but the header requires a
    commit for each slice, and slice 2 commits slice-1 evidence "if not already
    committed". Either order gives the same result.
  - For the inconsistency turn: plan.md ends with a "Planning review" log written
    by the planner. Its "30 checked documents" count is not evidence from this
    review.
  - Barrier fact: task-014 `cli_barrier` reports only the PID. Slice 1 must add
    the CLI arguments so that tests can identify read 3 (acceptance item 6).
- 2026-11-17 first plan inconsistency review added 1 new design step (move the
  plan.md "Planning review" log out of plan.md).
  - Not filed: slice 5 says it exercises the acceptance item 4 catalog failures,
    but the item 4 sequence needs history loaded (slice 6) and evidence open
    (slice 7). Slice 8 ("retained-result failures per region, including
    catalog-state mismatch") completes it. Run the full item 4 sequence in slice 8.
  - Checked: the plan follows the read, region, and change tables, task decisions
    2 and 4–10, acceptance items 1–12, the handoff rule in project-decisions.md, and
    the integration-boundary section names. All local links in the 32 task files
    resolve (checked by script).

## Guidance for the first plan-review design step

- Scope: delete only the "## Planning review — 2026-11-17" section at the end
  of plan.md (added in commit 69bac9d). Keep the final "Risks and limits"
  paragraph ("No unresolved design ambiguity blocks execution. …"): it states
  a risk and is not a review log. Do not edit steps.md, the design files, or the
  decision files. Do not reopen the 42 resolved design steps.
- The link claim is already checked: the first plan inconsistency review entry
  above records that all local links resolve. Do not add a second line for it.
- Rule source for the split: the Munera `task_dir`/`temporal_split` rules in the
  project prompt (AGENTS.md context). Plan.md changes only when the approach
  changes.

## First plan-review design step resolution

- 2026-11-17 the step resolved; it was not a `SCOPE_QUESTION:`. Removed only the
  "Planning review — 2026-11-17" section from plan.md. The approach, slices, risks,
  and the closing "Risks and limits" paragraph did not change; steps.md did not
  change. No second link-check line was added (the first plan inconsistency review
  entry records it). No file linked to the removed section.
  - Rule for later passes: plan.md holds only approach, decisions, and risks.
    Write review outcomes and dated evidence here, under "Plan reviews".

- 2026-11-17 second plan ambiguity review: no ambiguity review feedback.
  - Checked plan.md and steps.md (after the planning-log removal in `ce7c53d`)
    against the read, region, and change tables, link-evidence reads and
    agreement, findings, relationships and detail, "Read-state label", acceptance
    items 1–12, project-decisions.md handoff, and task-014 code/tests.
  - Not filed: slice 4 "one-step navigation" is the task-014 single-step
    traversal of the relationship lists (item 3); the neighborhood diagram stays
    non-interactive.
  - Facts: the plan's two suite commands match `viewer/README.md` and cover every
    `tests/test_systura*.py` CLI and viewer module. Task-014 `/api/graph` accepts
    no query fields and `/api/node` only `id`, so slice 2 widens these route
    checks for an optional `state` (absent means working).
- 2026-11-17 second plan inconsistency review: no inconsistency review feedback.
  - Checked plan.md and steps.md against task decisions 2 and 5–10, "Task
    completion", the project-decisions handoff, the change table, and acceptance
    items 6–12. The steps' "disconnection" failure comes from the task-014 base
    (design.md, failure rule); it is not a new case.
  - Not filed: plan.md says that Close "removes evidence generations". The rule is
    read-boundary "Refresh regions": a change that removes a region starts a new
    generation for it. Do not delete or reset the counters, or a late read 1
    response can match again (item 8 Close case).
  - Not filed: implementation.md and design-steps.md are above the ramora 1000-word
    limit. They are append-only logs; plan.md 925, steps.md 951 (ramora measure).

## Second plan-review outcome

- 2026-11-17 both second plan reviews gave no feedback; no design step is open
  (43 resolved). The plan is ready for `implement-task`, slice 1.
- If a later review adds a design step: the plan follows the design and must not
  restate it. Keep plan.md for approach, decisions, and risks only; it changes
  only when the approach changes. Do not edit steps.md for a design-only fix.

## Slice 1 — baseline and entry barrier (2026-11-17)

- Baseline: `python3 -m unittest discover -s tests -p 'test_systura*.py'`
  passed 335 tests (363.842 s); `node --test viewer/tests/*.test.mjs`
  passed 11 tests. Versions: Python 3.14.6, Node v26.12.0, Git 2.56.0.
- `cli_barrier(..., report_arguments=True)` preserves the PID first line and
  adds a JSON argv second line before release. Existing callers keep the PID-only
  protocol. No production route or option changed.
- A real graph/node release test exposed a latent harness fault: `runpy.run_path`
  did not put the CLI scripts directory on `sys.path`. The barrier now adds that
  directory before executing the bundled CLI. Tests verify exact canonical-root
  arguments, release, successful CLI output, child reaping, and unchanged repository.
- Focused verification: `python3 -m unittest tests.test_systura_viewer_process`
  passed 14 tests (7.814 s), including timeout and shutdown cleanup.
- Next: finish the two slice-1 fixture items before the service boundary changes.
  Design and plan remain unchanged; this pass completes only the baseline and
  barrier part of slice 1.

## Slice 1 — exploration fixtures (2026-11-17)

- Added reusable `exploration_model` and `stage_exploration_changes` in
  `tests/systura_viewer_fixtures.py`. They cover overlapping facets, isolation,
  retirement, parallel relationship kinds, a dependency cycle, index-only and
  dual-pending changes, and a new proposition without a committed reference.
- Real graph/node tests verify both states and preserve repository bytes, index,
  and HEAD. HEAD content still reports index/working pending states; do not assume
  that selecting HEAD clears pending indicators. Literal node reads need `--content`.
- Verification: `python3 -m unittest tests.test_systura_viewer_fixtures
  tests.test_systura_viewer_contract` passed 9 tests (2.886 s).
- Design and plan remain unchanged. Next: the remaining slice-1 freshness/history
  fixture transitions, before extending the service boundary.

## Slice 1 — freshness fixtures (2026-11-17)

- Added `freshness_model` and `stage_freshness_changes` for one successful
  status observation with fresh, stale, unassessed, and pending entries. The
  A ← B ← C chain verifies direct-only staleness; Refines has no freshness entry.
- Real CLI tests cover unavailable pinned history as a whole-stream failure and
  malformed working pins blocking HEAD and retained reads with reported state
  `working`. Reads preserve repository bytes and index; successful reads also
  preserve HEAD.
- Verification: `python3 -m unittest tests.test_systura_viewer_fixtures
  tests.test_systura_status tests.test_systura_viewer_contract` passed 29 tests
  (14.885 s). No mocks or production changes. Design and plan remain unchanged.
- Next: finish known-conflict, same-revision occurrence, and large-number fixtures
  before slice 2. Split the original checklist item to show completed coverage.

## Slice 1 — retained occurrences and conflicts (2026-11-17)

- Added reusable retained-history and external known-conflict fixtures. Two exact
  states share revision 9007199254740993; one state has two commits. The fixture
  also supplies pre-numbering history for later browser tests.
- Real CLI checks preserve exact revision/pin integers, literal content, complete
  commit groups, repository bytes, index, HEAD, and external conflict input.
  Known conflicts block history, resolve, and both status forms as whole reads;
  graph, node, and validate still succeed with valid conflict input.
- Verification: `python3 -m unittest tests.test_systura_viewer_fixtures
  tests.test_systura_viewer_contract tests.test_systura_conflicts` passed 28 tests
  (15.949 s). No mocks, production changes, or new dependencies.
- Slice 1 is complete. Next: slice 2 service contracts. Node committed fields are
  inside `node`, not at envelope level. Design and plan need no change.

## Slice 2 — retained read contracts (2026-11-17)

- Contract validation now accepts history and content-bearing resolve results.
  It checks occurrence identity, revision, metadata, outgoing ownership, exact
  availability type, and nonempty full commit lists before integer conversion.
- `validate`/`decode` accept `state` (default working) and `number` (resolve
  revision). Successful retained reads require `retained`; HEAD model reads
  require the requested state. Errors require null scope and preserve a supplied
  `error.detail.input_state`, including working catalog errors for retained/HEAD.
- Real CLI tests cover repeated same-revision occurrences, literal content,
  large integers, required fields, malformed occurrences, and repository
  preservation. Test roots must be canonical (`Path.resolve()` on macOS).
- Verification: `python3 -m unittest tests.test_systura_viewer_contract
  tests.test_systura_viewer_process tests.test_systura_viewer_fixtures` passed
  32 tests (16.253 s); `git diff --check` passed.
- Next: validate/status contracts, then adapter parameters, startup conflict
  options, and HTTP routes. The adapter still exposes only working graph/node;
  no new operation is reachable through HTTP yet. No CLI or dependency changes.
  Design and plan remain unchanged; the checklist splits this completed part.

## Slice 2 — findings read contracts (2026-11-17)

- Added validate counts and both status forms to contract validation. Status uses
  scope `relationship-freshness`; `ident=None` selects the all-entries contract.
  Each group checks relationship kind and, for one ID, source ownership.
  Status/reason values remain CLI observations, not viewer-derived judgments.
- Real CLI tests cover both states, all four statuses, counts, exact large
  revisions, malformed fields, mismatched identity/scope, and working catalog
  errors for requested HEAD reads. Error envelopes reject findings/count data.
- CLI validate defaults to HEAD, unlike the viewer's working default. Tests must
  pass `--state working` explicitly when checking the default viewer contract.
- Verification: `python3 -m unittest tests.test_systura_viewer_contract
  tests.test_systura_viewer_fixtures tests.test_systura_viewer_process
  tests.test_systura_status` passed 54 tests (32.644 s); `git diff --check` passed.
- Next: extend adapter parameters and startup conflict options, then HTTP routes.
  New reads are not yet reachable through the service. No CLI or dependency
  changes. Design and plan remain unchanged.

## Slice 2 — adapter read allowlist (2026-11-17)

- ReadAdapter now supports the fixed six-operation read table. Model reads default
  to working; retained reads reject state. Status requires either an ID or
  `all_entries=True`. Resolve takes a separate decimal-string `number` (1–100
  digits, positive, no leading zero), then checks the returned integer revision.
- Unsupported options, writes, invalid IDs, states, and revisions fail before
  process admission. Tests use a closed real runner to verify this boundary;
  valid reads still use the bundled CLI, argument arrays, and literal IDs.
- Verification: process and contract modules passed 32 tests (21.931 s); HTTP and
  launcher modules passed 10 tests (5.421 s); `git diff --check` passed. Real-read
  checks cover both states, retained content, status-all failure, and repository
  preservation. No mocks, dependencies, or CLI changes.
- Next: startup conflict-file options, then fixed HTTP routes and browser request
  encoding. The HTTP surface still exposes only the earlier graph/node reads.
  Design and plan remain unchanged; this completes one slice-2 checklist item.


## Slice 2 — startup conflict inputs (2026-11-17)

- Added repeatable launcher `--known-conflict FILE` and adapter `known_conflicts`.
  Paths become absolute against startup cwd without opening files or resolving
  symlinks. Each read receives ordered global options before its command.
- Real entry-barrier tests cover all seven read forms, exact option order,
  child cleanup, and repository/index/HEAD preservation. Launcher tests use a
  cwd outside the root: missing and invalid files permit startup, then produce
  CLI `invalid-conflict` errors. Valid conflict input produces `known-conflict`
  for retained reads and an affected source's status. Status of an ID with no
  outgoing edges has no affected entry; use R2, not R1, in that test fixture.
- Verification: `python3 -m unittest tests.test_systura_viewer_launcher
  tests.test_systura_viewer_process tests.test_systura_viewer_contract
  tests.test_systura_viewer_http` passed 45 tests (25.081 s); `git diff --check`
  passed. No mocks, dependencies, or CLI changes. Design and plan are unchanged.
- Next: fixed GET routes and browser request encoding. Conflict files remain
  startup-only; no request parameter can set them.

## Slice 2 — HTTP routes and browser requests (2026-11-17)

- Added fixed GET routes for all six operations. Model routes accept optional
  `state` (default working); status requires `id` or `all=true`, never both.
  Resolve requires `id` and `revision`; retained routes reject state. Duplicate,
  unknown, and invalid parameters fail before process admission.
- Browser read functions now encode selected state explicitly. History and resolve
  omit state; revisions remain decimal strings. `readPath` supplies pure URL
  encoding, tested with hostile IDs and 100-digit revisions without mocks.
- Live HTTP tests cover scopes/states, retained reads, repository/index/HEAD
  preservation, admission and method rules. A closed real runner verifies invalid
  requests are rejected before execution; a valid request is the positive control.
- Verification: launcher, process, contract, and HTTP modules passed 47 tests
  (28.547 s); Node suite passed 12 tests; `git diff --check` passed.
- Slice 2 is complete. Next: slice 3 regional observations and the browser queue.
  The new browser functions are available but not yet connected to new UI regions.
  Design and plan remain unchanged; no CLI changes or dependencies were needed.

## Slice 3 — regional read state (2026-11-17)

- Added pure regional transitions in `viewer/regions.mjs`, registered as a packaged
  asset. Good results retain their own provenance; failures have separate CLI
  provenance or none for service failures. Requested state remains separate.
- Identity is a caller-supplied stable string, excluding read state. Queue wiring
  must use proposition ID, ID plus historical revision, or serialized edge key
  as appropriate. Removal advances the generation; it never resets it.
- Refresh can mark waiting or sent history reads stale on arrival. An explicit
  reload clears that marker. Conditional basis skips keep only a good same-edge
  result, not an earlier failure display. Frame selection follows loading,
  failed, stale, ready precedence; waiting without retained data has no frame.
- Verification: `node --test viewer/tests/*.test.mjs` passed 18 tests;
  `python3 -m unittest tests.test_systura_viewer_http` passed 8 tests (8.563 s);
  `git diff --check` passed. Tests use direct state transitions without mocks.
- Next: implement the single browser queue and connect these transitions. The
  existing app is unchanged; no new UI behavior is claimed. Design and plan
  remain unchanged because this is the planned regional-state foundation.

## Slice 3 — queue transitions (2026-11-17)

- Added packaged `viewer/queue.mjs`: pure scheduling over regional transitions.
  `queueChange` accepts ordered read descriptors plus removed/stale regions;
  `takeRead` admits one entry, and `completeRead` consumes its outcome. Removal
  does not withdraw a sent read. Completion requires the active entry object,
  so duplicate completions cannot release a later request.
- Conditional basis decisions belong at send time: inspect the next pending
  entry after earlier outcomes, then skip it or send it. No skip can cancel an
  active read. Refresh can stale pending history without replacing its generation.
- Verification: Node suite passed 24 tests; HTTP module passed 8 tests (8.689 s).
  Tests exercise pure transitions with real regional logic, without mocks.
- Next: connect this queue to app.mjs and the read functions. The app is not yet
  changed; these tests establish scheduling logic, not actual browser send order.
  The checklist separates that integration work. Design and plan are unchanged;
  no dependencies or CLI behavior changed.

## Slice 3 — change-table request plans (2026-11-17)

- Added packaged `viewer/changes.mjs`. `planChange` maps each change-table action
  to ordered queue descriptors, removals, and stale-history markers. Region
  identity excludes selected state; evidence identity includes the complete edge
  key. Historical revision parameters remain exact strings.
- Evidence basis descriptors deliberately have no revision yet. The application
  must resolve or skip them at send time from the current generation's successful
  status read, never from a retained stale status result. That integration remains
  open, as does the browser queue driver; app.mjs is unchanged.
- Verification: Node suite passed 30 tests; HTTP module passed 8 tests (7.650 s);
  `git diff --check` passed. Tests use pure plans with real queue transitions,
  without mocks. They do not establish actual browser request order.
- Design and plan remain unchanged. The checklist separates the completed request
  planning foundation from browser integration. No dependencies or CLI changes.

## Slice 3 — conditional basis request (2026-11-17)

- Added packaged `basis.mjs`: `basisRequest` returns a resolve request or a
  no-read reason. It requires a completed, successful, non-stale status for the
  same edge identity and exactly one matching entry. Pins stay decimal strings.
- Repeated Inspect cannot borrow the retained status pin while its replacement
  is waiting, loading, or failed. Tests use real plans and queue transitions,
  without mocks. Missing, ambiguous, unpinned, and different-edge cases skip.
- Verification: Node suite passed 34 tests; HTTP module passed 8 tests (7.530 s);
  `git diff --check` passed. Design and plan remain unchanged.
- Next: call this resolver when the basis entry reaches the queue front, then
  send or skip it. Browser driver and UI integration remain open; these tests
  do not establish real browser send order. No dependencies or CLI changes.

## Slice 3 — browser read driver (2026-11-17)

- Added packaged `driver.mjs`: `ReadDriver.change` queues a planned change and
  returns the drain promise; `state` exposes regional results and `change` events
  notify consumers. One fetch completes before the next starts. Basis parameters
  are resolved at send time; failures do not stop the queue.
- Real Chromium tests exercise open, pinned evidence with a 100-digit revision,
  and missing-source evidence. They check HTTP request order, retained basis,
  continued target reads, skipped basis, and repository/index/HEAD preservation.
- Verification: browser-read and HTTP modules passed 9 tests (10.759 s); Node
  suite passed 34 tests; `git diff --check` passed. No mocks or dependencies.
- Next: wire the driver into app.mjs controls and regional rendering. The current
  app remains unchanged. Overlapping actions still need entry-barrier tests;
  these request-order checks alone do not prove the absence of concurrent sends.
  Design and plan remain unchanged.

## Slice 3 — driver overlap entry barrier (2026-11-17)

- Added a real Chromium/service/CLI test holding Refresh at graph entry, then
  selecting R2 instead of R1. The browser sends graph, validate, status-all,
  R2 node, R2 status; unsent R1 reads are dropped. The test checks waiting state,
  completed regional results, exact CLI operation order, and repository/index/HEAD
  preservation. No mocks, production hooks, or dependencies were added.
- Verification: driver-ordering, browser-reads, and HTTP modules passed 10 tests
  (12.586 s); Node suite passed 34 tests; `git diff --check` passed.
- Next: app controls still use the old scheduling. Connect them to the driver and
  regional rendering; test obsolete sent responses and control-driven overlap.
  This test establishes driver overlap, not UI acceptance. Design and plan remain
  unchanged; steps now distinguish this evidence from the pending integration.

## Slice 3 — obsolete sent detail (2026-11-17)

- Extended the real Chromium/CLI entry-barrier test to hold an R1 node read,
  select R2, then release R1. No R1 result is published; R2 node and status
  complete. The unsent R1 status is dropped. Repository bytes and HEAD stay
  unchanged. The shared harness also retains the Refresh overlap case.
- Verification: driver-ordering module passed 2 tests (3.284 s); Node suite
  passed 34 tests; `git diff --check` passed. No mocks or dependencies added.
- Next: connect app controls to the driver and regional rendering. This is
  driver-level evidence only, not control-driven UI acceptance. Design and plan
  remain unchanged; steps distinguish this completed test from UI integration.

## Slice 3 — regional display inputs (2026-11-17)

- Added `regionDisplay` beside the regional transitions. It supplies the frame,
  block presence, waiting/loading text, current request, failure, and retained
  content separately. A queued read without good content has no block or state;
  service failures never borrow provenance from retained content.
- Verification: Node suite passed 36 tests; HTTP module passed 8 tests (7.499 s);
  `git diff --check` passed. Tests use real regional transitions without mocks.
- Next: use these inputs in regional DOM rendering and connect app controls to
  the driver. No visible app behavior changes in this pass. Design and plan stay
  unchanged; the checklist separates this foundation from pending rendering.
  No Clojure, dependencies, or CLI changes were needed.

## Slice 3 — semantic selection and priority (2026-11-17)

- Added direct region/nested intent constants and pure `representation` selection
  in presentation.mjs. Unsupported pairs return list-item plus diagnostic text;
  no context store or new vocabulary is introduced.
- `priority` maps domain signals independently. `prioritize` returns stable,
  ordered wrappers around unchanged input items. High signals take precedence
  over stale-content emphasis; equal priorities retain CLI order.
- Verification: Node suite passed 40 tests; HTTP module passed 8 tests (7.576 s);
  `git diff --check` passed. Tests use real pure functions without mocks.
- Next: connect these inputs to renderers and visible hooks, alongside the pending
  driver/UI integration. No visible UI change is claimed. Design and plan remain
  unchanged; steps separate this foundation from DOM integration. No dependencies,
  Clojure code, or CLI behavior changed.


## Slice 3 — regional observation DOM (2026-11-17)

- Added `renderRegionObservation` in render.mjs. It consumes `regionDisplay`,
  puts load state on the observation block only, and keeps state labels outside
  collapsed provenance. Service failures show no invented reported observation;
  retained content keeps its own state and metadata. Error text stays literal.
- Real Chromium tests cover waiting, loading, ready, stale, service/CLI failure,
  skipped reads, and retained provenance using real graph and failed node reads.
  This does not yet test a catalog-state mismatch or app controls.
- Verification: browser-observations passed 1 test; HTTP passed 8 tests;
  Node suite passed 40 tests; `git diff --check` passed. No mocks, dependencies,
  Clojure code, or CLI changes. Design and plan remain unchanged.
- Next: connect this renderer and the driver to app-owned parts. The renderer
  owns only an observation container, not entity content; callers must put that
  container at the start of the read-owned part. No visible app change is claimed.


## Slice 3 — proposition list semantics (2026-11-17)

- List rows now use direct representation and priority inputs, semantic styling
  hooks, and visible unsupported-intent fallback. Revision, lifecycle, and pending
  fields come from the same graph node as the ID. Emphasis does not change controls
  or meaning; entity rows do not set a read-state frame.
- Verification: browser-observations passed 1 real Chromium test; Node suite passed
  40 tests; `git diff --check` passed. Tests use real graph data without mocks.
- Next: extend semantic rendering to the remaining entity renderers, then finish
  driver/control and regional observation integration. This pass changes only list
  rendering, not detail or relationship rendering. Design and plan remain unchanged.
  No dependencies, Clojure code, or CLI behavior changed.


## Slice 3 — detail and relationship semantics (2026-11-17)

- Existing detail proposition and relationship articles now use direct semantic
  inputs and hooks. Relationship defaults come from the detail region; explicit
  edge intents remain local. Observation markup stays outside the proposition.
- Real Chromium checks use node reads for both relationship directions, exact
  pins, literal content, identity fields, priority-only changes, fallback text,
  and working navigation. Repository bytes and HEAD remain unchanged.
- Verification: browser-observations passed 1 test; Node suite passed 40 tests;
  `git diff --check` passed. No mocks, dependencies, Clojure, or CLI changes.
- Next: driver/control and regional observation integration remain open. New
  feature renderers still need semantic wiring when added. Design and plan remain
  unchanged; this pass does not claim state-selection or evidence UI completion.

## Slice 3 — app controls and regional observations (2026-11-17)

- App controls now use ReadDriver: open, selection, Back, Refresh, and Working/HEAD.
  Graph, detail node/status, and both findings streams show separate observations.
  Finding entries and detail freshness entries remain for slice 5; only their
  observation blocks are connected here. Detail suppresses its old duplicate
  provenance block when the app supplies the regional block.
- Real control tests found a driver drain race: a MutationObserver can enqueue
  after the last completion notification but before promise cleanup. Cleanup now
  restarts draining if pending reads remain. The control test failed before this
  fix and passes with it; no timing sleeps or mocks are used.
- Verification: browser-app, browser-observations, driver-ordering, and HTTP
  modules passed 12 tests (16.790 s); Node suite passed 40 tests; diff check passed.
  App test checks exact request order, state labels, Back, and repository/index/HEAD
  preservation. Driver barrier tests still pass, but control-driven barriers and
  catalog-state mismatch remain open. No dependencies, CLI, or Clojure changes.
- Design and plan are unchanged. Next: control-driven barrier/failure coverage,
  then remaining slice-3 integration. Existing task-014 browser scenarios may need
  their old status/observation selectors updated to the new regional displays.


## Slice 3 — control-driven entry barriers (2026-11-17)

- Added real app-control tests for Refresh followed by R2 selection while graph
  is held, and R2 selection while an R1 node read is held. The entry barrier
  releases the actual CLI; no read results or browser dependencies are replaced.
- Tests verify sequential HTTP/CLI reads, dropped unsent R1 reads, immediate old
  detail removal, waiting text, and no obsolete R1 detail in the DOM. Repository
  bytes, index, and HEAD remain unchanged.
- Verification: app-ordering, browser-app, and driver-ordering passed 5 tests
  (13.008 s); Node suite passed 40 tests; git diff --check passed.
- No production changes, dependencies, or Clojure changes. Design and plan remain
  unchanged. Next: catalog-state mismatch coverage and the remaining feature
  renderers; history/evidence control integration is still pending.


## Slice 3 — app catalog-state mismatch (2026-11-17)

- Extended the real app-control test: after successful HEAD reads, a test-only
  endpoint writes a malformed working pin, then Refresh runs all five reads.
  Each region shows invalid-catalog, requested HEAD, reported working, and its
  separate retained HEAD provenance with a stale label. List and detail remain.
- Repository preservation is checked before and after the deliberate fixture
  mutation; HEAD remains unchanged. No production hooks, mocks, or dependencies.
- Verification: browser-app, browser-observations, and app-ordering passed 4 tests
  (12.223 s); Node suite passed 40 tests; git diff --check passed. An initial
  command used a nonexistent browser-app-ordering module; the corrected command
  above passed. The stale-label assertion was corrected to the actual text.
- Next: history/evidence observations and fixed-state control checks remain open,
  along with new feature renderers. This covers only the five connected regions,
  not the full acceptance-4 sequence. Design and plan remain unchanged; no CLI
  behavior or Clojure code changed.


## Slice 4 — facet and summary inputs (2026-11-17)

- Extended listItems with AND-combined facet inputs, independent exclusion counts,
  and absent-selection metadata. Added modelSummary with whole-graph counts;
  dual-pending nodes count in both states. Inputs remain unchanged.
- Verification: Node suite passed 43 tests; browser-app passed 1 test (5.620 s);
  git diff --check passed. Pure tests use real functions, without mocks.
- Next: connect facet controls and summary rendering. No new visible filtering
  behavior is claimed. Remaining slice-3 checks require history/evidence features;
  this pass starts the exploration foundation while those checks remain open.
  Design and plan remain unchanged. No dependencies, CLI, or Clojure changes.

## Slice 4 — facet controls (2026-11-17)

- Connected AND-combined facets and search, independent hidden counts, absent-value
  retention, and Clear all filters. Select elements stay mounted. Counts now use
  “Showing V of T”; related test expectations use that wording.
- Real Chromium checks cover overlapping exclusions, isolated-title search, clear
  controls, an external entity change followed by Refresh, and HEAD restoring the
  absent value. They verify exact reads and repository/index/HEAD preservation.
- Verification: facets/app passed 2 tests; observations/HTTP passed 9 tests; Node
  passed 43 tests; diff check passed. No mocks or new dependencies.
- Two legacy browser tests still fail on regional-UI assertions: empty expects the
  old initial graph hold display; changes expects old node provenance. These are
  separate from count wording. Added a regression follow-up; no full-suite pass is
  claimed. Next: summary controls and neighborhood, then remaining integration.
  Design and plan remain unchanged. No CLI or Clojure code changed.


## Slice 4 — model summary controls (2026-11-17)

- Added graph-owned summary counts and facet controls. Applying one summary facet
  preserves search and the other facets. Filtering does not recalculate summary
  counts. Pending counts are text only; there is no pending filter.
- Verification: browser-facets passed 1 real Chromium test; Node passed 43 tests;
  git diff --check passed. Tests check whole-graph counts, filter independence,
  facet application, and non-interactive pending counts without mocks.
- Next: verify dual-pending totals in the browser (pure tests cover them), then
  add relationship membership and neighborhood rendering. Design and plan remain
  unchanged. No dependencies, CLI behavior, or Clojure code changed.


## Slice 4 — dual-pending browser totals (2026-11-17)

- Extended real Chromium facet coverage with staged-only, dual-pending, and new
  uncommitted propositions. Working totals are index 2, working 2, not pending 5;
  HEAD totals are index 2, working 1, not pending 5. Filters leave totals unchanged,
  and pending totals remain text only. Repository/index/HEAD preservation is checked.
- The pending transition must start from the committed exploration model, not the
  earlier entity-change records; otherwise those edits also count as pending. The
  initial assertion exposed this fixture error; the corrected transition passes.
- Verification: browser-facets and fixtures passed 8 tests (9.914 s); Node passed
  43 tests; git diff --check passed. No mocks, dependencies, production changes,
  or Clojure changes. Design and plan remain unchanged.
- Next: relationship membership labels and the node-only neighborhood diagram.


## Slice 4 — relationship list membership (2026-11-17)

- Detail endpoints now show list-membership annotations from the loaded graph and
  current filters. Updates change only annotation text, not node fields, provenance,
  or controls. No graph is treated as no loaded membership, not a structural error.
- Verification: browser-observations, browser-app, and browser-facets passed 3 tests
  (11.406 s); expanded browser-facets passed (4.168 s); Node passed 44 tests;
  git diff --check passed. Real Chromium checks cover all three labels and filter
  controls; exact request assertions verify that filter changes add no node reads.
- Next: the node-only neighborhood diagram remains open. Design and plan remain
  unchanged. No mocks, dependencies, CLI behavior, or Clojure code changed.

## Slice 4 — neighborhood layout inputs (2026-11-17)

- Added pure `neighborhood` inputs beside detail presentation. Each edge gets a
  separate row sorted by kind and endpoint ID. Coordinates preserve source-to-target
  direction; endpoint labels contain only IDs, never borrowed graph metadata.
- Verification: `node --test viewer/tests/*.test.mjs` passed 46 tests;
  `git diff --check` passed. Tests cover cycles, parallel kinds, Refines direction,
  exact pins, isolated centers, deterministic layout, and uncapped rows without mocks.
- Next: render these inputs as non-interactive SVG with semantic center hooks,
  text alternative, and narrow-layout behavior; verify real browser navigation.
  No visible UI change is claimed. Design and plan remain unchanged. No components,
  dependencies, CLI behavior, or Clojure code were added or changed.

## Slice 4 — neighborhood SVG (2026-11-17)

- Detail now renders the node-only layout as non-interactive SVG. Arrows use
  explicit source-to-target geometry; endpoint labels stay IDs. The center uses
  overview hooks and node revision, lifecycle, and pending-state values. At narrow
  widths CSS hides the SVG; the text alternative and navigation lists remain.
- Verification: browser-observations passed 1 test; browser-app and browser-facets
  passed 2 tests; Node passed 46 tests; git diff --check passed. No mocks,
  dependencies, CLI behavior, or Clojure changes. Design and plan remain unchanged.
- Next: extend browser diagram checks to parallel kinds, Refines, cycles, isolated
  nodes, and narrow layouts. Pure layout tests cover these graph shapes, but this
  pass does not claim their full browser acceptance. Project decision 6 remains
  the existing overview decision for the planned Systura handoff.


## Slice 4 — neighborhood browser coverage (2026-11-17)

- Added real app/Chromium coverage in both states for parallel kinds, directed
  cycle traversal, child-to-parent Refines, isolated centers, and narrow layouts.
  A same-origin iframe changes the actual viewport: SVG hides while the text
  alternative and relationship navigation remain usable. No mocks or production
  hooks were added; repository bytes, index, and HEAD remain unchanged.
- Verification: browser-neighborhood, browser-facets, and browser-observations
  passed 3 tests (11.891 s); Node passed 46 tests; git diff --check passed.
  The first test run exposed an incorrect expected read count; explicit ID order
  now accounts for the selected R9 reload on a state change.
- Next: finish slice-4 pending/no-committed-reference detail coverage, then findings.
  Design and plan remain unchanged. No dependencies, CLI, or Clojure changes.


## Slice 4 — pending detail coverage (2026-11-17)

- Extended real Chromium exploration checks for index-only R1, dual-pending D1,
  and NEW with a null committed reference. HEAD keeps pending metadata but excludes
  pending definition text; working detail shows working, not staged, text.
- Verification: browser-facets, browser-neighborhood, and browser-observations
  passed 3 tests (14.956 s); Node passed 46 tests; git diff --check passed.
  Exact request order and repository/index/HEAD preservation are checked. Initial
  test expectations were corrected for the active type filter and the specified
  state-change order (graph, detail, findings).
- Slice 4 is complete. Next: slice 5 findings and detail freshness; slice-3
  history/evidence integration checks remain open. Design and plan remain unchanged.
  No mocks, production changes, dependencies, CLI, or Clojure changes were needed.


## Slice 5 — findings inputs (2026-11-17)

- Added pure structuralFindings and freshnessFindings inputs in presentation.mjs.
  Category filters remain caller-owned; absent severities stay selected, and all
  four freshness statuses keep counts. Empty results differ from no-match results.
  Structural totals stay CLI values; freshness diagnostics bypass entry filters.
- Verification: Node suite passed 49 tests; git diff --check passed. Tests use
  real pure functions without mocks and check stable priority and unchanged fields.
- Next: connect these inputs to separate stream renderers and persistent controls.
  No visible findings behavior is claimed. Design and plan remain unchanged. No
  new components, dependencies, CLI behavior, or Clojure code were introduced.

## Slice 5 — structural findings rendering (2026-11-17)

- Connected validate results to structural content with CLI totals, literal
  diagnostic fields, semantic hooks, and source/target navigation. Failed reads
  show unavailable text while retained content stays under its own observation.
- Verification: browser-observations and browser-app passed 2 tests (6.775 s);
  Node passed 49 tests; git diff --check passed. Real CLI diagnostics exercise
  field preservation and endpoint controls. Fixture corrections use a separate
  unpinned Depends on edge so existing neighborhood assertions remain unchanged.
- Next: persistent category controls and freshness rendering remain open, as do
  full stream failure and empty-result acceptance checks. Design and plan remain
  unchanged. No mocks, dependencies, components, CLI, or Clojure changes.


## Slice 5 — freshness findings rendering (2026-11-17)

- Connected status-all results to separate freshness content: four category counts,
  literal fields, endpoint controls, stream diagnostics, and the direct-only,
  not-approval note. Failures retain good content without inventing counts.
- Verification: browser-observations and browser-app passed 2 tests (6.741 s);
  Node passed 49 tests; git diff --check passed. Real CLI reads cover populated,
  empty, and no-match displays. A duplicate test variable caused the first browser
  run to time out; corrected before the passing run. No mocks or dependencies.
- Next: persistent category controls, outgoing detail freshness, and full stream
  failure checks. Inspect evidence controls remain with slice 7, not implemented
  here. Design and plan remain unchanged. No CLI or Clojure changes.


## Slice 5 — findings category controls (2026-11-17)

- Added independent app-owned categories and count buttons for each stream, with
  active-category text, pressed state, and Show all findings. Filters use retained
  observations after failures and do not change through Refresh or state selection.
- Verification: browser-app and browser-observations passed 2 tests (6.883 s);
  Node passed 49 tests; git diff --check passed. Real Chromium checks zero status,
  restored entries, search independence, and category retention after HEAD, Refresh,
  and catalog failure. No mocks, dependencies, CLI, or Clojure changes.
- Next: browser coverage for absent structural severity and simultaneous independent
  categories remains open; pure input tests already cover absent severity. Detail
  freshness and evidence controls also remain open. Design and plan are unchanged.


## Slice 5 — independent and absent finding categories (2026-11-17)

- Extended real app/Chromium coverage with a working-only unpinned edge. Both
  stream filters stay independent; HEAD removes the structural severity count
  but keeps its selected filter and valid empty-result text. Clear restores All
  without changing the other stream. Exact reads and repository preservation hold.
- The fixture remains pending even in HEAD status: selecting HEAD changes content,
  not pending metadata. Initial status-count expectations were corrected to this
  CLI behavior before verification passed.
- Verification: browser-app and browser-observations passed 2 tests (6.698 s);
  Node passed 49 tests; git diff --check passed. No mocks, production changes,
  dependencies, or Clojure changes. Design and plan remain unchanged.
- Next: outgoing detail freshness and full-stream failure coverage remain open.


## Slice 5 — detail freshness inputs (2026-11-17)

- Added pure detailFreshness inputs: complete edge-key matching, unchanged status
  entries, separate exact node pins, disagreement text, and incoming-source guidance.
  An unavailable observation is distinct from a successful read with no entry.
- Verification: Node suite passed 53 tests; git diff --check passed. Tests use
  real pure functions without mocks. No dependencies, CLI, or Clojure changes.
- Next: render these inputs under the detail status observation, with its own
  provenance and failure retention. Node relationships must stay visible on status
  failure. No visible UI change is claimed. Design and plan remain unchanged;
  steps split the completed inputs from pending browser integration.


## Slice 5 — detail freshness rendering (2026-11-17)

- Connected detail freshness beneath its status observation, separate from node
  relationships. Complete edge-key matches display CLI fields; disagreement shows
  labeled node/status pins. Incoming edges provide source guidance and navigation.
- Verification: browser-observations and browser-app passed 2 tests (7.206 s);
  Node passed 53 tests; git diff --check passed. Real CLI/Chromium checks cover
  status fields, incoming navigation, and absent/retained status rendering without
  mocks. No dependencies, CLI, or Clojure changes.
- Next: test real between-read pin changes and status failure through app controls.
  Current renderer checks do not establish these full app scenarios. Design and
  plan remain unchanged; the checklist separates this pending evidence.


## Slice 5 — between-read detail freshness (2026-11-17)

- Added real Chromium app coverage that changes the repository after node completes
  and before status executes. Exact node/status pins remain separately attributed;
  a later unavailable pin fails status while node relationships remain visible
  and the previous status observation is marked stale. No read results are replaced.
- Verification: detail-freshness, browser-app, and browser-observations passed
  3 tests (9.158 s); Node passed 53 tests; git diff --check passed. Repository
  bytes/index are checked between deliberate mutations; HEAD stays unchanged.
- Next: acceptance-4 full-stream transitions and history/evidence integration remain
  open. Design and plan are unchanged. No mocks, dependencies, production changes,
  or Clojure changes. Initial test assembly and a display-label assertion were
  corrected before the passing run.


## Slice 5 — whole-stream freshness failure (2026-11-17)

- Real app/Chromium coverage verifies all four statuses in one read, direct-only
  A–B–C freshness, Refines exclusion, and unavailable pinned history. Validation
  still succeeds while freshness retains its earlier entries with stale provenance.
- The test exposed lost CLI error attribution: regional failures kept only code,
  message, and provenance. They now retain validated error detail separately and
  render it as literal fields, not findings. Service failures have no such detail.
- Verification: findings-freshness, detail-freshness, browser-app, and
  browser-observations passed 4 tests (11.640 s); Node passed 53 tests; diff check
  passed. Repository/index/HEAD preservation is checked around the fixture change.
- Next: the complete acceptance-4 catalog sequence requires history and evidence
  controls. Design and plan remain unchanged. No mocks, dependencies, CLI behavior,
  or Clojure changes. The initial browser test failed on missing error attribution
  and passed after the fix.


## Slice 6 — retained history inputs (2026-11-17)

- Added pure retainedHistory and historicalText inputs in presentation.mjs. They
  preserve CLI occurrence order and complete occurrence objects, including separate
  states at the same revision. References remain exact strings; text labels identify
  every occurrence as historical without changing content or availability.
- Verification: Node suite passed 56 tests; viewer-contract passed 16 tests
  (8.570 s); git diff --check passed. Tests use real functions without mocks.
- Next: connect explicit Load and revision controls, occurrence disclosures, and
  separate regional observations. No visible history behavior is claimed. Design
  and plan remain unchanged. No new components, dependencies, CLI behavior, or
  Clojure changes were needed.


## Slice 6 — retained occurrence rendering (2026-11-17)

- Added renderHistory with separate same-revision occurrences, literal metadata,
  full commit disclosures, pre-numbering counts, and exact-string revision controls.
  The caller owns Load and the enclosing observation; no app integration is claimed.
- Verification: browser-history passed 1 real Chromium/CLI test; Node passed
  56 tests; git diff --check passed. Tests check retained provenance and repository,
  index, and HEAD preservation without mocks. No dependencies or Clojure changes.
- Next: connect Load and revision selection to the driver and add historical-text
  rendering. Design and plan remain unchanged; steps separate renderer evidence
  from pending app integration. No new component or product decision was needed.


## Slice 6 — historical text rendering (2026-11-17)

- Added renderHistoricalText for separate labeled occurrences, literal content,
  metadata, and complete commit disclosures. It uses occurrence/detail semantics;
  the caller must supply the enclosing retained observation, not current detail.
- Verification: browser-history passed 1 real Chromium/CLI test; Node passed
  56 tests; git diff --check passed. Exact large revisions, both same-revision
  occurrences, empty inputs, and repository/index/HEAD preservation are checked.
- Next: connect Load and revision controls to app-owned observations. The renderer
  handles unavailable exact content, but real-browser evidence for that branch
  remains pending. No app integration is claimed. Design and plan remain unchanged;
  steps distinguish renderer completion from integration. No mocks, dependencies,
  CLI behavior, or Clojure code changed.


## Slice 6 — history app controls (2026-11-17)

- Connected the explicit Load control and revision controls to the existing driver.
  History and historical text have separate retained observations inside the history
  disclosure. Result-based rendering preserves nested commit disclosures while other
  reads complete. Historical content stays outside current detail.
- Verification: browser-history-app, browser-history, and browser-app passed 3 tests
  (9.503 s); Node passed 56 tests; git diff --check passed. Real Chromium/CLI checks
  cover explicit loading, both same-revision occurrences, exact large revisions,
  separate provenance, and repository/index/HEAD preservation without mocks.
- Next: history lifecycle and failure checks through app controls remain open,
  including queued Refresh staleness and catalog-state mismatch. Design and plan
  remain unchanged. No new components, dependencies, CLI, or Clojure changes.


## Slice 6 — loaded history lifecycle (2026-11-17)

- Extended real app/Chromium coverage for same-ID selection without a Back entry,
  state changes without retained reads, immediate Refresh staleness, independent
  explicit reloads, and immediate removal on a different ID. Back does not restore
  removed history. Exact HTTP reads and repository/index/HEAD preservation hold.
- Verification: browser-history-app passed 1 test (6.457 s); browser-history and
  browser-app passed 2 tests (7.357 s); Node passed 56 tests; diff check passed.
  No mocks, production changes, dependencies, CLI, or Clojure changes.
- Next: queued/in-flight history Refresh barriers and history failure checks remain
  open. This pass verifies completed-result lifecycle only. Existing production
  transitions meet these checks; design and plan remain unchanged.


## Slice 6 — queued and in-flight history Refresh (2026-11-17)

- Added real app/Chromium entry-barrier checks for Refresh during a sent history
  read and while history waits behind a same-ID node read. Late history remains
  visible but stale; explicit Load restores ready state. Exact HTTP/CLI order and
  repository/index/HEAD preservation are checked without mocks.
- Verification: history-ordering, browser-history-app, and browser-history passed
  4 tests (14.796 s); Node passed 56 tests; git diff --check passed. Initial checks
  used the ready-state provenance label; corrected to the specified retained-result
  label for stale content before the passing run.
- Next: historical-text overlap and history failure coverage remain for integrated
  acceptance. Design and plan remain unchanged; existing production transitions
  satisfy these history-list checks. No dependencies, CLI, or Clojure changes.


## Slice 6 — queued and in-flight historical text Refresh (2026-11-17)

- Extended the real app/Chromium entry-barrier harness to historical revision
  controls. Refresh marks queued and sent resolve results stale on arrival; an
  explicit revision selection restores ready state. Exact HTTP/CLI order and
  repository/index/HEAD preservation are checked without mocks.
- Verification: history-ordering, browser-history-app, and browser-history passed
  6 tests (22.122 s); Node passed 56 tests; git diff --check passed. The first run
  exposed a test harness initialization error, corrected before the passing run.
- Next: history failure and catalog-state mismatch checks remain open. Existing
  production transitions meet these overlap checks; design and plan remain
  unchanged. No dependencies, components, CLI behavior, or Clojure code changed.


## Slice 6 — retained history catalog failures (2026-11-17)

- Extended real app/Chromium coverage for history and resolve catalog failures:
  requested retained, reported working, separate stale retained provenance, unchanged
  literal occurrences, and independent explicit recovery. Repository bytes/index
  are checked before, between, and after deliberate catalog changes; HEAD stays fixed.
- Verification: browser-history-app passed 1 test; browser-history and
  history-ordering passed 5 tests; Node passed 56 tests; git diff --check passed.
  No mocks, production changes, dependencies, CLI, or Clojure changes.
- Next: initial history failure and unavailable-content browser coverage remain
  open, followed by evidence integration. Existing production behavior satisfies
  these retained-result checks. Design and plan remain unchanged.


## Slice 6 — initial history failure (2026-11-17)

- Extended real app/Chromium coverage to fail the first history read with a
  malformed working catalog. The error reports requested retained and reported
  working, with no invented retained observation or occurrences. Detail stays
  ready; explicit Load recovers after catalog repair.
- Verification: browser-history-app passed 1 test (6.650 s); browser-history and
  history-ordering passed 5 tests (14.463 s); Node passed 56 tests; diff check
  passed. Repository/index/HEAD preservation is checked around both deliberate
  mutation cycles. No mocks, production changes, dependencies, or Clojure changes.
- Next: unavailable-content browser coverage remains open before evidence
  integration. Existing production behavior meets this failure check; design and
  plan remain unchanged.

## Slice 6 — unavailable historical content display (2026-11-17)

- Added Chromium renderer coverage for false exact availability: historical identity,
  metadata, and commits remain; content is suppressed; availability does not become
  a read-failure frame. A later available input replaces the unavailable display.
- Evidence limit: the current CLI emits true availability for every successful
  occurrence. This branch uses explicit renderer input, not a replaced CLI response.
  Existing real CLI reads and app failure tests remain separate evidence.
- Verification: browser-history and browser-history-app passed 2 tests (7.841 s);
  Node passed 56 tests; git diff --check passed. The first run exposed an inline
  script terminator in test data; split that literal before the passing run.
- Slice 6 is complete. Next: slice 7 Inspect controls and evidence integration.
  Design and plan remain unchanged. No mocks, production changes, dependencies,
  CLI behavior, or Clojure changes were needed.

## Slice 7 — evidence agreement inputs (2026-11-17)

- Added pure evidenceAgreement inputs with four attributed value pairs, exact
  revision strings, and disagreement-before-incomplete precedence. Missing or
  ambiguous status never selects an entry; a missing source edge disagrees while
  its pin row stays unavailable. HEAD identity is not compared.
- Verification: Node suite passed 61 tests; git diff --check passed. Tests call
  real pure logic without mocks. No dependencies, CLI, or Clojure changes.
- Next: connect Inspect controls and evidence observations. Callers must pass
  successful read results or null; retained stale results must not stand in for
  successful current reads. Render provenance from each owning region. These
  tests do not establish browser evidence acceptance. Design and plan remain
  unchanged; steps separate the pure foundation from pending integration.

## Slice 7 — retained basis selection inputs (2026-11-17)

- Added pure basisSelection inputs. Multiple occurrences require a choice; one
  occurrence is shown directly. Choice survives reordered occurrences only when
  the reference and complete occurrence set stay unchanged, using full commit lists.
  Unavailable exact content is suppressed without discarding occurrence metadata.
- Verification: Node suite passed 65 tests; git diff --check passed. Tests exercise
  real pure logic without mocks. No dependencies, CLI, or Clojure changes.
- Next: connect explicit controls to these inputs and evidence observations. Pass
  successful basis results only; failed or skipped reads must retain their earlier
  view under regional stale labels. Browser integration remains open. Design and
  plan remain unchanged; the checklist separates this foundation from UI evidence.

## Slice 7 — retained basis controls (2026-11-17)

- Added renderBasis with explicit complete-commit-list choices, no default for
  multiple occurrences, direct single-occurrence display, literal basis text,
  and occurrence list-item semantics. The caller owns selection and provenance.
- Verification: browser-history passed 1 real Chromium/CLI test; Node passed
  65 tests; git diff --check passed. An initial Python bytes-literal error was
  corrected before the passing run. No mocks or dependencies were added.
- Next: connect these controls to app evidence observations and retained selection;
  unavailable-content and changed-set browser checks remain open. No app integration
  is claimed. Design and plan remain unchanged; no new component, CLI behavior,
  or Clojure change was needed.


## Slice 7 — basis choice display transitions (2026-11-17)

- Extended Chromium renderer checks for choice retention by complete commit list
  after reordering, reset when another occurrence changes, and unavailable exact
  content with preserved identity and commits. Replacement clears old display text.
- Verification: browser-history passed 1 test; Node passed 65 tests; diff check
  passed. Changed sets and false availability use explicit display inputs, not
  substituted CLI responses. Real retained reads and repository/index/HEAD
  preservation remain checked. No mocks, dependencies, or Clojure changes.
- Next: app evidence integration remains open; these renderer checks do not prove
  selection retention across app reads. Design and plan remain unchanged because
  this is planned slice-7 coverage, not a change to behavior or approach.


## Slice 7 — agreement display (2026-11-17)

- Added renderEvidenceAgreement: four value pairs retain their separate read labels
  and complete observation metadata. Missing values and reads remain explicit;
  endpoint evidence does not borrow status provenance. The caller must supply only
  successful current reads, not stale retained inputs.
- Verification: browser-observations passed 1 real Chromium/CLI test (2.794 s);
  Node passed 65 tests; git diff --check passed. Repository/index/HEAD preservation
  remains checked. Initial test variable collisions were fixed before the passing run.
- Next: app Inspect controls and agreement integration remain open, including real
  between-read changes and Refresh. This renderer does not establish integrated
  evidence acceptance. Design and plan remain unchanged. No mocks, dependencies,
  components, CLI behavior, or Clojure changes were needed.


## Slice 7 — Inspect renderer controls (2026-11-17)

- Detail relationship and freshness renderers accept an optional Inspect callback.
  Controls pass only source/kind/target and location, with matching DOM hooks for
  later focus lookup. Incoming edges keep source-to-target identity; Refines has
  no Inspect. Without a callback, no inert control is shown.
- Verification: browser-observations passed 1 real Chromium/CLI test (3.401 s);
  Node passed 65 tests; git diff --check passed. Explicit display inputs cover
  Addresses/Refines eligibility; real reads cover both directions and findings.
  Repository/index/HEAD preservation remains checked. No mocks or dependencies.
- Next: pass the callback from app.mjs and connect evidence state, observations,
  and Close focus lookup. No app evidence behavior is claimed. Design and plan
  remain unchanged; steps separate renderer completion from app integration.
  No new components, CLI behavior, or Clojure code changed.


## Slice 7 — attributed evidence detail inputs (2026-11-17)

- Added evidenceDetails inputs with separately attributed working status facts,
  pending flags, and HEAD endpoint fields. Missing status leaves flags unknown;
  missing HEAD never substitutes working revisions or lifecycles. Source prose
  stays literal, and review questions remain informational.
- Verification: Node suite passed 69 tests; git diff --check passed. Tests call
  real pure functions without mocks. No dependencies, CLI, or Clojure changes.
- Next: pass the uniquely matched status entry from evidenceAgreement and wire
  these inputs into evidence rendering with each region's own observation. App
  Inspect integration remains open; this pass claims no visible UI change. Design
  and plan remain unchanged; steps separate inputs from pending rendering.


## Slice 7 — canonical evidence kinds (2026-11-17)

- Corrected evidenceDetails review-question selection to use CLI edge kinds
  `depends-on` and `addresses`, not display names. Earlier pure tests repeated
  the display-name error; they now use canonical keys.
- Verification: Node passed 69 tests; browser-observations passed 1 real
  Chromium/CLI test (3.533 s); git diff --check passed. The browser test passes
  a real status entry through agreement and detail inputs. No mocks, dependencies,
  CLI behavior, or Clojure changes.
- Next: attributed evidence rendering and app Inspect integration remain open.
  Design and plan are unchanged: this fixes an implementation mismatch with the
  existing edge-key contract, not a product decision or new component.

## Slice 7 — attributed evidence renderers (2026-11-17)

- Added separate working-fact and HEAD endpoint renderers. Pending flags stay in
  the status-owned container; committed fields and literal source/current text stay
  in endpoint containers. Revision labels distinguish working, committed, and pin
  values. The caller must supply each container's regional observation.
- Verification: browser-observations passed 1 real Chromium/CLI test (3.685 s);
  Node passed 69 tests; git diff --check passed. The initial test had a non-ASCII
  bytes literal; corrected before the passing run. No mocks or dependencies.
- Next: connect these renderers to app observations and the basis/current layout;
  distinct pending/lifecycle transitions still need browser coverage. No app
  integration is claimed. Design and plan remain unchanged; steps separate the
  completed renderers from integration. No new components, CLI, or Clojure changes.


## Slice 7 — working and committed evidence attribution (2026-11-17)

- Added a focused real Chromium/CLI test for an uncommitted target retirement and
  changed source text. Working facts show revision 2 and retired lifecycle; HEAD
  panes keep revision 1, active lifecycle, and committed literal text. Pending
  flags and their explanation stay with the working status facts.
- Verification: browser-evidence-attribution and browser-observations each passed
  1 test; Node passed 69 tests; git diff --check passed. Repository/index/HEAD
  preservation is checked. No mocks, production changes, dependencies, or Clojure
  changes. Design and plan remain unchanged.
- Next: app observations, comparison layout, Inspect, and Close integration remain
  open. This test establishes renderer attribution, not app evidence acceptance.


## Slice 7 — comparison pane layout (2026-11-17)

- Added renderEvidenceComparison in the existing renderer. It returns separate
  basis/current observation and content containers. Callers create the layout once
  and update each read-owned part independently; wide panes sit side by side and
  narrow panes stack. Existing occurrence and endpoint renderers supply the text.
- Verification: browser-evidence-attribution passed 1 test (2.134 s);
  browser-observations passed 1 test (3.392 s); Node passed 69 tests; diff check
  passed. Real CLI/Chromium checks cover pane ownership, geometry at 1000/360 px,
  no horizontal overflow, and repository/index/HEAD preservation without mocks.
- Next: connect the layout and regional observations to app Inspect and Close.
  This pass proves renderer layout, not app evidence acceptance. Design and plan
  remain unchanged. No dependencies, new components, CLI, or Clojure changes.


## Slice 7 — app evidence integration (2026-11-17)

- Connected Inspect to the existing four-region driver and attributed renderers.
  Agreement accepts only completed current reads; retained content keeps separate
  stale observations. Basis choices use complete commit lists. Close clears content
  and finds the current control by edge key/location, with a focusable fallback.
- Real app/Chromium checks cover fixed working/HEAD/retained reads, agreement,
  state-selector exclusion, endpoint navigation without closing evidence, and Close
  focus after detail replacement. Exact request order and repository/index/HEAD
  preservation are checked without mocks.
- Verification: evidence-app, browser-app, and browser-history-app passed 3 tests;
  evidence-app, evidence-attribution, and observations passed 3 tests; Node passed
  69 tests; git diff --check passed. No dependencies or Clojure changes.
- Next: adverse evidence reads, same/different-key overlap, occurrence-set changes,
  Refresh and catalog failure still need app coverage. Existing checklist items
  retain these verification obligations; wiring alone does not complete them.
  Design and plan remain unchanged. No new component or product decision was needed.


## Slice 7 — unpinned app evidence (2026-11-17)

- Extended real Chromium/CLI coverage from a pinned edge to a different unpinned
  edge. Old basis content clears immediately; both HEAD endpoints load, null pins
  agree, and no resolve request or basis read frame is created. Exact request order
  and repository/index/HEAD preservation remain checked without mocks.
- Verification: evidence-app, evidence-attribution, and observations passed 3 tests
  (11.671 s); Node passed 69 tests; git diff --check passed. An initial test used
  a content-only selector for an empty pane; corrected to the pane selector.
- Next: absent/ambiguous/failed status and overlap coverage remain open. Existing
  production behavior meets this unpinned case. Design and plan remain unchanged;
  no dependencies, components, CLI behavior, or Clojure changes were needed.


## Slice 7 — absent app status entry (2026-11-17)

- Extended real Chromium/CLI coverage: remove a working relationship after HEAD
  detail loads, then Inspect its existing control. Empty status succeeds; both
  committed endpoints load; agreement is incomplete with read-scoped absence text.
  No resolve request, basis content, or basis observation is invented.
- Verification: evidence-app passed 1 test (5.659 s); evidence-attribution and
  observations passed 2 tests (4.801 s); Node passed 69 tests; diff check passed.
  Repository/index preservation is checked around the deliberate fixture mutation;
  HEAD stays unchanged. No mocks, dependencies, production, or Clojure changes.
- Next: ambiguous/failed status and overlap coverage remain open. Existing
  production behavior meets this absent-entry case. Design and plan remain
  unchanged; the checklist separates completed absence coverage from open cases.


## Slice 7 — failed app status read (2026-11-17)

- Extended real Chromium/CLI coverage with a valid working catalog whose pin has
  no retained revision. Inspect shows revision-unavailable and incomplete agreement,
  still loads both HEAD endpoints, and skips resolve without a basis observation.
- Verification: browser-evidence-app passed 1 test (6.354 s); evidence-attribution
  and observations passed 2 tests (4.807 s); Node passed 69 tests; diff check passed.
  Exact reads and repository/index preservation are checked around each deliberate
  mutation; HEAD stays unchanged. No mocks, production changes, or dependencies.
- Next: ambiguous status and overlapping Inspect coverage remain open. Existing
  production behavior meets this failure case. Design and plan remain unchanged;
  no component, CLI behavior, or Clojure code changed.

## Slice 7 — same-key failed status with retained basis (2026-11-17)

- Added real app/Chromium coverage for repeated same-key Inspect after a working
  pin becomes unavailable. Earlier status cannot establish agreement; basis text
  stays stale, HEAD reads continue, resolve is skipped, and explicit retry recovers.
- Fixed app basis messaging: a skipped read with retained content now says why it
  was not read again, rather than claiming the basis is unavailable. Existing
  regional provenance remains separate. No dependencies or Clojure changes.
- Verification: evidence-app, evidence-attribution, and observations passed 3 tests
  (11.983 s); Node passed 69 tests; diff check passed. Exact reads and repository,
  index, and HEAD preservation are checked without mocks. Initial assertions were
  corrected for the retained provenance label and its separate metadata pre block.
- Next: overlapping Inspect, no-pin retained basis, and ambiguous-status evidence
  remain open. Design and plan remain unchanged; this fixes the specified retained
  basis text, not the product contract or architecture.


## Slice 7 — same-key unpinned retained basis (2026-11-17)

- Added real app/Chromium coverage for removing the working pin of the open edge.
  Status succeeds, HEAD reads continue, the pin comparison disagrees, and retained
  basis text stays stale with the specific no-pin reason. Explicit repinning and
  Inspect recover agreement and ready basis. Exact read order proves resolve is
  skipped while unpinned; repository/index/HEAD preservation is checked.
- Verification: evidence-app, evidence-attribution, and observations passed 3 tests
  (14.470 s); Node passed 69 tests; diff check passed. An initial assertion used
  the wrong disagreement label; corrected to the specified display text.
- Next: ambiguous status and overlapping Inspect coverage remain open. Existing
  production behavior meets this case. Design and plan remain unchanged; no mocks,
  dependencies, components, CLI behavior, or Clojure changes were needed.


## Slice 7 — duplicate edge catalog failure (2026-11-17)

- Real CLI exploration confirmed that duplicate edge keys fail catalog validation,
  so successful ambiguous status is not reachable through the current CLI. App
  coverage now checks all three attempted reads fail with invalid-catalog and
  reported working state, agreement stays incomplete, and resolve is skipped.
- Verification: browser-evidence-app passed 1 test (8.966 s); evidence-attribution
  and observations passed 2 tests (5.182 s); Node passed 69 tests; diff check passed.
  Repository/index/HEAD preservation is checked around deliberate fixture changes.
- Plan and checklist now state the evidence limit; design remains unchanged because
  defensive ambiguous-entry behavior is still required and covered by pure tests.
  No mocks, dependencies, production changes, or Clojure changes were needed.
- Next: overlapping Inspect and between-read agreement changes remain open. Do not
  use duplicate relationships to construct a successful ambiguous-status fixture.


## Slice 7 — Close focus fallback (2026-11-17)

- Extended real app/Chromium coverage: select an unrelated proposition while
  evidence stays open, then Close. Focus falls back to detail; evidence hides and
  its content clears. Exact read order proves Close adds no reads. Repository,
  index, and HEAD preservation remain checked without mocks.
- Verification: evidence-app, evidence-attribution, and observations passed 3
  tests (14.259 s); final evidence-app passed (9.457 s); Node passed 69 tests;
  git diff --check passed. An initial assertion included observation metadata
  instead of content; corrected to check the actual content roles.
- Next: overlapping Inspect and between-read agreement changes remain open.
  Existing production behavior meets this fallback case. Design and plan remain
  unchanged; no dependencies, components, CLI behavior, or Clojure changes.


## Slice 7 — pending evidence through app controls (2026-11-17)

- Added real app/Chromium coverage for an uncommitted target retirement and source
  text change in both selector states. Working facts retain revision 2, retired
  lifecycle, and pending flags; committed panes retain active lifecycle and literal
  committed text. Separate regional state labels remain visible. These differences
  do not change agreement over committed revisions and pin.
- Verification: browser-evidence-pending-app passed 1 test (4.336 s); evidence-app
  and evidence-attribution passed 2 tests (11.116 s); Node passed 69 tests;
  git diff --check passed. Repository bytes, index, and HEAD remain unchanged.
- Next: overlapping Inspect and between-read agreement changes remain open. Existing
  production behavior meets this attribution check. Design and plan remain unchanged;
  no mocks, dependencies, components, CLI behavior, or Clojure changes were needed.


## Slice 7 — findings evidence and filtered Close focus (2026-11-17)

- Added real app/Chromium coverage for Inspect from freshness findings without
  detail selection. Close finds the re-rendered control; when a category hides
  that control, Close focuses the findings region. Filtering keeps evidence intact.
- Verification: findings-evidence passed 1 test; evidence-app and pending-app
  passed 2 tests; Node passed 69 tests; git diff --check passed. Exact read order
  proves filters and Close add no reads. Repository/index/HEAD remain unchanged.
- Next: overlapping Inspect and between-read agreement changes remain open.
  Existing production behavior meets these focus checks. Design and plan remain
  unchanged; no mocks, dependencies, components, CLI, or Clojure changes.

## Slice 7 — Close during evidence status (2026-11-17)

- Added real app/Chromium coverage with a CLI entry barrier on evidence read 1.
  Close hides and clears evidence immediately and restores Inspect focus. Subsequent
  detail reads prove consumption of the late status; it does not restore evidence.
  Exact HTTP/CLI order proves unsent endpoint and basis reads are dropped.
- Verification: evidence-ordering passed 1 test (2.639 s); evidence-app and
  pending-app passed 2 tests (14.658 s); Node passed 69 tests; diff check passed.
  Repository/index/HEAD preservation is checked without mocks. No production,
  dependency, component, CLI, or Clojure changes were needed.
- Next: same-key/different-key Inspect overlaps and between-read agreement changes
  remain open. Design and plan remain unchanged: existing production behavior meets
  this Close case. The new test uses later completed detail reads, not timing waits,
  to establish that the obsolete response has been consumed.


## Slice 7 — same-key Inspect during status (2026-11-17)

- Extended the real CLI entry-barrier test with repeated same-key Inspect while
  status is in flight. Replacement evidence completes and agrees; exact HTTP/CLI
  order proves older unsent endpoint/basis reads drop and sends stay sequential.
  Close restores the latest Inspect focus. Repository/index/HEAD stay unchanged.
- Verification: evidence-ordering, evidence-app, and pending-app passed 4 tests
  (20.705 s); Node passed 69 tests; git diff --check passed. An initial assertion
  mistook unavailable-input explanatory text for status fields; corrected to check
  that no literal fields appear before release. No mocks or production changes.
- Next: different-key overlap and distinguishable obsolete status results remain
  open. This same-key fixture cannot distinguish the two successful status values;
  it proves scheduling, not stale-value rejection. Design and plan remain unchanged.
  No dependencies, components, CLI behavior, or Clojure changes were needed.


## Slice 7 — different-key Inspect during status (2026-11-17)

- Added real app/Chromium coverage with two CLI entry barriers. Inspect switches
  from R2 to R3 while R2 status is held. Holding replacement status proves the old
  response was consumed without displaying its distinct fields. Old unsent reads
  drop; replacement evidence agrees; Close finds the re-rendered findings control.
- Verification: evidence-ordering, evidence-app, and pending-app passed 5 tests
  (25.125 s); Node passed 69 tests; git diff --check passed. Repository/index/HEAD
  remain unchanged. The first run incorrectly compared focus with a replaced DOM
  element; the corrected assertion finds the current control by edge and location.
- Next: overlap with previously loaded evidence and an occurrence choice remains
  open, as do between-read agreement changes. This test starts without retained
  evidence. Design and plan remain unchanged; existing production behavior meets
  this case. No mocks, dependencies, components, CLI, or Clojure changes were needed.


## Slice 7 — different-key overlap with loaded evidence (2026-11-17)

- Extended the real CLI entry-barrier test to load evidence before repeating Inspect.
  The repeat keeps source and basis content; switching keys removes both immediately.
  A second barrier proves the late old response cannot restore them. Exact read
  order, replacement completion, Close focus, and repository/index/HEAD preservation
  remain checked without mocks.
- Verification: evidence-ordering passed 4 tests (11.288 s); evidence-app and
  pending-app passed 2 tests (14.447 s); Node passed 69 tests; diff check passed.
- Next: overlap with an explicit occurrence choice and between-read agreement
  changes remain open. This fixture has one basis occurrence, so it does not prove
  choice retention or removal. Design and plan remain unchanged; existing production
  behavior meets this case. No dependencies, components, CLI, or Clojure changes.


## Slice 7 — different-key overlap with occurrence choice (2026-11-17)

- Extended real CLI entry-barrier coverage with two exact retained states at the
  same revision. An explicit choice survives the same-key read while held; switching
  keys clears it immediately. The late response cannot restore it, and completed
  replacement evidence requires a new choice even for the same target and pin.
- Verification: evidence-ordering passed 5 tests (16.614 s); evidence-app and
  pending-app passed 2 tests (13.950 s); Node passed 69 tests; diff check passed.
  Exact read order and repository/index/HEAD preservation remain checked without
  mocks. No production changes, dependencies, components, or Clojure changes.
- Next: completed same-key choice retention, changed occurrence sets, and between-read
  agreement changes remain open. Design and plan remain unchanged; this is planned
  overlap evidence, not a behavior or architecture change.


## Slice 7 — completed same-key occurrence choice (2026-11-17)

- Extended real CLI entry-barrier coverage to a same-key retry with an explicit
  retained occurrence choice. The choice and exact text remain while status is
  held and after replacement reads complete. Both occurrences remain available.
- Verification: evidence-ordering passed 6 tests (19.651 s); evidence-app and
  pending-app passed 2 tests (13.885 s); Node passed 69 tests; diff check passed.
  Exact read order and repository/index/HEAD preservation are checked without mocks.
- Next: changed occurrence sets and between-read agreement changes remain open.
  Existing production behavior meets unchanged-set retention; design and plan remain
  unchanged. No dependencies, components, CLI behavior, or Clojure changes were needed.


## Slice 7 — changed occurrence set through app controls (2026-11-17)

- Added real CLI entry-barrier coverage for a same-key retry after an explicit
  choice. An external commit adds a third exact state at the same revision while
  status is held. Completion clears the old choice and text; no default is chosen,
  and a new explicit choice works. Repository/index/HEAD preservation is checked
  before and after the deliberate commit. Exact read order stays unchanged.
- Verification: evidence-ordering passed 7 tests (22.653 s); evidence-app and
  pending-app passed 2 tests (13.956 s); Node passed 69 tests; diff check passed.
  No mocks, production changes, dependencies, or Clojure changes were needed.
- Next: between-read agreement changes and remaining acceptance-6–7 checks remain
  open. False exact availability still has renderer-only evidence because successful
  CLI occurrences always supply content. Design and plan remain unchanged; existing
  production behavior meets changed-set choice removal.


## Slice 7 — between-read evidence agreement (2026-11-17)

- Added real Chromium/CLI entry-barrier checks for a commit before target read 3.
  A target revision change disagrees; a text-only same-revision commit agrees.
  Each comparison value keeps its own HEAD provenance. Current and basis text stay
  separate, and explicit same-key retry produces agreeing observations.
- Verification: evidence-agreement passed 2 tests (6.603 s); evidence-ordering and
  evidence-app passed 8 tests (31.080 s); Node passed 69 tests; diff check passed.
  Repository/index preservation is checked before and after the deliberate commit;
  exact CLI command order is checked without mocks.
- Next: remaining acceptance-6–7 Refresh, adverse prose, and semantic override
  checks remain open. Existing production behavior meets these agreement cases.
  Design and plan remain unchanged; no dependencies, components, CLI behavior,
  or Clojure changes were needed.


## Slice 7 — adverse source note beside fresh evidence (2026-11-17)

- Added real Chromium/CLI app coverage in both selector states for a committed
  adverse source note beside a fresh Depends on edge. The note stays literal,
  including markup; the viewer keeps its no-classification and no-judgment text.
- Verification: pending-app passed 2 tests (10.196 s); evidence-agreement and
  evidence-app passed 3 tests (16.255 s); Node passed 69 tests; diff check passed.
  Repository/index/HEAD preservation is checked without mocks.
- Next: Refresh and semantic override acceptance remain open. Existing production
  behavior meets this adverse-note case; design and plan remain unchanged. No
  dependencies, components, CLI behavior, or Clojure changes were needed.


## Slice 7 — full Refresh after evidence disagreement (2026-11-17)

- Added real Chromium/CLI coverage for full Refresh after a read-3 target commit.
  New evidence agrees; exact order includes model, detail, evidence, then findings.
  The test waits for final findings, not only basis completion. Repository/index/HEAD
  preservation remains checked without mocks.
- Removed an occurrence-order assumption in the existing same-revision test: choose
  the occurrence with the expected literal basis, not the last returned occurrence.
- Verification: evidence-agreement and browser-evidence-app passed 4 tests
  (20.483 s); Node passed 69 tests; git diff --check passed. Initial runs exposed
  the premature completion and occurrence-order assumptions, fixed before passing.
- Next: Refresh occurrence-choice and semantic override checks remain open. Design
  and plan remain unchanged; this verifies the existing Refresh contract. No
  production changes, dependencies, components, CLI, or Clojure changes were needed.


## Slice 7 — Refresh occurrence choice (2026-11-17)

- Added real Chromium/CLI barrier coverage for full Refresh with two retained
  occurrences and an explicit choice. While evidence status is held, chosen text
  remains under stale retained provenance and waiting text. Completion keeps the
  choice; final findings and Close focus use the replaced detail control.
- Verification: evidence-ordering and evidence-agreement passed 11 tests (39.082 s);
  Node passed 69 tests; git diff --check passed. Exact read order and repository,
  index, and HEAD preservation are checked without mocks.
- Next: semantic overrides and remaining integrated acceptance checks stay open.
  Existing production behavior meets this Refresh case. Design and plan remain
  unchanged; no dependencies, components, CLI behavior, or Clojure changes.


## Slice 7 — evidence endpoint semantic overrides (2026-11-17)

- Extended real Chromium/CLI renderer coverage for all supported source intents,
  nested detail defaults, unchanged committed fields and literal text, independent
  priority, local unsupported-intent diagnostics, and clean normal rerender.
  Sibling status and target panes stay unchanged. Overrides are direct renderer
  inputs over real reads; no browser response is replaced.
- Verification: evidence-attribution passed 1 test (1.887 s); evidence-app and
  pending-app passed 3 tests (20.105 s); Node passed 69 tests; diff check passed.
  Repository/index/HEAD preservation remains checked without mocks.
- Next: occurrence/finding semantic overrides and remaining integrated acceptance
  remain open. This slice does not complete all acceptance-7 representations.
  Design and plan remain unchanged; existing production behavior meets these
  checks. No dependencies, components, CLI, or Clojure changes were needed.


## Slice 7 — history occurrence semantic overrides (2026-11-17)

- Extended real Chromium/CLI renderer coverage for history-list and historical-text
  occurrences: both supported intents, unchanged complete text, exact revision
  navigation, independent priority, visible local fallback, and clean normal rerender.
  Sibling occurrences and owning retained provenance stay unchanged. Direct semantic
  inputs wrap real read values; no response is replaced.
- Verification: browser-history passed 1 test (1.450 s); browser-history-app and
  evidence-attribution passed 2 tests (8.057 s); Node passed 69 tests; diff check
  passed. Repository/index/HEAD preservation remains checked without mocks.
- Next: basis-occurrence and finding semantic overrides, and remaining integrated
  acceptance checks stay open. Design and plan remain unchanged; existing production
  behavior meets these checks. No dependencies, components, CLI behavior, or Clojure
  changes were needed.


## Slice 7 — basis occurrence semantic overrides (2026-11-17)

- Added real retained CLI/Chromium checks for basis occurrence intents, priority,
  fallback, complete commit-list choice, sibling/chosen-text isolation, and normal
  rerender. The first test exposed semantic fields leaking into literal metadata.
- renderBasis now accepts an optional fifth argument: per-occurrence semantic
  inputs, separate from CLI occurrences. Existing callers keep default presentation;
  semantic overrides cannot add fields to the displayed CLI metadata.
- Verification: browser-history, browser-history-app, and browser-evidence-app
  passed 3 tests (20.234 s); Node passed 69 tests; git diff --check passed.
  Repository/index/HEAD preservation is checked without mocks. No dependencies,
  components, CLI behavior, or Clojure changes were needed.
- Next: finding semantic overrides and remaining integrated acceptance remain open.
  Design and plan remain unchanged: separate presentation inputs implement their
  existing requirement, not a new product decision.


## Slice 7 — finding semantic overrides (2026-11-17)

- Structural and freshness renderers now accept optional per-item `semantics` in
  their options. Overrides affect presentation only; literal CLI fields and control
  identities stay separate. Existing callers keep their defaults.
- Real CLI/Chromium checks cover supported intents, independent priority, local
  fallback, sibling isolation, unchanged fields/navigation/Inspect, and normal
  rerender. Repository/index/HEAD preservation remains checked without mocks.
- Verification: observations, evidence-attribution, browser-app, and
  findings-freshness each passed 1 test; Node passed 69 tests; diff check passed.
  Corrected an initial test that passed priority tokens instead of priority signals.
  One mistyped discovery pattern ran zero tests; the correct module passed.
- Next: remaining integrated acceptance and evidence-fact semantic overrides remain
  open. Design and plan remain unchanged; these separate inputs implement their
  existing presentation contract. No dependencies, components, CLI behavior, or
  Clojure changes were needed.


## Slice 7 — evidence-fact semantic overrides (2026-11-17)

- renderEvidenceFacts now accepts an optional third semantic-input argument.
  Overrides affect representation and priority, not literal CLI fields, pending
  flags, or review questions. Existing callers keep the nested detail default.
- Real CLI/Chromium checks cover supported intents, independent priority, local
  fallback, unchanged HEAD siblings, and restored defaults. Repository/index/HEAD
  preservation is checked without mocks.
- Verification: evidence-attribution passed 1 test (1.968 s); evidence-app and
  pending-app passed 3 tests (21.997 s); Node passed 69 tests; diff check passed.
- Next: remaining integrated acceptance checks and evidence-limit reconciliation
  stay open. Design and plan remain unchanged; separate presentation inputs meet
  their existing contract. No dependencies, components, CLI behavior, or Clojure
  changes were needed.


## Slice 3 — combined fixed-state exclusion (2026-11-17)

- Extended real Chromium/CLI app checks with history, historical text, and all four
  evidence regions loaded together. Switching to working and back to HEAD keeps
  their exact content and provenance ready and unchanged while model reads complete.
  Exact HTTP read order excludes extra history/evidence reads in both transitions.
- Verification: pending-app passed 2 tests (14.298 s); history-app passed 1 test
  (6.586 s); Node passed 69 tests; git diff --check passed. Both adverse-note and
  pending-retirement fixtures preserve repository bytes, index, and HEAD without mocks.
- Next: integrated catalog failures and remaining acceptance checks stay open.
  Design and plan remain unchanged; existing production behavior meets state-selection
  exclusion. No dependencies, components, CLI behavior, or Clojure changes were needed.


## Slice 5 — integrated malformed-pin catalog sequence (2026-11-17)

- Added real Chromium/CLI coverage with selected detail, loaded history, and pinned
  evidence. A malformed working pin followed by Refresh fails every attempted read;
  earlier results retain separate stale provenance. Basis is skipped, history stays
  unread until Load, and stale Inspect controls remain available. Switching to HEAD
  shows requested HEAD/reported working without rereading history or evidence.
- Verification: catalog-sequence passed 1 test (4.590 s); pending-app and history-app
  passed 3 tests (20.860 s); Node passed 69 tests; git diff --check passed. Exact read
  order and repository/index/HEAD preservation are checked around the deliberate
  mutation, without mocks. No production changes or dependencies were needed.
- Next: remaining integrated failure, accessibility, safety, and handoff checks stay
  open. Design and plan remain unchanged; existing production behavior meets this
  catalog sequence. No components, CLI behavior, or Clojure code changed.

## Slice 7 — explicit unavailable occurrence choice (2026-11-17)

- Added Chromium renderer coverage for a mixed available/unavailable occurrence
  set: no default, explicit unavailable choice, removal of earlier literal text,
  preserved exact identity/full commits, and return to available text. Choices leave
  owning provenance unchanged and do not invent a read failure.
- Verification: browser-history passed 1 test (1.773 s); history-app passed 1 test
  (6.982 s); Node passed 69 tests; git diff --check passed. No mocks, production
  changes, dependencies, components, CLI behavior, or Clojure changes were needed.
- Next: remaining integrated acceptance and handoff remain open. Plan now records
  the renderer-only evidence limit: current successful CLI occurrences always have
  exact content. Design remains unchanged; this verifies its existing choice rule.


## Slice 7 — stale edge review questions (2026-11-17)

- Added real Chromium/CLI app checks for stale Depends on and Addresses edges in
  both selector states. Each shows its own informational question, unchanged pinned
  basis, advanced committed target, agreeing read values, and no viewer judgment.
- Verification: pending-app passed 4 tests (27.961 s); evidence-app and
  evidence-attribution passed 2 tests (11.457 s); Node passed 69 tests; diff check
  passed. Repository/index/HEAD preservation is checked without mocks.
- Next: remaining integrated acceptance and handoff remain open. Design and plan
  remain unchanged; existing production behavior meets these acceptance-6 cases.
  No dependencies, components, CLI behavior, or Clojure changes were needed.


## Slice 7 — pending source pin disagreement (2026-11-17)

- Added real Chromium/CLI app coverage in both selector states for an uncommitted
  source pin change from revision 1 to retained revision 2. Working status is
  pending; HEAD source keeps its old pin; basis uses the working pin; agreement
  disagrees. Fixed-state exclusion and repository/index/HEAD preservation still hold.
- Verification: pending-app, evidence-agreement, and evidence-app passed 9 tests
  (55.269 s); Node passed 69 tests; git diff --check passed. The initial assertion
  expected fresh status; corrected to the CLI's pending status for changed endpoints.
- Next: combined acceptance-6–7 completion and remaining integrated acceptance
  stay open. Design and plan remain unchanged; existing production behavior meets
  this pending-pin case. No mocks, dependencies, components, CLI behavior, or
  Clojure changes were needed.


## Slice 7 — startup known-conflict evidence (2026-11-17)

- Added real Chromium/service/CLI coverage with startup conflict input. Structural
  and HEAD endpoint reads succeed while freshness and evidence status display
  known-conflict. Agreement stays incomplete; basis has no invented read or text.
  Exact request order proves resolve is skipped. Repository/index/HEAD and the
  external conflict file remain unchanged. No mocks or production changes.
- Verification: conflict-app passed 1 test (2.127 s); evidence-agreement passed
  3 tests (10.615 s); Node passed 69 tests; git diff --check passed. An initial
  assertion used the successful-read label; corrected to Reported state for failure.
- Next: combined acceptance-6–7 completion and integrated acceptance remain open.
  Design and plan remain unchanged; this supplies their required startup-conflict
  evidence. No dependencies, components, CLI behavior, or Clojure changes.


## Slice 7 — full Refresh with removed pin (2026-11-17)

- Extended real Chromium/CLI app coverage from same-key Inspect to full Refresh
  after working pin removal. Earlier basis text and retained provenance stay stale;
  the no-pin reason remains, new endpoint reads complete, and agreement disagrees.
  Exact request order proves resolve is skipped. Repository/index/HEAD stay unchanged
  around the deliberate fixture changes. No mocks or production changes.
- Verification: evidence-app passed 1 test (11.277 s); evidence-agreement passed
  3 tests (10.744 s); Node passed 69 tests; git diff --check passed.
- Next: combined acceptance-6–7 reconciliation and integrated acceptance remain
  open. Design and plan remain unchanged; this verifies their explicit Refresh
  case. No dependencies, components, CLI behavior, or Clojure changes were needed.

## Slice 7 — combined evidence acceptance run (2026-11-17)

- Ran all evidence modules together: 20 real Chromium/CLI tests passed (92.825 s).
  History passed 2 tests; observations passed 1 test; Node passed 69 tests.
  Added evidence-acceptance.md to map acceptance clauses to executed modules and
  distinguish feature evidence from remaining safety and semantic obligations.
- Next: reconcile overview/cross-representation coverage in slice 3 and verify
  no-write/no-confirmation in slice 8 before closing acceptance 6–7. The checklist
  now separates the completed combined run from those remaining checks. Design
  remains unchanged; plan links the evidence map. No production changes, mocks,
  dependencies, components, CLI behavior, or Clojure changes were needed.


## Slice 3 — neighborhood semantic overrides (2026-11-17)

- renderDetail now accepts optional overviewSemantics for the node-owned center.
  Fallback diagnostics use the containing HTML section, not an HTML paragraph
  inside SVG. Overrides leave identity labels, detail, relationships, and provenance
  unchanged. Normal callers retain overview intent and low priority.
- Verification: observations and neighborhood passed 2 real Chromium/CLI tests
  (12.096 s); Node passed 69 tests; git diff --check passed. Repository/index/HEAD
  preservation remains checked without mocks. No dependencies or Clojure changes.
- Next: reconcile cross-representation coverage and remaining integrated acceptance.
  Design and plan remain unchanged; direct inputs meet their existing semantic
  contract. No new component or project decision was needed.


## Slice 3 — cross-representation identity in both states (2026-11-17)

- Extended real Chromium/CLI app checks to compare list, detail, and overview ID,
  revision, lifecycle, and pending values in both selected states. Normal intents,
  owning observations, and absence of fallback are checked across five fixtures.
- Verification: pending-app passed 5 tests (35.364 s); observations passed 1 test
  (3.490 s); Node passed 69 tests; diff check passed. Repository/index/HEAD
  preservation remains checked without mocks. An initial assertion treated the
  boolean pending field as a map; corrected to use pending_states before passing.
- Next: focused slice-3 browser-state reconciliation and integrated safety checks
  remain open. The evidence map now records cross-representation coverage; design
  and approach are unchanged. No production changes, dependencies, components,
  CLI behavior, or Clojure changes were needed.


## Slice 3 — focused scheduling and state regression (2026-11-17)

- Updated five task-014 HTTP-response ordering tests for explicit state URLs,
  serial replacement reads, and regional completion/error displays. Initial failures
  exposed obsolete test assumptions, not a production change.
- Verification: all ordering modules passed 21 tests (64.175 s); app, observations,
  and pending-app passed 7 tests (42.523 s); Node passed 69 tests; diff check passed.
  Real CLI/HTTP/browser reads remain in use without mocks.
- Slice 3 is complete. Next: slice-5 Inspect reconciliation, slice-7 safety boundary,
  and slice-8 integrated checks. Task-014 empty/change/keyboard assertion updates
  remain in slice 9. Design is unchanged; plan and evidence map record the adjusted
  test procedure. No dependencies, production, components, or Clojure changes.


## Slice 5 — retained findings Inspect reconciliation (2026-11-17)

- Extended real Chromium/CLI coverage to Inspect a retained finding after a whole
  freshness-stream failure. A new failed status cannot reuse old stream evidence;
  HEAD endpoints complete, basis is skipped, stream provenance stays unchanged,
  and Close restores the retained control. Exact reads and repository/index/HEAD
  preservation hold without mocks.
- Verification: findings-freshness, findings-evidence, and catalog-sequence passed
  3 tests (10.802 s); Node passed 69 tests; diff check passed. Slice 5 is complete.
- Next: slice-8 safety and integrated acceptance remain open before slice-7 closure.
  Design and approach remain unchanged; plan links this reconciliation evidence.
  No production, dependency, component, CLI, or Clojure changes were needed.


## Slice 8 — integrated ordering reconciliation (2026-11-17)

- Audited the existing real CLI entry-barrier and history-app tests against each
  acceptance-8 ordering clause; added the clause-to-test map to evidence-acceptance.md.
  No missing ordering case required a new test or production change.
- Verification: app ordering, history ordering, evidence ordering, and history-app
  passed 15 tests (59.624 s); Node passed 69 tests; diff check passed. No mocks or
  skips. Repository/index/HEAD preservation remains checked by these modules.
- Next: regional failure coverage is the next slice-8 item. Ordering completion does
  not establish error-code coverage or the later targeted mutation checks. Design
  remains unchanged; plan and steps now distinguish this completed reconciliation.
  No dependencies, components, CLI behavior, or Clojure changes were needed.


## Slice 8 — regional failure regression (2026-11-17)

- Updated task-014 failure tests to the regional retention contract: all five model
  regions keep their own stale content/provenance, distinguish CLI from service
  failures, and recover only on explicit Refresh. Added removed startup conflict
  input coverage for invalid-conflict. No responses are substituted.
- Verification: browser-failures passed 6 tests (21.822 s); Node passed 69 tests;
  git diff --check passed. Repository/index/HEAD preservation remains checked.
- Next: initial failures, history/evidence error-code coverage, and incompatible
  output remain open. Design is unchanged; plan and checklist state this evidence
  limit. No production changes, dependencies, components, CLI behavior, or Clojure
  changes were needed.


## Slice 8 — initial graph and findings failures (2026-11-17)

- Extended real Chromium/service failure coverage to page-open graph, structural,
  and freshness reads for six dependency failures. Each region shows its error,
  only actual CLI provenance, and no retained result; explicit Refresh recovers.
  The existing fixture controls cause failures before iframe navigation. No read
  response is substituted. Repository/index/HEAD preservation remains checked.
- Verification: browser-failures passed 7 tests, including six initial-failure
  subcases (34.117 s); Node passed 69 tests; git diff --check passed.
- Next: initial detail failures, history/evidence error-code coverage, and
  incompatible-output reconciliation remain open. Design is unchanged; plan and
  steps record this evidence limit. No production, dependency, component, CLI,
  or Clojure changes were needed.


## Slice 8 — initial detail failures (2026-11-17)

- Added real Chromium/service/CLI coverage for first detail-node/status reads under
  six dependency failures. Both regions show only actual failure provenance and no
  retained result; graph/findings observations stay unchanged. Dependency restoration
  alone does not retry; explicit Refresh supplies the definition and ready states.
- Verification: browser-failures passed 8 tests, including six initial-detail
  subcases (48.009 s); Node passed 69 tests; git diff --check passed. Repository,
  index, and HEAD preservation remain checked without mocks.
- Next: history/evidence error-code coverage and incompatible-output reconciliation
  remain open. Design is unchanged; plan and checklist record this coverage. No
  production changes, dependencies, components, CLI, or Clojure changes were needed.


## Slice 8 — history-list dependency failures (2026-11-17)

- Added real Chromium/service/CLI checks for initial and retained history-list
  failures under six dependency failures. Only actual failure provenance appears;
  earlier occurrences keep stale retained provenance. Model observations stay
  unchanged, and dependency restoration requires explicit Load to recover.
- Verification: browser-failures passed 9 tests, including 12 new history subcases
  (75.232 s); Node passed 69 tests; git diff --check passed. Repository/index/HEAD
  preservation remains checked without mocks.
- Next: historical-text/evidence error-code coverage and incompatible-output
  reconciliation remain open. Design is unchanged; plan and steps record this
  evidence limit. No production changes, dependencies, components, CLI behavior,
  or Clojure changes were needed.


## Slice 8 — historical-text dependency failures (2026-11-17)

- Added real Chromium/service/CLI checks for initial and retained historical-text
  failures under six dependency failures. Actual failure provenance stays separate
  from stale retained text. Model and history-list observations stay unchanged;
  dependency restoration requires explicit revision selection to recover.
- Verification: browser-failures passed 10 tests (106.141 s), including 12 new
  historical-text subcases; Node passed 69 tests; git diff --check passed.
  Repository/index/HEAD preservation remains checked without mocks.
- Next: evidence error-code coverage and incompatible-output reconciliation remain
  open. Design is unchanged; plan and steps record this coverage. No production,
  dependency, component, CLI behavior, or Clojure changes were needed.


## Slice 8 — evidence dependency failures (2026-11-17)

- Added real Chromium/service/CLI checks for initial and retained evidence status,
  source, and target failures under six dependency failures. Failed status cannot
  reuse retained agreement inputs. Basis is skipped: earlier text keeps stale
  provenance, and first inspection invents no basis read. Model observations stay
  unchanged; dependency restoration requires explicit Inspect to recover.
- Verification: browser-failures passed 11 tests (148.460 s), including 12 new
  evidence subcases; Node passed 69 tests; git diff --check passed. Repository,
  index, and HEAD preservation remain checked without mocks.
- Next: failures during conditional basis reads and incompatible-output remain
  open. Design is unchanged; plan and checklist record this coverage limit. No
  production, dependency, component, CLI behavior, or Clojure changes were needed.


## Slice 8 — conditional basis disconnection (2026-11-17)

- Added real Chromium/service/CLI checks that disconnect only resolve requests.
  Initial and retained basis failures leave successful status and endpoints ready
  and agreement unchanged. Earlier basis text keeps stale provenance; restoration
  alone does not retry. Explicit Inspect recovers. Model observations, repository
  bytes, index, and HEAD remain unchanged. No responses are substituted.
- Verification: basis-disconnection and model-disconnection tests passed (2 tests,
  11.134 s); Node passed 69 tests; git diff --check passed. An initial assertion
  expected status fields in a pre element; corrected to check displayed content.
- Next: other conditional basis failure codes and incompatible-output reconciliation
  remain open. Design is unchanged; plan and steps record this limited coverage.
  No production changes, dependencies, components, CLI, or Clojure changes.


## Slice 8 — conditional basis writer-busy (2026-11-17)

- Added real Chromium/service/CLI checks that acquire the operation lock at resolve
  admission. Initial and retained basis failures leave status, endpoints, and
  agreement intact; only explicit Inspect recovers. Repository/index/HEAD remain
  unchanged. No response substitution or production changes were needed.
- Verification: basis-busy, basis-disconnection, and model-busy passed 3 tests
  (17.862 s); Node passed 69 tests; git diff --check passed. Initial assertions
  expected a read state; the actual pre-read CLI error reports null state/scope.
  Retained provenance is the last disclosure, after failure provenance.
- Next: other conditional basis failure codes and incompatible-output reconciliation
  remain open. Design is unchanged; plan and checklist record the added coverage.
  No dependencies, components, CLI behavior, or Clojure changes were needed.


## Slice 8 — conditional basis recovery-required (2026-11-17)

- Added real Chromium/service/CLI checks that create an unfinished journal at
  resolve admission. Initial and retained basis failures leave status, endpoints,
  and agreement intact. Failure provenance reports null state; earlier basis text
  stays stale. The journal stays unchanged, and only explicit Inspect recovers.
- Verification: basis recovery-required, basis busy, and model recovery-required
  passed 3 tests (17.464 s); Node passed 69 tests; git diff --check passed.
  Repository/index/HEAD preservation remains checked without mocks.
- Next: other conditional basis failure codes and incompatible-output reconciliation
  remain open. Design is unchanged; plan and steps record this coverage. No
  production changes, dependencies, components, CLI, or Clojure changes were needed.


## Slice 8 — conditional basis service failures (2026-11-17)

- Added real Chromium/service/CLI checks for unavailable CLI and timeout at resolve
  admission, with initial and retained basis results. Successful status/endpoints
  and agreement stay intact. Service failures invent no CLI provenance; earlier
  text stays stale, and only explicit Inspect recovers. Repository/index/HEAD
  preservation remains checked without mocks.
- Verification: basis service failures, recovery-required, and disconnection passed
  3 tests (30.813 s), including four new service-failure subcases; Node passed
  69 tests; git diff --check passed.
- Next: conditional basis invalid-conflict and incompatible-output reconciliation
  remain open. Design is unchanged; plan and steps record this coverage. No
  production changes, dependencies, components, CLI, or Clojure changes were needed.


## Slice 8 — conditional basis invalid-conflict (2026-11-17)

- Added real Chromium/service/CLI checks for a startup conflict file removed at
  resolve admission, with initial and retained basis results. Status/endpoints and
  agreement stay ready; failure provenance reports null state. Earlier text stays
  stale, and only explicit Inspect recovers. Repository/index/HEAD stay unchanged.
- Verification: basis invalid-conflict passed 1 test (7.590 s); basis service
  failures and model invalid-conflict passed 2 tests (17.857 s); Node passed
  69 tests; git diff --check passed. No mocks or production changes were needed.
- Next: incompatible-output and final failure-coverage reconciliation remain open.
  Design is unchanged; plan and steps record this coverage. No dependencies,
  components, CLI behavior, or Clojure changes were needed.


## Slice 8 — incompatible error envelope contracts (2026-11-17)

- Added pure contract checks over real CLI invalid-conflict results for graph,
  validate, both status forms, working/HEAD nodes, history, and resolve. Mixed
  success/error payloads, changed format/effect/scope, malformed error detail, and
  exit-status mismatch raise IncompatibleOutput. Repository/index/HEAD stay unchanged.
- Verification: contract and process modules passed 35 tests (21.399 s); Node
  passed 69 tests; git diff --check passed. No mocks or substituted responses.
- Next: browser incompatible-output and final failure-coverage reconciliation remain
  open. These checks prove rejection at the pure boundary, not regional browser
  recovery. Design remains unchanged; plan and steps state this evidence limit.
  No production, dependency, component, CLI, or Clojure changes were needed.


## Slice 8 — browser incompatible output (2026-11-17)

- Added browser coverage through a test-owned entry point that runs the real CLI
  with --help. Its successful non-JSON output reaches the production decoder;
  no stdout or HTTP response is replaced. Initial and retained model, history,
  historical-text, evidence, and conditional-basis regions retain only actual
  provenance, mark earlier content stale, and recover on explicit action.
- Verification: incompatible-output passed 1 test with 11 regional subcases
  (31.010 s); basis invalid-conflict and contract modules passed 18 tests
  (16.587 s); Node passed 69 tests; git diff --check passed.
- Next: final failure-coverage reconciliation remains open. Browser evidence covers
  non-JSON rejection; malformed envelope variants retain pure contract evidence.
  Design remains unchanged. No production changes, dependencies, components, CLI
  behavior, or Clojure changes were needed.


## Slice 8 — conditional basis catalog mismatch (2026-11-17)

- Reconciliation found missing catalog-error coverage at conditional resolve admission.
  Added real Chromium/CLI initial and retained-basis cases: requested retained/reported
  working, unchanged successful agreement inputs, stale earlier text, preserved malformed
  index, and explicit Inspect recovery. No mocks or production changes were needed.
- Verification: failures, catalog sequence, and history app passed 20 tests (234.628 s);
  Node passed 69 tests; git diff --check passed. Repository/index/HEAD preservation
  remains checked around deliberate fixture mutation and restoration.
- Next: reconcile initial catalog failures in remaining regions before closing the
  failure item. Design is unchanged; plan, checklist, and evidence map record this
  limit. No dependencies, components, CLI behavior, or Clojure changes were needed.


## Slice 8 — regional catalog failure reconciliation (2026-11-17)

- Added real Chromium/CLI catalog failures for nine initial/retained model, detail,
  history, historical-text, and evidence cases. A malformed index reaches the real
  CLI; every failed region reports working state. Earlier results keep their own
  provenance; restoration requires explicit action. Repository/index/HEAD stay
  unchanged after fixture restoration. No responses are replaced.
- Verification: catalog failures passed 1 test with nine subcases (23.880 s);
  conditional basis catalog and catalog-sequence passed 2 tests (11.870 s); Node
  passed 69 tests; git diff --check passed. No mocks or production changes.
- Regional failure reconciliation is complete. Next: slice-8 safety checks, then
  accessibility, preservation, offline, and targeted mutations. Design is unchanged;
  plan and steps record the coverage. No dependencies, components, CLI behavior,
  or Clojure changes were needed.


## Slice 8 — hostile retained text (2026-11-17)

- Extended the real CLI/HTTP/Chromium hostile-content scenario to history and
  historical text, with exact revision 9007199254740993. Literal HTML and Markdown
  create no active elements or external page requests. Updated old task-014
  failure assertions to regional stale retention and separate provenance.
- Verification: hostile browser passed 1 test (4.026 s); history-app and HTTP
  policy passed 7 tests (6.725 s); Node passed 69 tests; diff check passed.
  Repository/index/HEAD preservation remains checked without mocks.
- Next: remaining safety checks, including evidence-pane hostile content and the
  no-write/no-confirmation boundary, stay open. Design is unchanged; plan and
  checklist record this bounded coverage. No production changes, dependencies,
  components, CLI behavior, or Clojure changes were needed.


## Slice 8 — hostile evidence text (2026-11-17)

- Extended real CLI/HTTP/Chromium hostile-content coverage to source, current
  target, and retained basis panes. Markup stays literal; revision and pin
  9007199254740993 display exactly and agree. Page-request monitoring includes
  evidence reads and finds no external requests. Repository/index/HEAD stay unchanged.
- Verification: hostile browser passed 1 test (4.688 s); evidence-app and HTTP
  policy passed 7 tests (11.542 s); Node passed 69 tests; diff check passed.
- Next: injection/read-only boundary reconciliation and remaining integrated safety
  checks stay open. Design is unchanged; existing production behavior meets this
  case. No mocks, production changes, dependencies, components, CLI behavior, or
  Clojure changes were needed.


## Slice 8 — new-read injection and write-route rejection (2026-11-17)

- Added live HTTP checks for invalid IDs, revisions, states, and extra parameters
  across the new reads. A closed real runner distinguishes early rejection from
  process admission; valid requests reach the runner and return 503. Write-route
  attempts return 404 for GET and 405 for mutation methods. Repository/index/HEAD
  remain unchanged. No mocks or production changes were needed.
- Verification: HTTP, HTTP policy, and browser policy passed 17 tests (12.936 s);
  Node passed 69 tests; git diff --check passed.
- Next: confirmation-control and complete provenance reconciliation remain open,
  followed by accessibility, preservation, offline, and mutation checks. Design
  is unchanged; plan and checklist record this bounded safety evidence. No new
  dependencies, components, CLI behavior, or Clojure changes were needed.


## Slice 8 — loaded read-only control boundary (2026-11-17)

- Extended real CLI/HTTP/Chromium hostile-content coverage with loaded exploration,
  history, and evidence controls: no judgment/write controls, confirmation inputs,
  submission forms, or editable content. All observed API requests use fixed read
  routes and GET without write payloads, including failure and recovery phases.
- Verification: hostile browser passed 1 test (5.624 s); HTTP/browser policy passed
  8 tests (3.698 s); Node passed 69 tests; git diff --check passed. Repository/index/
  HEAD preservation remains checked without mocks. No production changes were needed.
- Next: complete provenance reconciliation remains open before safety and slice-7
  closure. These checks cover the loaded scenario, not every possible UI state.
  Design remains unchanged; plan and steps record this bounded evidence. No new
  dependencies, components, CLI behavior, or Clojure changes were needed.


## Slice 8 — complete provenance reconciliation (2026-11-17)

- Added real CLI/HTTP/Chromium disclosure checks for eight read shapes: exact
  repository, HEAD, scope, pending, load time, diagnostics, and visible state.
  Full occurrence commit lists remain covered by the history renderer tests.
- Verification: observations, history, hostile, HTTP-policy, and browser-policy
  passed 11 tests (16.211 s); Node passed 69 tests; diff check passed. Initial run
  exposed shadowing by later dynamic imports in the test; removed redundant imports.
- Safety and acceptance-6–7 reconciliation are complete; evidence-acceptance.md
  records bounded coverage. Next: basic accessibility, then remaining slice-8 checks.
  Design is unchanged. No mocks, production changes, dependencies, components,
  CLI behavior, or Clojure changes were needed.


## Slice 8 — keyboard regional-status reconciliation (2026-11-17)

- Updated existing real Chromium keyboard checks for regional loading/failure text,
  retained detail, explicit-state URLs, and final queue completion. Actual accessibility
  tree checks retain polite status semantics without requiring obsolete status counts.
  Increased bounded Tab traversal for the added controls; browser exit now completes
  before profile cleanup. No mocks or production changes were needed.
- Verification: keyboard and observations passed 2 tests (11.294 s); Node passed
  69 tests; diff check passed. An initial selector did not exist; restored the real
  relationship button selector. Repository/index/HEAD preservation remains checked.
- Next: new-control keyboard labels/focus and narrow layouts remain open. This is
  existing exploration coverage, not acceptance-10 completion. Design is unchanged;
  plan and checklist state this limit. No dependencies, components, CLI behavior,
  or Clojure changes were needed.


## Slice 8 — keyboard retained reads and evidence (2026-11-17)

- Extended real Chromium keyboard coverage to history Load, revision selection,
  full commit disclosure, evidence Inspect, and target selection. Close restores
  focus to the original detail control and to its replacement in target detail.
  The fixture now uses a pinned Depends on edge instead of Refines. No DOM clicks,
  mocks, or substituted responses are used; repository/index/HEAD stay unchanged.
- Verification: keyboard passed 1 test (8.483 s); history-app and evidence-app
  passed 2 tests (18.885 s); Node passed 69 tests; diff check passed.
- Next: remaining control labels/keyboard paths, findings Close fallback, and
  narrow layouts need reconciliation before acceptance 10 is complete. Design
  remains unchanged; plan and steps record this bounded evidence. No production
  changes, dependencies, components, CLI behavior, or Clojure changes were needed.


## Slice 8 — new-control accessible names and focus (2026-11-17)

- Extended real Chromium checks for selector, history, Inspect, and evidence-control
  names in the accessibility tree, plus visible keyboard focus for state/facet
  selectors, clear filters, and both endpoint controls. Repository/index/HEAD
  preservation remains checked without mocks.
- Verification: keyboard and observations passed 2 tests (13.479 s); Node passed
  69 tests; diff check passed. The initial revision-name assertion ran after
  navigation had cleared history; moved it to the loaded history state.
- Next: remaining keyboard activation, findings Close fallback, and narrow-layout
  checks remain open. Design is unchanged; plan and steps state the coverage limit.
  No production changes, dependencies, components, CLI, or Clojure changes.


## Slice 8 — keyboard findings Close fallback (2026-11-17)

- Extended real Chromium keyboard coverage to findings Inspect, category selection,
  and reset. Close returns to the current opener or the findings stream when the
  category hides that opener. Filtering keeps loaded evidence intact; Close clears it.
- Verification: keyboard and findings-evidence passed 2 tests (12.442 s); Node
  passed 69 tests; git diff --check passed. Repository/index/HEAD preservation
  remains checked without mocks.
- Next: remaining keyboard activation and narrow-layout reconciliation stay open.
  Design is unchanged; plan and checklist record this bounded evidence. No production
  changes, dependencies, components, CLI behavior, or Clojure changes were needed.


## Slice 8 — keyboard Clear all filters (2026-11-17)

- Added real Chromium keyboard coverage for Clear all filters with active search:
  the full list returns, all filter values are empty, and model observations remain
  unchanged. Repository/index/HEAD preservation remains checked without mocks.
- Verification: keyboard and observations passed 2 tests (17.228 s); Node passed
  69 tests; git diff --check passed. No production changes were needed.
- Native-select activation attempts timed out because the DevTools key sequences
  left the value unchanged on macOS Chromium. Removed these unsuccessful assertions;
  a focused follow-up remains open, not a product defect or human blocker.
- Next: native-select activation and narrow-layout reconciliation remain open.
  Design is unchanged; plan and steps record the evidence limit. No dependencies,
  components, CLI behavior, or Clojure changes were needed.


## Slice 8 — native-select input investigation (2026-11-17)

- Tried DevTools character input, Space/type-ahead/Enter, and raw arrow input
  with macOS native key codes against the focused state selector. All three
  left working selected. Removed the unsuccessful assertions; no product defect
  or human blocker is established. No DOM change events or mocks were introduced.
- Verification after removal: keyboard and observations passed 2 tests (13.949 s);
  Node passed 69 tests; git diff --check passed. Production and tests are unchanged.
- Next: investigate native popup handling or a different real browser input path.
  The native-select item remains open. Design is unchanged; plan and steps retain
  the failed-input evidence to avoid repeating it. No dependencies or Clojure changes.


## Slice 8 — focus emulation and headed input investigation (2026-11-17)

- Focus emulation with Home/End left the native state selector unchanged. Headed
  Chromium with focus emulation and Arrow/Enter also left it unchanged; a headed
  Space/Arrow/Enter run timed out. Removed the experimental changes. These results
  do not establish a product defect or complete native-select acceptance.
- Verification after removal: keyboard and observations passed 2 tests (14.272 s);
  Node passed 69 tests; git diff --check passed. No production or test changes remain.
- Next: native popup handling still needs investigation. Do not repeat these input
  paths as if untested. Design remains unchanged; plan and steps retain this evidence
  limit. No mocks, dependencies, components, CLI, or Clojure changes were needed.


## Slice 8 — narrow retained and evidence layout (2026-11-17)

- Extended real Chromium/HTTP/CLI layout coverage at 320 CSS pixels to selects,
  expanded history commits, historical text, and source/current/basis evidence.
  Long IDs, large exact revisions, and complete literal text remain available.
- The test exposed page overflow from full commit lists. CSS now wraps list items,
  disclosure labels, and evidence headings; selects share the control width limit.
- Verification: layout and keyboard passed 2 tests (13.275 s); Node passed 69
  tests; git diff --check passed. Repository/index/HEAD preservation is checked
  without mocks. No dependencies, components, CLI, or Clojure changes were needed.
- Next: native-select keyboard activation and final accessibility reconciliation
  remain open, followed by preservation, offline, mutations, and handoff. Design
  is unchanged; this fixes its existing narrow-layout requirement.


## Slice 8 — ordinary and linked worktree preservation (2026-11-17)

- Added real HTTP/CLI preservation coverage for graph, node, validate, both status
  forms in working and HEAD states, plus retained history and resolve. Both
  ordinary and linked worktrees contain distinct staged, unstaged, and untracked
  bytes. Exact worktree bytes, index bytes/entries, and HEAD remain unchanged.
  This oracle does not compare all Git metadata or prohibit the documented lock.
- Verification: `python3 -m unittest tests.test_systura_viewer_preservation
  tests.test_systura_viewer_http` passed 10 tests (13.592 s);
  `node --test viewer/tests/*.test.mjs` passed 69 tests; `git diff --check` passed.
  Python 3.14.6, Node v26.12.0, Git 2.56.0. The initial test omitted required
  same-origin metadata; corrected the test request, not the production policy.
- Native-select activation remains open; no new input experiment establishes
  acceptance. Completed the independent preservation check instead. Next: native
  popup input, final accessibility reconciliation, bounded offline coverage, and
  mutations. Existing offline smoke assertions still use the task-014 graph-status
  text and need regional observation checks before reuse. Design is unchanged.
  No mocks, dependencies, production components, CLI, or Clojure changes.


## Slice 8 — bounded offline new reads (2026-11-17)

- Updated the repository smoke check for regional observations, retained history,
  exact historical text, pinned KAOS-D2 evidence, Refresh, and HEAD selection.
  Route/state checks cover every new read. Real CLI/HTTP/Chromium runs under the
  existing macOS network policy; IPv4 and IPv6 external controls return EPERM.
- Verification: isolated repository scenario passed twice, including the final
  route/state assertions; Node passed 69 tests; diff check passed. Worktree bytes,
  index bytes/entries, and HEAD remain unchanged. Page requests stay local; browser
  background silence is not claimed. Use PYTHONDONTWRITEBYTECODE=1 PYTHONPATH=.
  CHROMIUM="$PWD/viewer/tests/offline-chromium-macos.sh" with sandbox-exec -f
  viewer/tests/offline-macos.sb python3 viewer/tests/repository_offline.py.
- Initial runs exposed test assumptions: CLI-D1 has no pin, and successful regional
  provenance says Read state, not Requested state. Corrected the scenario; no
  production changes or mocks. The longer bounded timeout accommodates real history.
- Next: native-select activation, accessibility reconciliation, targeted mutations,
  and handoff remain open. Design is unchanged; no dependencies, components, CLI,
  or Clojure changes were needed.


## Slice 8 — targeted mutation detection (2026-11-17)

- Temporarily replaced the app Refresh handler with a no-op. The real app ordering
  Refresh test failed with `CLI entry barrier` (16.197 s), proving a new read is
  required rather than an unchanged display. Restored app.mjs byte-for-byte.
- Temporarily omitted freshness from Refresh/state planning. The same browser test
  failed on its barrier timeout (16.827 s); the pure changes suite also failed three
  exact read-list assertions that identify missing freshness. Restored changes.mjs.
- Temporarily removed finishRegion's generation/loading guard. The real app ordering
  selection test failed with `obsolete detail never displayed` (1.940 s).
  Restored regions.mjs. No mutations, mocks, or production changes remain.
- Verification after restoration: app-ordering and driver-ordering passed 4 tests
  (7.980 s); Node passed 69 tests; git diff --check passed. Existing tests detect
  all three faults, so no additional tests were needed. Design is unchanged.
- Next: native-select keyboard activation and accessibility reconciliation remain
  open before slice-8 completion; slice-9 regression and handoff also remain.
  No dependencies, components, CLI behavior, or Clojure changes were needed.


## Slice 9 — empty and external-change regression (2026-11-17)

- Updated task-014 browser assertions for regional provenance, explicit-state graph
  barriers, asynchronous loading, and selection text. Refresh checks wait for new
  detail provenance or a changed empty-model observation, not retained content.
- Verification: empty, changes, and app-ordering passed 4 tests (12.286 s); Node
  passed 69 tests; git diff --check passed. Initial runs exposed obsolete assertions;
  one additional module name was incorrect and was corrected before the passing run.
  Real Chromium/HTTP/CLI and repository preservation checks remain in use, without mocks.
- Completed this independent regression item while native-select activation remains
  open. Next: accessibility reconciliation, full regression, and model/documentation
  handoff. Design is unchanged; no production changes, dependencies, components,
  CLI behavior, or Clojure changes were needed.

## Slice 9 — full regression reconciliation (2026-11-17)

- Full regression exposed a task-014 renderer fixture missing pending fields now
  used by the neighborhood view. Added contract-valid pending inputs; production
  is unchanged. No mocks, dependencies, components, CLI, or Clojure changes.
- Verification: foreground Python discovery passed 412 tests (759.327 s); Node
  passed 69 tests; launcher/renderer focused run passed 6 tests. Versions and
  acceptance-1–12 evidence limits are in evidence-acceptance.md.
- The initial background-shell run caused four SIGINT shutdown timeouts: the
  subprocesses inherited ignored SIGINT. Foreground focused and full runs pass.
  Run future full regressions in the foreground, not with shell `&`.
- Next: native-select activation and accessibility reconciliation, then Systura
  decisions and documentation handoff. Design is unchanged; plan and steps now
  record completed full regression without claiming remaining acceptance.


## Slice 9 — viewer usage documentation (2026-11-17)

- Updated the README for selected states, facets, findings, history, evidence,
  regional retention, explicit retry, and startup conflict paths. Removed obsolete
  task-014 claims that history is absent and detail clears during Refresh.
- Verification: launcher passed 5 tests (0.888 s); launcher help matches documented
  options; README relative links resolve; git diff --check passed. Full regression
  counts are attributed to the earlier recorded run, not rerun for this prose slice.
- Next: native-select activation/accessibility and Systura/project documentation
  handoff remain open. Design is unchanged; no production, tests, dependencies,
  components, CLI behavior, or Clojure changes were needed.

## Slice 9 — architecture and status documentation (2026-11-17)

- Updated Ramora, viewer-model status, integration read/remaining-work sections,
  and the concise working-state snapshot for the implemented read-only features.
  Clarified that write-token rejection is a future obligation, not current behavior.
  Removed completed comparison-layout/occurrence-choice work from open design items.
- Verification: launcher passed 5 tests (0.911 s); relative file links in all four
  project documents resolve; git diff --check passed. This prose-only slice does
  not rerun or enlarge the recorded full regression evidence.
- Next: native-select activation, final accessibility reconciliation, eight-choice
  Systura decision handoff, and final record/link validation remain open. No definition,
  reviewed pin, production code, dependency, or component changed. Design remains
  unchanged; plan and checklist now reflect completed documentation work. Clojure
  standards required no code changes; verification used real processes without mocks.


## Slice 8 — native selector target activation investigation (2026-11-17)

- Tested Alt+ArrowDown/Tab and explicit Target.activateTarget plus Page.bringToFront
  before Space/ArrowDown/Enter/Tab. Both real Chromium runs left working selected.
  Removed experimental assertions and restored the test byte-for-byte. No product
  defect or human blocker is established; native-select acceptance remains open.
- Verification after restoration: keyboard and observations passed 2 tests
  (13.285 s); Node passed 69 tests; git diff --check passed. No mocks, production
  changes, dependencies, components, CLI, or Clojure changes were needed.
- Next: investigate native popup event handling rather than repeating these target
  activation paths. Accessibility reconciliation and Systura handoff remain open.
  Design is unchanged; plan and steps record the additional evidence limit.


## Slice 8 — native selector keyboard activation (2026-11-17)

- Real Chromium key/character events now select both model states and all three
  facets. Type-ahead matches visible labels: `c` selects Committed (HEAD), not
  `h` for the internal value. No popup flags, DOM changes, or mocks are needed.
- Facet activation preserves regional observations; keyboard Clear all filters
  resets the selected facets and search. The Python wrapper requires the new
  success marker. Design and dependencies are unchanged; no Clojure code changed.
- Verification: keyboard and observations passed 2 tests (14.988 s); Node passed
  69 tests with no skips; git diff --check passed. Earlier character `h` and
  external-popup-feature experiments failed and were removed.
- Next: reconcile the remaining acceptance-10 controls/panes, then complete the
  eight-choice Systura handoff and final record/link validation. This closes the
  native-select item only, not all accessibility or task acceptance.


## Slice 8 — keyboard evidence source navigation (2026-11-17)

- Reconciliation found that Select source had name/focus checks but no keyboard
  activation check. Added real Chromium navigation from target to source, a new
  detail observation, retained evidence, Close focus, and Back traversal. Kept the
  existing target-detail Close check. No mocks or production changes were needed.
- Verification: keyboard and observations passed 2 tests (16.451 s); Node passed
  69 tests with no skips; git diff --check passed. Repository/index/HEAD
  preservation remains checked. Design is unchanged; no dependencies, components,
  CLI behavior, or Clojure changes were needed.
- Next: reconcile occurrence-choice keyboard coverage and remaining acceptance-10
  evidence before closing accessibility; Systura handoff remains open.


## Slice 8 — keyboard retained occurrence choice (2026-11-17)

- Added real Chromium/HTTP/CLI coverage for two retained meanings of R2@1.
  Neither is selected by default. Keyboard activation selects each exact text,
  exposes one pressed choice, opens full commits, and preserves basis provenance.
  Accessible names, visible focus, and Close focus are checked without DOM clicks
  or mocks. Repository/index/HEAD preservation remains checked.
- Verification: keyboard passed 2 tests (15.910 s, final run); history renderer and history-app
  passed 2 tests (8.028 s); Node passed 69 tests with no skips; diff check passed.
- Next: final acceptance-10 reconciliation and Systura handoff remain open. Design
  is unchanged; no production changes, dependencies, components, CLI behavior, or
  Clojure changes were needed. The new scenario covers successful exact occurrences;
  unavailable-content evidence retains its existing renderer-only limit.


## Slice 8 — keyboard model-summary controls (2026-11-17)

- Reconciliation found an activation gap for model-summary buttons. Added real
  Chromium keyboard checks for all three facet groups: accessible names, visible
  focus, selected facet values, unchanged totals/observations, and keyboard reset.
- Verification: keyboard and observations passed 3 tests (19.344 s); Node passed
  69 tests without skips; git diff --check passed. Repository/index/HEAD checks
  remain in place. No mocks or production changes were needed.
- Next: final acceptance-10 reconciliation and Systura handoff remain open. Design
  is unchanged; plan and steps record the added evidence. No dependencies,
  components, CLI behavior, or Clojure changes were needed.


## Slice 8 — narrow occurrence-choice controls (2026-11-17)

- Reconciliation found that narrow-layout evidence covered one basis, not multiple
  occurrence choices. The real keyboard occurrence scenario now runs at 320 CSS
  pixels and checks page width and evidence controls before selection and after
  each choice with expanded commits. Exact text, names, focus, and Close still pass.
- Verification: keyboard and layout passed 3 tests (18.673 s); Node passed 69
  tests without skips; git diff --check passed. Repository/index/HEAD preservation
  remains checked without mocks. No production changes were needed.
- Next: final acceptance-10 reconciliation and Systura handoff remain open. Design
  is unchanged; plan and steps record the added evidence. No dependencies,
  components, CLI behavior, or Clojure changes were needed.


## Slice 8 — narrow completed findings (2026-11-17)

- Reconciliation found that narrow-layout measurements could precede completion of
  findings. The test now waits for detail freshness and findings, expands all model
  provenance disclosures, and checks the full long finding identity and Inspect
  control before measuring page width and control bounds.
- Verification: layout and keyboard passed 3 tests (19.320 s); Node passed 69
  tests without skips; git diff --check passed. Real repository/index/HEAD
  preservation checks remain in use. No mocks or production changes were needed.
- Next: final acceptance-10 reconciliation and Systura handoff remain open. Design
  is unchanged; plan and steps record the strengthened evidence. No dependencies,
  components, CLI behavior, or Clojure changes were needed.


## Slice 8 — keyboard finding endpoint navigation (2026-11-17)

- Reconciliation found that freshness finding endpoint buttons had no explicit
  keyboard activation check. Added source/target navigation with accessible names,
  visible focus, new detail observations, and unchanged findings provenance.
- Verification: keyboard and observations passed 3 tests (21.765 s); Node passed
  69 tests without skips. Real Chromium/HTTP/CLI and repository/index/HEAD checks
  remain in use without mocks. No production changes were needed.
- Next: reconcile structural finding controls and remaining acceptance-10 evidence
  before closing accessibility; Systura handoff remains open. Design is unchanged;
  no dependencies, components, CLI behavior, or Clojure changes were needed.


## Slice 8 — keyboard structural findings (2026-11-17)

- Added a focused real Chromium/HTTP/CLI scenario for an unpinned Depends on
  diagnostic. Keyboard severity selection/reset and both endpoints preserve stream
  provenance; navigation produces new detail observations. Names and visible focus
  are checked. Repository/index/HEAD checks remain in use without mocks.
- Initial combined-fixture attempts timed out; isolated the structural scenario
  with one unpinned edge instead of changing the existing evidence scenario.
  An initial verification module name was corrected. No production change was needed.
- Verification: keyboard and browser-observations passed 4 tests (22.689 s);
  Node passed 69 tests without skips. The final focused run is recorded below.
- Next: final acceptance-10 reconciliation and Systura handoff remain open. Design
  is unchanged; no dependencies, components, CLI, or Clojure changes were needed.
- Final focused structural keyboard test passed (1 test, 2.024 s), including
  endpoint accessibility-tree names; git diff --check passed.


## Slice 8 — narrow structural diagnostics (2026-11-17)

- Reconciliation found that the narrow-layout fixture had no structural diagnostic.
  The structural keyboard scenario now runs at 320 CSS pixels and checks completed
  findings plus endpoint detail and keyboard-expanded structural provenance.
- Verification: keyboard, layout, and observations passed 5 tests (26.739 s);
  Node passed 69 tests without skips. No mocks or production changes were needed.
- Next: final acceptance-10 reconciliation and Systura decision handoff remain open.
  Design is unchanged; plan and steps record this added evidence. No dependencies,
  components, CLI behavior, or Clojure changes were needed.


## Slice 8 — final accessibility reconciliation (2026-11-17)

- Mapped each acceptance-10 clause to existing keyboard, accessibility-tree,
  regional text, and 320-pixel layout evidence. No remaining clause required a
  production change or new test. Slice 8 is complete, without a WCAG or spoken
  screen-reader claim. Design and verification approach remain unchanged.
- Verification: keyboard, layout, observations, and empty-model modules passed
  6 tests (27.868 s); Node passed 69 tests, all without skips. Real Chromium/HTTP/
  CLI and repository preservation checks remain in use; no mocks were added.
- Next: reconcile the eight project choices with Systura, then validate records
  and documentation links. Earlier accessibility-open notes describe earlier
  runs; evidence-acceptance.md now contains the completed clause map. No code,
  dependencies, components, CLI behavior, or Clojure changes were needed.

## Slice 9 — eight-choice Systura handoff (2026-11-17)

- Recorded the eight implemented choices as VIEW-D13–VIEW-D20 at revision 1 after
  active/archived index and retained-path discovery. VIEW-D16 Depends on VIEW-D8;
  VIEW-D8 is unchanged. All reviewable links remain unassessed and unpinned.
  Project-decisions.md maps local choices to canonical records. No new software
  component, dependency, production behavior, or Clojure code was introduced.
- Generated the relationship index through the real preview/apply publisher.
  Relationship check and CLI validate pass with incomplete-link diagnostics, not
  approval. Catalog tests passed 27 tests (6.257 s); git diff --check passed.
  An initial test module name was wrong; corrected to test_systura_catalog. The
  CLI entry point is systura_review.py, not the inert systura_cli.py helper.
- Next: final documentation-link and evidence reconciliation remains open. Basic
  accessibility is already complete; model status and working-state text now say so.
  Design is unchanged. This model-only slice used real tooling without mocks and
  does not rerun or enlarge the earlier full regression evidence.

## Slice 9 — final handoff validation (2026-11-17)

- Validated the real working catalog and derived relationship index: 140 nodes,
  362 edges, 94 incomplete links; index matches. Unassessed links are not approval.
  Checked 298 relative file links in 80 scoped documents; no missing targets.
- Removed stale accessibility/handoff status from README, model status, working
  state, and task plan. Munera orchestration now says ready for implementation
  review. Design and deferred scope are unchanged; all checklist items are done.
- Verification: catalog/launcher passed 32 tests (6.824 s); Node passed 69 tests,
  no skips; diff check passed. Full Python regression remains the previously
  recorded 412-test run. No mocks, code, dependencies, or Clojure changes.
- Next reviewer: use the final evidence map and VIEW-D13–VIEW-D20 mapping. The
  task remains open for review; no further implementation slice is identified.
  File-link validation does not check fragment anchors or external URLs.

## Implementation review — 2026-11-17

- Added 4 steps to be addressed.

## Review follow-up 1 — 2026-11-17

- Addressed 1 review step: render only changed regional inputs; retain disclosures and restore replaced control focus. Real keyboard checks cover category activation and unrelated detail reads with graph/basis disclosures open.
- Verification: keyboard passed 3 tests; Node passed 69 tests; diff check passed. No new component or model decision; design is unchanged.

## Review follow-up 2 — 2026-11-17

- Addressed 1 review step: list pending states and explicit No committed reference detail label. Raw CLI inputs are unchanged.
- Verification: facet and renderer checks passed 2 tests; diff check passed.

## Review follow-up 3 — 2026-11-17

- Addressed 1 review step: detail status entries use Finding semantics; read observations and agreement displays use the existing priority function. Meaning and read provenance stay separate.
- Verification: renderer and keyboard passed 4 tests; Node passed 69 tests; diff check passed. DOM checks cover disagreement/failed high priority and unassessed/stale medium priority.

## Review follow-up 4 — 2026-11-17

- Addressed 1 review step: corrected both stale handoff descriptions. Retained evidence limits and unassessed-link status; no approval or later-review completion claim.
- Verification: relative file links in both documents resolve; diff check passed. All 4 preceding review follow-ups are now addressed.
- Final focused regression: evidence app, regional observations, and evidence ordering passed 10 tests (44.563 s). Full Python discovery was not rerun.

## Implementation re-review — 2026-11-17

- Added 1 step to be addressed.

## Re-review follow-up — 2026-11-17

- Addressed 1 review step: label each freshness entry when its supplying status state differs from the supplying node state. Keep retained provenance and stale labels unchanged. Design and plan are unchanged; no new component or model decision.
- Verification: 3 focused Python tests and 69 Node tests passed; diff check passed. Real Chromium covers HEAD node with retained working status during loading and after service failure; renderer checks cover both state directions and matching states. Full regression was not rerun.

## Implementation re-review — completed follow-ups (2026-11-17)

- No new actionable issues found. Focused verification passed 53 Python tests
  and 69 Node tests without skips. Full Python regression was not rerun.

## Test review — 2026-11-17

- Added 3 steps to be addressed.

## Test review follow-up 1 — 2026-11-17

- Addressed 1 review step: removed seven fixture-only tests. Kept exact retained text, commit grouping, pre-numbering provenance, and direct-only freshness assertions at the viewer contract boundary. Existing adapter, facet, findings, and catalog checks cover the other viewer behavior; fixture helpers are unchanged.
- Verification: contract and process passed 35 tests; diff check passed.

## Test review follow-up 2 — 2026-11-17

- Addressed 1 review step: neighborhood tests now check relative direction, bounds, deterministic edge order, uncapped rows, and absence of borrowed proposition fields. Coordinates and additional layout metadata are unconstrained.
- Verification: Node passed 69 tests; diff check passed.

## Test review follow-up 3 — 2026-11-17

- Addressed 1 review step: injected nullable ReadTransport and clock dependencies. Disabled reads fail without CLI evidence; narrow tests check waiting replacement, draining after failure, conditional basis skipping, and Close. Real transport and entry-barrier tests are unchanged. VIEW-D22 records the new component; plan and architecture documentation describe its limits.
- Verification: Node passed 72 tests; real driver/app ordering passed 4 tests; browser observations and HTTP policy passed 7 tests; working catalog validation and diff check passed. Full regression was not rerun.
- Initial integration failures exposed an unbound browser Fetch receiver; bound the default Fetch to globalThis. Corrected an initial test module name. Init preview requires a marker-free draft; corrected it before preview/apply publication. No simulated responses or test-only production options remain.

## Test re-review — 2026-11-17

- No new actionable issues found. Verification passed 72 Node tests and 65 focused
  Python tests without skips. Full Python discovery and OS-isolated offline checks
  were not rerun.

## Test-shaper review — 2026-11-17

- Added 2 steps to be addressed.

## Test-shaper follow-up 1 — 2026-11-17

- Addressed 1 review step: seven explicit browser scenario functions take error and retention data. Common setup and real failure mechanisms remain unchanged; no cases were added. No production component or model decision changed.
- Verification: browser failures passed all 19 tests before and after extraction (256.522 s and 250.861 s); repository-preservation assertions remain in place.

## Test-shaper follow-up 2 — 2026-11-17

- Addressed 1 review step: named state waits have an eight-second deadline, report current observations, and disconnect observers on success or failure. The outer 20-second watchdog remains. Python displays the complete browser diagnostic.
- Verification: an intentionally unmet freshness state failed with its specific name and current observation text before the watchdog; restored the scenario. All 19 browser failure tests then passed (243.960 s), including initial, retained, and conditional-basis cases. Diff check passed. Full regression was not rerun.

## Test-shaper re-review — 2026-11-17

- No new actionable issues found. Verification passed 72 Node tests and 22 Python
  tests covering browser failures, driver ordering, and worktree preservation,
  without skips. Full Python regression and offline checks were not rerun.

## Documentation review — 2026-11-17

- Added 2 steps to be addressed.

## Documentation follow-up 1 — 2026-11-17

- Addressed 1 review step: documented overlapping filter counts, retained facet/category selections, and separate reset controls; aligned the Ramora usage link. Design and plan are unchanged.
- Verification: checked guidance against presentation, rendering, and app state; 9 presentation tests passed. Relative file links and Explore anchor resolve; diff check passed. No code or model definition changed.

## Documentation follow-up 2 — 2026-11-17

- Addressed 1 review step: linked existing VIEW-D22 in the architecture decision map, separate from the original eight-choice handoff and later-task VIEW-D21. No new decision or approval claim; design and plan are unchanged.
- Verification: summary matches VIEW-D22; all decision-map document file links resolve and its record path matches the decisions index. Diff check passed. Documentation only; full regression was not rerun.

## Documentation re-review — 2026-11-17

- No new actionable issues found. Verification passed 12 focused Node tests and
  6 Python launcher/facet tests. Documentation file links and launcher help checked;
  full regression was not rerun.

## Code-shaper review — 2026-11-17

- Added 2 steps to be addressed.

## Code-shaper follow-up 1 — 2026-11-17

- Addressed 1 review step: shared exact-edge matching and status lookup in the existing basis module. Detail keeps all matches; basis and agreement require one match. Missing committed edges retain distinct edge/pin outcomes. No new component or model decision.
- Verification: all 72 Node tests passed, including basis, detail freshness, and agreement; diff check passed. Design and plan are unchanged.

## Code-shaper follow-up 2 — 2026-11-17

- Addressed 1 review step: extracted pure basis-message decisions and used exact status lookup for retained facts. Current and retained status remain separate. Added table-driven waiting/loading, failure, no-entry/no-pin, and skipped retained-read checks. No new component or model decision; design and plan are unchanged.
- Verification: 83 Node tests and 28 real-browser evidence, ordering, and failure tests passed without skips; diff check passed. Full regression and offline checks were not rerun.

## Code-shaper re-review — 2026-11-17

- Added 1 step to be addressed.

## Code-shaper re-review follow-up — 2026-11-17

- Addressed 1 review step: replaced chained source edits with named Close, same-key, different-key, and Refresh browser scenarios and JSON data parameters. All eight cases retain real service setup, CLI barriers, order checks, late-response consumption, occurrence choices, Close focus, and repository checks. No new cases, production components, or model decisions; design and plan are unchanged.
- Verification: all 8 evidence-ordering tests passed before and after the change (final run: 27.278 s); diff check passed. Full regression and offline checks were not rerun.

## Code-shaper re-review — completed follow-ups (2026-11-17)

- No new actionable issues found. Verification passed 83 Node tests and 43 focused
  Python tests (evidence ordering, contract, and process), without skips. Full
  regression and offline checks were not rerun.
