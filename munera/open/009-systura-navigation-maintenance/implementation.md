# Implementation record

## Existing dependency assessment

Read all 11 source/target pairs at committed HEAD de50419. Recorded valid compatibility
judgments with individual rationale, including three edges from retired sources D7
and D11. Those reviews do not reactivate superseded policy or claim satisfaction.
Assessment events are uncommitted authored evidence, not durable until committed.
Existing proposition definitions remain unchanged to avoid invalidating these reviews.

## Maintenance implementation and review fixes

Implemented systura_navigation.py and systura_maintain.py: preview diffs, change,
retire/restore, reindex, guarded apply, and recover. Ran preview/apply reindex on this
repository: only proposition indexes and derived edges changed; assessed definitions
were not rewritten. D14 adds two pending dependencies until its first commit.

Review reproduced corrupt old-index path redirection, angle-destination corruption,
multi-backtick literal rewrites, and recovery racing live apply. Fixed old-path
ownership validation, unsupported syntax rejection, exact-length backtick handling,
and shared nonblocking Unix flock ownership. Added real-filesystem/subprocess
regressions. External/fragment links now remain unchanged. Version-pinned Markdown
labels are not retargeted, and assessment JSON is outside the mutation scope.

22 maintenance tests pass. One combined suite run was killed (137); separate runs
passed (18 then-current maintenance + 32 production review + 14 structural + 16
prototype tests). Final maintenance suite has four additional regression cases.
No result was inferred from the killed run. No automatic commit was made.

## Second navigation review fixes

Follow-up review found query/encoded relative links preserved across moves (wrong
base) and incomplete inline-code protection across unmatched runs/multiple lines.
The transformer now distinguishes location-independent URLs/fragments from unsupported
local destinations and scans code spans over whole non-fenced blocks, continuing past
unmatched delimiter runs. Added all reproductions as regressions: 24 maintenance
tests now pass. Live reindex remains idempotent. No assessed definition changed.

## Final checks

All four suites pass separately: 24 maintenance, 32 review, 14 structural, and 16
prototype tests (86 total). Structural validation checks 77 relationships. All 41
Systura Markdown files are below 1,000 words; 147 relative links outside code resolve.
The maintenance, versioning, and review usage copies agree. Reindex preview is empty.

The working tree also contains an external AGENTS.md style change. It was not made
by this task and was left unchanged. No commit has been made.

## Paragraph-boundary regression

The last review found backtick pairing across blank-line paragraph boundaries, which
could hide an ordinary link. Flush prose blocks on blank lines before pairing code
spans. The reported case now rebases the link. Final maintenance count: 25 tests;
combined suite count: 87. The historical counts above describe earlier runs.

## Final follow-up review

The final follow-up review passed. It verified the paragraph-boundary fix, including
empty, whitespace-only, and CRLF blank lines. All 87 tests passed independently,
the two maintenance documentation copies matched, and diff whitespace was clean.
