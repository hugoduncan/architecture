# Execution boundaries and verification

Part of the [implementation plan](../plan.md).

### Boundaries

- Keep the six operations: graph, node, validate, status, history, resolve.
  Leave `reads.mjs`, `changes.mjs`, `driver.mjs`, `queue.mjs`, regional read
  semantics, service routes, and CLI unchanged.
- Preserve ordering: open reads graph, validate, status-all; selection reads node,
  then source status; Refresh reads graph, selected detail, open evidence, then
  findings. State change omits evidence reads. Evidence reads working status,
  HEAD source, HEAD target, then conditional retained basis. History stays explicit.
- Filters, graph modes, bundles, drawer, and pane width cause no reads. Graph
  navigation uses the existing selection action. Preserve Back and obsolete-read
  rejection.
- Keep separate observations and failures (VIEW-D13/D17), exact revisions,
  literal definitions (VIEW-D9), retained history, and evidence agreement rules.
  No writes, judgment, or approval claim.

## Risks and design reconciliation

No blocking design question remains. These reference differences are resolved:

- “Only the graph read” governs overview structure; attention is a separately
  attributed freshness annotation, as required elsewhere in the design.
- Mockup map coordinates depend on width. Fixed product coordinates follow the
  stronger design rule and preserve VIEW-D16's CSS-only space adaptation.
- Historical notes that defer overview modes are superseded by confirmed scope.
- Threshold tuning is allowed in prose, but acceptance names 6/8; keep them.
- The mockup's majority bundle status and synthetic stale data are not evidence.

Main risks are focus loss during rerender, hidden CSS overrides, long rows,
large attention sets, and stale cross-read annotations. Test those boundaries,
not every control permutation. Do not claim large-model performance.

## Slice order

1. Baseline and observation-safe pure presentation inputs.
2. B2 shell, compact rows/provenance, evidence placement, and findings drawer.
3. Interactive neighborhood, attention, bundles, and compact wrap.
4. Top-level cards, fixed model map, and Widen graph.
5. Regression, final layout/keyboard checks, documentation, and model handoff.

## Verification budget

Follow VIEW-D21: pure tests for algorithms; reuse existing real-browser tests,
with at most one or two smoke scenarios per main flow. No new read/route means
no new contract or HTTP-policy cases. Keep existing behavior, preservation,
identity, hostile-content, and HTTP safety tests. Record pure-only and manual-only
acceptance evidence and skipped checks honestly. See [steps.md](../steps.md) for execution.
