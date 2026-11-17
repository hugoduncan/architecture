# Project decisions for Systura handoff

These choices govern the viewer beyond this task. They are not implemented or
accepted yet. Local numbers are not Systura IDs.
Candidate links need review; record no reviewed pins.

## Decisions

1. [Compose link evidence from separate public reads with an agreement check](project-decisions/1-compose-link-evidence-from-separate-public-reads-with-an-agreement-check.md)
2. [Require explicit choice among same-revision occurrences](project-decisions/2-require-explicit-choice-among-same-revision-occurrences.md)
3. [Compare basis and current target as labeled literal panes](project-decisions/3-compare-basis-and-current-target-as-labeled-literal-panes.md)
4. [Resolve representation by override, region default, then fallback](project-decisions/4-resolve-representation-by-override-region-default-then-fallback.md)
5. [Keep structural and freshness findings as separate streams](project-decisions/5-keep-structural-and-freshness-findings-as-separate-streams.md)
6. [Provide a model summary and a neighborhood diagram as the overview](project-decisions/6-provide-a-model-summary-and-a-neighborhood-diagram-as-the-overview.md)
7. [Use one global state selector for model reads](project-decisions/7-use-one-global-state-selector-for-model-reads.md)
8. [Accept known-conflict files only at startup](project-decisions/8-accept-known-conflict-files-only-at-startup.md)

## Completion handoff

Review these choices against the completed implementation. For each, add a Systura
decision under `systura-viewer`, or identify an existing decision that records it.
Allocate IDs only at handoff, after index discovery. Record decision 4 as a new
decision that Depends on VIEW-D8 and supplies the defaults, overrides, precedence,
and fallback that VIEW-D8 leaves open. Do not rewrite VIEW-D8 silently. Follow
Systura revision, recording, and relationship rules.
Read-only scope, the read subset, and deferred features are task limits, not
project decisions. Record the resulting IDs and paths here.
