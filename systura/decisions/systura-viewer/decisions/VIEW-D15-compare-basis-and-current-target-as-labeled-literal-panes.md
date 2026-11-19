# VIEW-D15 Compare basis and current target as labeled literal panes

Revision: 1

## Subject

Comparison layout for link evidence.
## Alternatives

Side-by-side literal panes, stacked when narrow; computed line
diff; single pane with a toggle.
## Chosen alternative

Two labeled literal panes with role hooks: side by side
when wide, stacked when narrow. No computed diff.
## Rationale

Keeps historical and current content distinct (VIEW-R6), keeps the
literal rendering boundary (VIEW-D9), and leaves exact diffs to Git (VIEW-R1).
## Consequences

Long definitions need manual comparison. A computed diff needs a
new decision.

## Evidence and review limits

Implemented in task 015. See the [acceptance evidence](../../../../munera/closed/015-systura-viewer-read-only-inspection/evidence-acceptance.md).
Expected benefits are not measured outcomes. Reviewable links remain unassessed
and unpinned; implementation and tests do not establish approval or satisfaction.

## Relationships

- Addresses: [VIEW-R6 — Inspect the Evidence for a Local Link Review](../requirements/VIEW-R6-inspect-the-evidence-for-a-local-link-review.md)
- Addresses: [VIEW-R11 — Support Accessible Exploration and Review](../requirements/VIEW-R11-support-accessible-exploration-and-review.md)
- Related to: [VIEW-D9 — Display Definition Content as Literal Text](VIEW-D9-display-definition-content-as-literal-text.md)
