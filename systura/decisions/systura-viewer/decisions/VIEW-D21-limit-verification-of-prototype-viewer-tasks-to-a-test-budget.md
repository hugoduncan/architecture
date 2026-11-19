# VIEW-D21 Limit verification of prototype viewer tasks to a test budget

Revision: 1

## Subject

The test and acceptance-evidence scope of viewer tasks that start after task 015,
while the viewer has prototype maturity (VIEW-R14).

## Alternatives

1. Keep the task-014 and task-015 method. Each acceptance clause gets real Git,
   CLI, process, HTTP, or Chromium evidence. Mutation checks show that each test
   finds missing behavior.
2. Use a test budget:
   - Pure tests for viewer logic (`viewer/tests/*.test.mjs` style).
   - Contract and HTTP-policy tests for each new or changed CLI read or service route.
   - A small real-browser smoke set: one or two tests for each main user flow.
   - Direct real-repository evidence for the obligations that VIEW-R14 does not
     waive: data preservation, explicit link confirmation, revision identity,
     untrusted content, and honest reporting.
3. Use mock-based tests only.

## Chosen alternative

Alternative 2. A task design states its test budget in its acceptance criteria.
Add a real-browser, process, or offline test only when pure, contract, and smoke
tests cannot show the behavior. Do not write one browser test for each acceptance
clause, control type, or layout width. Mutation checks are optional.

## Rationale

VIEW-R14 sets prototype maturity and does not require general hardening beyond
the agreed product scope. Task 015 used alternative 1. It added about 1,400
lines of viewer code and about 6,900 lines of tests. This is a test-to-code ratio
of about 5 to 1. The browser tests are slow: in one run, 6 focused tests took
about 28 s. The user found this test volume too large for a prototype.
Alternative 3 does not give evidence against the real CLI. VIEW-R15 and VIEW-R16
need this evidence.

## Consequences

Expected: smaller and faster test suites, and less maintenance effort for each
task. These benefits are not measured.

Costs and limits: less clause-level evidence. Browser regressions outside the
smoke set can stay unseen until manual use. Acceptance summaries must name the
clauses that have only pure-test or manual evidence.

The non-waived obligations keep direct evidence. This applies specially to the
deferred write task (VIEW-R7, VIEW-R8, VIEW-D2, VIEW-D3), because writes can
change the repository.

The task-014 and task-015 tests stay. This decision does not remove them. A
separate task can reduce them. A change to a higher maturity level needs a
revision of VIEW-R14 and of this decision.

## Evidence and review limits

The source is the user's review of task 015, which found too many tests for a
prototype. The line counts come from `git diff --shortstat` over the task-015
commits. Reviewable links remain unassessed and unpinned. This record does not
establish approval or satisfaction.

## Relationships

- Addresses: [VIEW-R14 — Maintain Prototype Maturity](../requirements/VIEW-R14-maintain-prototype-maturity.md)
- Related to: [VIEW-D12 — Use Desktop Chromium with Basic Accessibility Checks](VIEW-D12-use-desktop-chromium-with-basic-accessibility-checks.md)
