# Design review and model reconciliation dispositions

## Review result

The design separates optional caller inspection from execution-time safety. D39
permits an adopter-specific policy; it does not by itself remove existing CLI
obligations. No design change is needed before implementing the selected interaction.
The command/result mapping is in [interface-plan.md](interface-plan.md).

The review identified no need for a new component or service. Existing proposal,
capture, dispatch, and publication responsibilities can implement the change.
This is a design review, not runtime acceptance or relationship approval.

## Required model edits before runtime conformity claims

| Proposition | Disposition |
|---|---|
| CLI-R4 | Material revision of the continuing requirement. Replace mandatory pre-apply exposure and cross-invocation stale-input refusal with optional preview and invocation-local protection. Preserve caller judgment, recoverability, and unrelated work. |
| CLI-R11 | Material revision of the continuing requirement. Require explicit direct apply and optional non-mutating preview. Revise its satisfaction scenarios to distinguish edits after a preview from changes during execution. Preserve explicit judgments and recovery. |
| CLI-D1 | Replace the established decision and retire its predecessor with a new lifecycle revision. The successor preserves the exclusive operation lock, atomic replacement, journal, recovery, and coordination limits, but removes mandatory token exchange. |
| D14 | Replace the established maintenance choice and retire its predecessor. Preserve document authority, bounded Markdown repair, target/pin preservation, deterministic indexes, and recovery. Remove mandatory stable-preview review. State current lifecycle allocation explicitly rather than copying the obsolete no-allocation claim. |
| R22/R23 | Keep the task-012 allocation and evidence unchanged. These describe that task's preview-bound implementation, not a new product obligation for task 022. State this scope in the current CLI model; do not claim their preview-bound acceptance scenarios establish the new flow. |
| D27/D28 | Keep the task-012 choices and evidence as historical implementation allocation. Record in the new CLI choice that their token-binding policy is not the current CLI interaction after task 022. Preserve query responsibilities, semantic inputs, allocation, capture, and guarded publication. Do not silently transfer their reviewed dependency pins. |

Allocate successor IDs and revision numbers only after inspecting retained allocations
and active/archived indexes. Do not reserve IDs in this review. Successors must express
the replacement relationships, not modify established choices in place. Review their
outgoing relationships as new sources. Leave unassessed links unpinned; do not copy
predecessor pins as evidence of successor review. Preserve incoming pins during path
repair, and report resulting stale/unassessed links rather than refreshing them.

The new CLI policy must explicitly state the current applicability of the historical
task-012 choices. Their task-scoped records need no retirement solely because a later
product release changes behavior. This avoids rewriting completed-task evidence while
making the current governing policy explicit.

D39 and CLI-R1/R13/R16/R17 remain unchanged: permission is external; semantic judgment,
prototype maturity, and operation coordination are retained. No satisfaction or
measured-cost claim follows from structural validation.

## Evidence and remaining work

Inspected indexed definitions for all eight named propositions, the versioning rules,
the three argument parsers, shared dispatcher, proposal construction, saved-request
schema, and publication round trip. Source inspection confirms that the saved-request
transport and invocation-local capture currently share data. Removing the whole
request/capture mechanism would remove safety checks and is not the selected change.

CLI-R4/R11 now have material revision 2. Their allocation-history checks, outgoing
relationship review, and structural validation are recorded in implementation.md.
CLI-D2 now replaces CLI-D1 and D14, both retired at revision 2. Allocation and
relationship dispositions are recorded in implementation.md. Runtime conformity
remains unverified.
