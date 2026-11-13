# Plan

Use Python 3 standard library and Git, alongside the existing relationship checker.
Separate Git/version resolution, assessment storage/currency, and a JSON-output CLI.
Reuse the current relationship grammar; documents remain authoritative.

Version provenance follows first-parent state transitions: merge commits are new
versions when their proposition state differs from their first parent. Explicit
references may also identify a change on another reachable branch. Include indexed
path and lifecycle in state, not just body hashes. Reject shallow history rather
than treating a shallow boundary as an introduction. Validate working and staged
state before assessing; retain full SHAs as internal verified evidence.

Assessments are immutable JSON files outside definitions. Explicit predecessor IDs
order reassessments without wall-clock inference; concurrent tips are conflicts until
an explicit reassessment supersedes them. Use atomic publication and exclusive lock
for cooperating writers, validate before writes, and do not commit automatically.

Add a new decision for this production mechanism without rewriting historical
prototype evidence. Test direct/indirect currency and historical failures with real
repositories; update both protocol representations and working state.
