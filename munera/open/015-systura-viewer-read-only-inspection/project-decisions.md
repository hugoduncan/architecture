# Project decisions for Systura handoff

These choices govern the viewer beyond this task. They are not implemented or
accepted yet. Local numbers are not Systura IDs.
Expected benefits are not measured results. Candidate links need review; record no
reviewed pins.

## 1. Compose link evidence from separate public reads with an agreement check

- **Subject:** Source of review evidence for one reviewable edge.
- **Alternatives:** Separate public reads with a value comparison; a new combined
  CLI evidence command; one read and trust in its values; a shared snapshot session.
- **Chosen alternative:** Read status (working), both endpoints (head), and the
  pinned basis (resolve) separately. Compare source and target committed revisions,
  pin, and edge key between the status entry and head reads. On any disagreement
  or missing value, show each value with its read and block no exploration. Never
  select one value.
- **Rationale:** Uses existing public reads (VIEW-R16) and the revision-and-pin
  agreement level selected in VIEW-D2, without a session mechanism (VIEW-R4).
- **Consequences:** Up to four reads per evidence view. The basis read runs only
  for exactly one status entry with a pin. Agreement does not prove identical text
  or approval. The later write task still needs publication binding (VIEW-D2).
- **Candidate links:** Addresses VIEW-R4/R6/R16; Depends on VIEW-D2 and VIEW-D7.

## 2. Require explicit choice among same-revision occurrences

- **Subject:** Retained basis when `ID@N` has several exact states.
- **Alternatives:** Explicit user choice with commit provenance; newest occurrence
  by default; show all occurrences without a choice.
- **Chosen alternative:** List occurrences with commit count and commits. Show no
  basis text until the developer selects one. Never select a default.
- **Rationale:** VIEW-R6 forbids an arbitrary historical file. Commit sets have no
  defined order.
- **Consequences:** One more step when a revision is ambiguous. The later write task
  can reuse the selected occurrence as review context.
- **Candidate links:** Addresses VIEW-R6.

## 3. Compare basis and current target as labeled literal panes

- **Subject:** Comparison layout for link evidence.
- **Alternatives:** Side-by-side literal panes, stacked when narrow; computed line
  diff; single pane with a toggle.
- **Chosen alternative:** Two labeled literal panes with role hooks: side by side
  when wide, stacked when narrow. No computed diff.
- **Rationale:** Keeps historical and current content distinct (VIEW-R6), keeps the
  literal rendering boundary (VIEW-D9), and leaves exact diffs to Git (VIEW-R1).
- **Consequences:** Long definitions need manual comparison. A computed diff needs a
  new decision.
- **Candidate links:** Addresses VIEW-R6/R11; Related to VIEW-D9.

## 4. Resolve representation by override, region default, then fallback

- **Subject:** Representation selection rules left open by VIEW-D8.
- **Alternatives:** Direct inputs with documented precedence and fallback; an
  inherited context store; per-call cosmetic variants.
- **Chosen alternative:** Regions declare a default intent and pass it explicitly.
  Nested regions can override. Resolved intent = override, else default. An
  unsupported entity/intent pair renders the list-item form with visible diagnostic
  text. A separate priority function sets only emphasis and in-group order.
  Space is CSS only; no capability context until writes exist.
- **Rationale:** Meets VIEW-R9 precedence, fallback, and diagnostic obligations
  while keeping VIEW-D8's direct-input approach.
- **Consequences:** More contexts can justify a context mechanism later. Tests must
  check that priority does not change meaning.
- **Candidate links:** Addresses VIEW-R9/R10; Depends on VIEW-D8.

## 5. Keep structural and freshness findings as separate streams

- **Subject:** Presentation of consistency findings.
- **Alternatives:** Two streams from `validate` and `status --all`; one combined
  health status; freshness only.
- **Chosen alternative:** Show two streams with their own observations, category
  counts (severity, status) that apply filters, visible and hidden counts, and no
  combined verdict. A failed stream shows its attributed error and no partial counts.
- **Rationale:** VIEW-R5 requires the distinction and forbids an approval verdict.
  VIEW-R10 requires traceable summaries.
- **Consequences:** Under current CLI behavior, one edge with unavailable history
  makes the whole freshness stream unavailable. Detail status still works for other
  sources.
- **Candidate links:** Addresses VIEW-R5/R10/R12.

## 6. Provide a model summary and a neighborhood diagram as the overview

- **Subject:** Graph overview representation.
- **Alternatives:** Model summary plus a deterministic neighborhood diagram;
  whole-model spatial layout; no overview.
- **Chosen alternative:** A model summary of entity, type, and lifecycle counts that
  apply filters, plus a non-interactive SVG of the selected proposition's direct
  relationships in a fixed three-column layout. Navigation stays in the lists.
- **Rationale:** Supplies overview intent without a layout engine (VIEW-D4) and
  keeps a non-spatial route (VIEW-R11).
- **Consequences:** VIEW-R2 overview coverage stays partial. A whole-model layout
  needs a separate decision.
- **Candidate links:** Addresses VIEW-R2/R9/R11.

## 7. Use one global state selector for model reads

- **Subject:** Committed or working state selection.
- **Alternatives:** One global selector; per-region selectors; working state only.
- **Chosen alternative:** One selector (working default, HEAD) for graph, validate,
  status, and node reads. History and evidence reads have fixed states and say so.
- **Rationale:** VIEW-R4 requires the choice. One selector keeps observations
  consistent in state and simple to explain.
- **Consequences:** Working and committed views cannot be shown side by side.
- **Candidate links:** Addresses VIEW-R4.

## 8. Accept known-conflict files only at startup

- **Subject:** Caller-asserted known conflicts.
- **Alternatives:** Repeatable startup option passed to every read; browser-supplied
  files; no support.
- **Chosen alternative:** A repeatable `--known-conflict FILE` startup option. The
  service passes the files to every CLI read. The browser cannot change them.
- **Rationale:** VIEW-R6 requires known identity conflicts to block confirmation.
  Without confirmation, the viewer shows them as evidence errors. Startup-only
  configuration keeps browser input away from file paths (VIEW-R13, VIEW-D6).
- **Consequences:** Restart to change the files. The CLI validates them. A matching
  conflict makes a whole `status` stream unavailable, as in decision 5. VIEW-R4
  allows this: unavailable evidence blocks confirmation, not all exploration.
  `graph`, `node`, and `validate` stay available.
- **Candidate links:** Addresses VIEW-R6/R13; Related to VIEW-D6.

## Completion handoff

Review these choices against the completed implementation. For each, add a Systura
decision under `systura-viewer`, or identify an existing decision that records it.
Allocate IDs only at handoff, after index discovery. Record decision 4 as a new
decision that Depends on VIEW-D8 and supplies the defaults, overrides, precedence,
and fallback that VIEW-D8 leaves open. Do not rewrite VIEW-D8 silently. Follow
Systura revision, recording, and relationship rules.
Read-only scope, the read subset, and deferred features are task limits, not
project decisions. Record the resulting IDs and paths here.
