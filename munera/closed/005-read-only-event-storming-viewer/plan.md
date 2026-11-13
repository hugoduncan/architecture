# Implementation plan

Follow [design.md](design.md). This plan precedes execution under the new S7
read-only scope; the existing inspection implementation at
`skills/event-storming/viewer/` is input, not proof of completion. Task 004's
implementation record is historical evidence only.

## Approach

Assess-then-fix, not rebuild. Map each AC1–AC7 to current behavior/tests, record
concrete gaps, fix demonstrated gaps incrementally with focused tests, then
gather acceptance evidence against agreed G5 criteria.

Key decisions:

- Keep the board model, ephemeral view controller, shared projections, and
  staged file adapter as the only state responsibilities. No review model.
- Inspect for residual approval UI or semantics; remove what exists, but do not
  invent an approval subsystem just to remove it. Unknown custom fields,
  including approval-like fields, are preserved unchanged through admission and
  export without interpretation, per `skills/event-storming/viewer/data-format.md`.
  Display of arbitrary custom fields is not required; do not add a generic
  custom-field inspector. Known `session.review` is a separate display obligation:
  show its unchanged text qualified as author-supplied, not viewer approval.
- Implement the renderer-failure outcome table from design.md exactly: previous
  board restored → it remains accepted and exportable; restoration fails or no
  previous board → no accepted board, unavailable/start state, export disabled.
  A failed replacement candidate is never the export source; export uses the
  accepted board at command handling.
- Exercise inspection flows with empty, long-text, branching, repeated, dense,
  malformed, and unsafe fixtures.
- Preserve immutable accepted values, structural/reference admission checks,
  latest-read ordering, full custom-field export, `file://` startup, offline
  data-only operation, and no new runtime dependencies.
- Reuse task 004 evidence only when it tests the current scope under agreed
  conditions; rerun affected checks; automated smoke tests alone do not
  establish usability improvement (AC7).

## Risks

- Synchronized board/list/inspector views can disagree unless selectors and
  state are shared through common projections.
- Focus, history, and reflow behavior need actual `file://` browser evidence;
  model-only tests are insufficient for AC3.
- Dense graphs can be structurally correct but unusable; usability failures may
  surface only under representative workloads.
- Source review/evidence claims may be mistaken for endorsement despite
  qualification labels (AC4).
- Downloads cannot establish durable storage; export wording must stay honest
  (AC5).
- G5 is resolved by the user's acceptance for current use. Broader environment,
  accessibility, workload, and performance claims remain unsupported.
- Representative-user and accessibility trial availability is uncertain;
  missing evidence must stay visible rather than be papered over.

## Slice order

1. **Assessment and boundary audit** — map ACs to current behavior/tests,
   record gaps, verify the read-only boundary and absence of approval
   capabilities (AC4). Use approval-like unknown-field fixtures for admission/export
   value-equality checks; in browser checks confirm those fields create no approval
   controls or computed status. Separately check qualified `session.review` display.
   Existing generic round-trip tests are relevant but do not establish these UI
   checks; custom-field display assertions are not required.
2. **Load lifecycle and recovery** — startup/example/loading/empty/error
   states, staged admission, stale-read ordering, renderer-failure outcomes
   (AC1, AC6).
3. **Synchronized inspection** — board/list/inspector/counts agreement, full
   text/relationship reachability, filters and search (AC2).
4. **Orientation and access** — history, fit/zoom/reveal, independent resets,
   keyboard and narrow-screen paths (AC3).
5. **Export and state lifecycle** — complete filter-independent round trips,
   honest download/reload notices, recovery export availability (AC5).
6. **Regression and environment evidence** — model and real-browser `file://`
   regressions, recorded environments and failures (AC6, AC7 input).
7. **Acceptance evidence and handoff** — record user acceptance for current use,
   distinguish recorded checks from unperformed U1–U6 studies, and synchronize
   documentation (AC7). The user waived further studies as closure prerequisites;
   no broader usability/accessibility claim is made.
