# Task decisions

These decisions bound task 015. They do not set permanent viewer policy and are
not for transfer into Systura. [Project decisions](project-decisions.md) record
product choices.

## 1. Complete the read-only obligations; exclude writes

- **Alternatives:** Read-only completion; read-only plus confirmation; a smaller
  findings-only slice.
- **Choice:** Implement all read-only obligations in scope: state, filters,
  overview, findings, detail freshness, history, link evidence, and semantic presentation.
- **Reason:** The user asked for the read-only part. Writes need unresolved
  integration work (VIEW-D2 binding, VIEW-D3 token lifecycle).
- **Boundary:** No confirmation control, write route, or eligibility verdict.

## 2. Extend the read subset to six fixed commands

- **Alternatives:** Add only status; add status, validate, history, and resolve;
  allow all read commands.
- **Choice:** graph, node, validate, status (ID and `--all`), history, and
  `resolve --content`, with fixed state rules. No `find`, `current`, or `--commit`.
- **Reason:** These reads supply all in-scope evidence. The excluded reads add no
  information that the viewer needs.
- **Boundary:** Each command needs contract validation and real-CLI tests.

## 3. Show outgoing freshness in detail; route incoming to the source

- **Alternatives:** `status ID` for outgoing edges; filter `status --all` for
  incoming edges too; one status read per incoming source.
- **Choice:** Detail uses `status ID` for outgoing edges. Incoming reviewable edges
  link to their source. The findings region covers all edges.
- **Reason:** `status ID` reports only edges whose source is ID. Merging the
  findings observation into detail would mix observations.
- **Boundary:** Freshness of an incoming edge needs one step to its source.

## 4. Do not change the CLI

- **Alternatives:** Use current CLI behavior; add per-edge status errors or an
  evidence command.
- **Choice:** Use current public behavior. Report whole-stream status failures as
  they are.
- **Reason:** CLI tasks 012/013 wait for human acceptance. CLI changes are separate work.
- **Boundary:** Record CLI limitations found during work in implementation.md as
  candidate CLI tasks.

## 5. Load history on demand

- **Alternatives:** Load history with each detail read; load on explicit request.
- **Choice:** Explicit Load in a disclosure. The Refresh control marks loaded
  history stale. A state change does not.
- **Reason:** History reads take about 2 seconds on this repository and are not
  needed for most selections. The serialized runner would delay other reads.
- **Boundary:** No performance target is claimed.

## 6. Build on the closed task-014 implementation

- **Alternatives:** Extend the task-014 code as it is; rewrite the skeleton.
- **Choice:** Extend the task-014 modules, tests, and harness in their current state.
- **Reason:** Task 014 is closed, so no review changes can conflict with this work.
  The skeleton already supplies the service, HTTP boundary, and test harness.
- **Boundary:** Keep task-014 behavior unless this design changes it explicitly.
  Closing task 014 does not establish its acceptance.

## 7. Verify with the task-014 method

- **Alternatives:** Mock-based tests; real process, HTTP, and browser tests;
  full product qualification.
- **Choice:** Real temporary Git repositories, CLI processes, HTTP, and Chromium.
  Use basic accessibility checks (VIEW-D12) and the bounded offline criterion of task 014.
- **Reason:** Same evidence level as the skeleton, without new investigation scope.
- **Boundary:** Asynchronous tests must prove a new observation. Use targeted
  mutations to show that tests detect missing behavior. No spoken screen-reader
  checks or browser-wide network silence.

## 8. Send the reads of all changes from one browser queue

- **Alternatives:** Keep the task-014 behavior (a selection read starts at once,
  beside a running Refresh); one browser queue for the reads of all changes.
- **Choice:** One browser queue. Reads go one at a time. A new change drops the
  unsent reads of older generations. Sent reads are not withdrawn. The rule is in
  read-boundary "Execution and ordering".
- **Reason:** One send order gives exact read counts, a defined "Waiting for
  earlier reads." display, and a CLI read order that acceptance item 8 can assert.
- **Boundary:** This changes task-014 `viewer/app.mjs` behavior explicitly
  (decision 6). A new detail selection waits for the remaining reads of a running
  Refresh, so the viewer responds more slowly during a Refresh. The user
  confirmed this change on 2026-11-17.

## 9. Read the selected proposition again and keep its history

- **Alternatives:** Ignore a selection of the selected proposition; read its detail
  again and remove its history; read its detail again and keep its history.
- **Choice:** The change runs: detail node and detail status are read again. Back
  history does not change. History list and historical text stay, with no stale
  label. The rule is in "Same-ID selection" in
  `design/exploration-and-findings/relationships-and-detail.md`.
- **Reason:** Task-014 `select` in `viewer/app.mjs` reads the node again and adds
  a Back entry only for a different ID. Retained history does not depend on the
  selection, so removing it would discard a valid result. A state change also
  reads detail again and keeps history.
- **Boundary:** Only the history removal rule is new; it applies only to a
  different ID.

## 10. Read open evidence again for the same edge key

- **Alternatives:** For an Inspect of the open edge key: ignore it; open it again
  with no kept content; read it again as a Refresh does. For another edge key:
  keep the earlier content until the new reads return; remove it at once.
- **Choice:** Same edge key: read the evidence again as a Refresh does, and keep
  the occurrence choice by commit list. Another edge key: remove the earlier
  results and occurrence choice at once, as for Close. Close moves focus to the
  “Inspect evidence” control of the latest Inspect, found again by edge key and
  location, else to that location. The rules are in
  `design/link-evidence/opening-and-refresh.md`.
- **Reason:** Results for the same edge key stay valid, and the occurrence choice
  is explicit user input. Project decision 2 forbids a default occurrence, not a
  kept choice. Task decision 9 keeps valid same-ID results in the same way. Failure
  retention keeps no result for another edge key, so content of two edges never
  shows in one region.
- **Boundary:** Task 014 has no evidence region, so no task-014 behavior changes.

## Task completion

Keep these choices consistent with design.md. Record changed choices and evidence
in implementation.md. At completion, list remaining deferred work. Apply the project
decision handoff only to project-level choices.

## Test review — 2026-11-17

Use disabled production infrastructure for narrow scheduling checks. Keep the real
transport and CLI entry-barrier checks unchanged. Disabled reads report failure,
not synthetic success. See VIEW-D22 in project-decisions.md.
