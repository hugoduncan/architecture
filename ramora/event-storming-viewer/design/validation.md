# Usability scenarios and validation plan

Part of the [proposed redesign](../design.md). This is AI-assisted scenario
preparation and design reasoning using the
[quality-attributes skill](../../../skills/quality-attributes/SKILL.md), not a
facilitated QAW, accessibility certification, or measured improvement.
The skill's [source limits](../../../skills/quality-attributes/sources.md) apply.

## Drivers and coverage

- **DRV1:** user reports current usability is lacking; specific failed tasks have
  not yet been elicited. Source: redesign request.
- **DRV2:** inspection must preserve meaning and enable navigation, R1–R4/R8,
  KAOS KG4–KG6. Source: existing draft requirements.
- **DRV3:** approval is authoritative without identity checks, and board editing
  is excluded. Source: confirmed S5/S6; details R9–R13 remain proposed.
- **DRV4:** local safe handling and complete handoff, R5–R7/R13; software cannot
  claim download completion it did not observe.

Actual input is the user's broad usability concern and earlier scope decisions.
No workshop, participant voting, or representative-user study occurred. Missing
perspectives: occasional reviewers, facilitators, keyboard/screen-reader users,
and people receiving saved review packages. Proposed decision owners are the
product owner for priorities/policy, an accessibility reviewer for access criteria,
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
| U4 / DRV3 | Reviewer | Approve a scoped snapshot while filters are active or an import is pending | Confirmation open; whole/partial policy fixed for fixture | Review summary/state | State authoritative meaning, explicit scope, binding, and save state; reject stale context | 5 of 5 participants correctly identify scope and unsaved status; zero wrong-snapshot or duplicate approvals across scripted race/cancel cases. No login or identity-check dependency. |
| U5 / DRV3/4 | Browser/user | Reject file read or cancel download then request replacement | Existing board and local approval changes; denied read or cancelled export | Import/export guard | Keep accepted state on rejection, preserve review work unless explicitly discarded, report uncertain saving | Zero silent review loss or false saved claims in scripted failure cases; every discard requires explicit action. Crash loss is not covered. |
| U6 / DRV1/2 | Reviewer | Search or select on a dense board | 300 notes, 600 links, 30 columns, 12 lanes; long text; test hardware/browser recorded | Selectors/rendering | Update results/details without losing responsive navigation | Proposed input-to-painted-update p95 ≤200ms over 100 actions after load; initial usable load ≤2s across 10 runs. Errors count as failures, not fast samples. |

Fixture sizes test candidate designs, not established workshop demand. U1/U2
participant counts are formative gates, not statistical population guarantees.

## Priorities, difficulty, and trade-offs

| Scenarios | Proposed priority / rationale | Technical difficulty / candidate sensitivity |
| --- | --- | --- |
| U1/U2/U3 | First inspection iteration: reading and orientation are the main value | Medium/high: pane width, card density, focus ownership, and restoring navigation interact |
| U4/U5 | Approval release blockers: wrong authority or lost records is consequential | High: snapshot binding, lifecycle races, download observability, and policy gaps |
| U6 | Measure before optimizing; do not sacrifice correct semantics for speed | Unknown until benchmark; rendering all links and rebuilding DOM are likely sensitivity points |

UX1's dual projections improve access but increase consistency/testing cost. UX3's
selected links reduce clutter but require discoverable relationship counts. UX4's
confirmation reduces accidental decisions but adds effort. These are hypothesized
trade-offs; prototype tests may reject them. Do not use faster completion to excuse
semantic mistakes, inaccessible controls, or wrong-snapshot approval.

## Evidence and next checks

Source inspection supports the friction facts in the main design; no new browser
measurement or user study was run. Historical Chrome smoke tests demonstrate some
functionality, not these usability outcomes.

Compare current viewer and prototype using equivalent fixtures and counterbalanced
task order. Record versions, viewport, hardware, browser/assistive technology,
completion/error definitions, assistance, timings, and recordings with participant
consent. Save results beside fixture references; inspect every failure, not only
averages. Repeat after interaction changes.

Checks so far: scenario fields, requirement links, and design-boundary consistency
reviewed in prose. Proposed targets and intended-use suitability remain unvalidated.
First obtain concrete failed-task examples from the user, review inspection flows,
and decide approval scope/meaning before an approval prototype is treated as usable.
