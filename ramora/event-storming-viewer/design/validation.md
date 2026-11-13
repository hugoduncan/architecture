# Usability scenarios and validation plan

Part of the [read-only redesign](../design.md). This is AI-assisted scenario
preparation and design reasoning using the
[quality-attributes skill](../../../skills/quality-attributes/SKILL.md), not a
facilitated QAW, accessibility certification, or measured improvement.
The skill's [source limits](../../../skills/quality-attributes/sources.md) apply.

## Drivers and coverage

- **DRV1:** user reports current usability is lacking; specific failed tasks have
  not yet been elicited. Source: redesign request.
- **DRV2:** inspection must preserve meaning and enable navigation, R1–R4/R8. Source: existing draft requirements.
- **DRV3:** inspection is completely read-only, with no approval capabilities.
  Source: confirmed S7, superseding S5/S6.
- **DRV4:** local safe handling and complete handoff, R5–R7; software cannot
  claim download completion it did not observe.

Actual input is the user's broad usability concern and earlier scope decisions.
No workshop, participant voting, or representative-user study occurred. Missing
perspectives: occasional reviewers, facilitators, keyboard/screen-reader users,
and people receiving exported boards. Proposed decision owners are the
product owner for priorities, an accessibility reviewer for access criteria,
and the maintainer for technical checks; assignments are not accepted commitments.

## Six-part scenarios

All measures are **candidate targets requiring agreement**, not achieved results.
Priorities below are proposed by expected harm, not stakeholder votes. No scenarios
were merged. Detailed keyboard and screen-reader trials supplement user tasks.

| ID / driver | Source of stimulus | Stimulus | Environment | Artifact | Response | Response measure |
| --- | --- | --- | --- | --- | --- | --- |
| U1 / DRV1/2 | First-time reviewer | Open a board and locate a named occurrence and its evidence | Local desktop; 100 notes, 8 columns, 4 lanes, long titles, missing evidence; no training beyond start screen | Search/results/inspector | Show matching location, full meaning, and source qualifications without spatial hunting | At least 4 of 5 trial participants complete unassisted within 60 seconds, with zero mistaken identity/evidence claims. Time from task presentation to correct verbal answer. |
| U2 / DRV1/2 | Reviewer | Follow a conditional branch, inspect alternative outcome, return | Same board; some connected notes outside filters/viewport | Relationships, history, board/list | Expose full direction/condition and restore origin | At least 4 of 5 complete unassisted within 90 seconds; zero invented causal claims; return restores prior note and viewport in every scripted case. |
| U3 / DRV1/2 | Keyboard or screen-reader user | Search, inspect, follow a link, and return | Desktop keyboard-only; supported screen reader; 390px viewport and 200% browser zoom assessed separately | All inspection controls | Provide equivalent non-pointer tasks, visible focus, readable details | Every scripted task completes without traps, hover-only content, or clipped required text; zero page-level horizontal scrolling in list/details. Board may scroll spatially. Support matrix must be agreed. |
| U4 / DRV3 | Reader | Inspect source review text and approval-like custom fields | Version-1 board containing author claims; filters active | Read-only presentation and export | Qualify source claims; offer no approval actions or computed authoritative status; preserve values | Zero board mutations or viewer-created approval records in scripted navigation/export checks. Human comprehension evidence remains subject to agreed coverage. |
| U5 / DRV3/4 | Browser/user | Reject a file read or cancel a download, then request replacement | Existing accepted board; denied read or cancelled export | Admission and complete board export | Keep accepted content on rejection; ignore stale reads; report download requests honestly | Zero invalid/stale replacements or false saved claims; successful round trips preserve all parsed values. View state may reset on successful replacement; crash recovery is not covered. |
| U6 / DRV1/2 | Reviewer | Search or select on a dense board | 300 notes, 600 links, 30 columns, 12 lanes; long text; test hardware/browser recorded | Selectors/rendering | Update results/details without losing responsive navigation | Proposed input-to-painted-update p95 ≤200ms over 100 actions after load; initial usable load ≤2s across 10 runs. Errors count as failures, not fast samples. |

Fixture sizes test candidate designs, not established workshop demand. U1/U2
participant counts are formative gates, not statistical population guarantees.

## Priorities, difficulty, and trade-offs

| Scenarios | Proposed priority / rationale | Technical difficulty / candidate sensitivity |
| --- | --- | --- |
| U1/U2/U3 | First inspection iteration: reading and orientation are the main value | Medium/high: pane width, card density, focus ownership, and restoring navigation interact |
| U4/U5 | Read-only boundary and safe handoff | Medium: admission races, renderer recovery, source qualification, and download observability |
| U6 | Measure before optimizing; do not sacrifice correct semantics for speed | Unknown until benchmark; rendering all links and rebuilding DOM are likely sensitivity points |

UX1's dual projections improve access but increase consistency/testing cost. UX3's
selected links reduce clutter but require discoverable relationship counts. UX4's
read-only boundary avoids authored-state and approval lifecycle complexity. These are hypothesized
trade-offs; prototype tests may reject them. Do not use faster completion to excuse
semantic mistakes, inaccessible controls, or source claims misrepresented as viewer validation.

## Acceptance scope

On 2026-11-12 the user accepted task 005's implementation as “good enough for me.”
G5 is resolved for current use; further studies are not closure prerequisites.
This is human acceptance, not evidence that U1–U6 candidate measures were met.
Task 005 records 36 model tests and seven browser suites passing on Chrome,
Chromium, Firefox, and Playwright WebKit. Actual Safari, assistive technologies,
representative-user comprehension, and quantitative performance remain unverified.
See the [implementation record](../../../munera/closed/005-read-only-event-storming-viewer/implementation.md).

## Proposed future checks (not closure prerequisites)

Source inspection supports the baseline friction facts in the main design.
Task 005's automated regressions demonstrate scoped functionality, not the proposed
usability outcomes. No representative-user study or timing benchmark was run.

Compare current viewer and prototype using equivalent fixtures and counterbalanced
task order. Record versions, viewport, hardware, browser/assistive technology,
completion/error definitions, assistance, timings, and recordings with participant
consent. Save results beside fixture references; inspect every failure, not only
averages. Repeat after interaction changes.

For broader claims, obtain concrete failed-task examples and agree supported
environments and targets before running these studies. Task 005 records fresh
read-only regression evidence; task 004 results remain historical. Approval policy
and approval studies are out of scope. User acceptance does not convert candidate
scenario measures into verified outcomes.
