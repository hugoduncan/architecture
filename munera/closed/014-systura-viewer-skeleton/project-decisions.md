# Project decisions for Systura handoff

These choices govern the viewer beyond this task. They are selected by the task
design and implemented in the read-only slice; acceptance remains incomplete. Local numbers below are not Systura IDs.
Keep this document aligned with design changes; record implementation evidence in
implementation.md. Expected benefits below are not measured results.

## 1. Use a dependency-light Python and browser stack

- **Subject:** Viewer runtime and asset delivery.
- **Alternatives:** Python standard library and plain browser assets; web frameworks
  with a frontend build; a desktop wrapper.
- **Chosen alternative:** Python 3.10+ standard-library service with plain HTML, CSS,
  and JavaScript. Package all assets locally; require no frontend build or extra
  runtime packages.
- **Rationale:** Reuse the CLI's Python prerequisite and minimize prototype setup.
- **Consequences:** Fewer installation dependencies are expected. Routing, rendering,
  and accessibility remain implementation responsibilities. Later framework adoption
  requires an explicit decision change, not a claim of production readiness.
- **Candidate links:** Addresses VIEW-R14/R20; Related to VIEW-D1.

Handoff: [VIEW-D4 — Use a Dependency-light Python and Browser Stack](../../../systura/decisions/systura-viewer/decisions/VIEW-D4-use-a-dependency-light-python-and-browser-stack.md).
The launcher, standard-library HTTP service, and packaged browser modules implement
this choice. VIEW-D1 records delivery, not this stack choice. Addresses links remain
unassessed and unpinned; no satisfaction or acceptance is inferred.

## 2. Use same-origin HTTP and JSON

- **Subject:** Browser/service communication.
- **Alternatives:** Same-origin HTTP/JSON; WebSockets; separately served browser assets.
- **Chosen alternative:** Serve packaged assets and a fixed JSON operation API from
  one loopback HTTP origin.
- **Rationale:** Ordinary request/response calls fit manual reads without streaming
  or cross-origin configuration.
- **Consequences:** Connection and request failures need explicit UI states. This
  transport does not provide review consistency or write authorization.
- **Candidate links:** Addresses VIEW-R12/R20; Related to VIEW-D1/D3.

Handoff: [VIEW-D5 — Use Same-origin HTTP and JSON](../../../systura/decisions/systura-viewer/decisions/VIEW-D5-use-same-origin-http-and-json.md).
The fixed HTTP asset/API routes and relative browser JSON reads implement this
choice. It selects transport without replacing VIEW-D1's delivery choice or
VIEW-D3's write protection. Addresses links remain unassessed and unpinned.

## 3. Bind one foreground service to one worktree

- **Subject:** Repository selection and service lifetime.
- **Alternatives:** One worktree per process; browser-selected worktrees; a background
  multi-repository service.
- **Chosen alternative:** Select a canonical root at startup; changing it requires
  restart. Print the URL, allow an optional port, and stop child operations on Ctrl-C.
  Bind only to 127.0.0.1, with no remote-binding option.
- **Rationale:** Keep the operation destination fixed and the local lifecycle explicit.
- **Consequences:** Multiple worktrees need separate processes/ports. Browser content
  cannot choose an execution root. This makes VIEW-D3's binding restriction concrete.
- **Candidate links:** Addresses VIEW-R13/R18; Related to VIEW-D1/D3.

Handoff: [VIEW-D6 — Bind One Foreground Service to One Worktree](../../../systura/decisions/systura-viewer/decisions/VIEW-D6-bind-one-foreground-service-to-one-worktree.md).
The foreground launcher and canonical-root adapter implement this choice, including
active-child shutdown. It selects lifecycle separately from VIEW-D1 delivery and
VIEW-D3 write protection. Addresses links remain unassessed and unpinned.

## 4. Invoke a same-checkout CLI through bounded subprocesses

- **Subject:** CLI integration and compatibility.
- **Alternatives:** Public command subprocesses; private module calls; an independent
  parser; support for arbitrary installed CLI versions.
- **Chosen alternative:** Invoke the same-checkout CLI with explicit root, fixed
  operations, validated arguments, no shell, and bounded execution time. Validate
  required `systura/1` fields and test the supported command/output subset. Preserve
  exact revision/pin numbers and diagnostics; never retry or repair automatically.
- **Rationale:** Keep one model-rules authority and a bounded compatibility target.
- **Consequences:** Process overhead and lossless numeric handling are required.
  A format marker alone cannot establish compatibility. Missing capabilities fail
  explicitly; new operations need explicit adapter support.
- **Candidate links:** Addresses VIEW-R15/R16/R19; Related to VIEW-D1.

Handoff: [VIEW-D7 — Invoke a Same-checkout CLI Through Bounded Subprocesses](../../../systura/systura-viewer/decisions/VIEW-D7-invoke-a-same-checkout-cli-through-bounded-subprocesses.md).
The process adapter and result-contract validator implement this choice. This records
the invocation and compatibility mechanism, not a replacement of VIEW-D1 delivery
or the CLI-provider requirements. Addresses links remain unassessed and unpinned.

## 5. Use direct semantic inputs before a context framework

- **Subject:** Presentation composition.
- **Alternatives:** Direct intent inputs; a general inherited context framework;
  cosmetic variants selected at every call site.
- **Chosen alternative:** Share proposition IDs across representations and pass
  explicit semantic intent to representation selection. Keep emphasis separate.
- **Rationale:** Support the current representations without speculative machinery.
- **Consequences:** More contexts may justify later changes. Layout must not alter
  identity, relationship meaning, or action eligibility.
- **Candidate links:** Addresses VIEW-R2/R9/R11.

Handoff: [VIEW-D8 — Use Direct Semantic Inputs Before a Context Framework](../../../systura/decisions/systura-viewer/decisions/VIEW-D8-use-direct-semantic-inputs-before-a-context-framework.md).
The list-item/detail presentation inputs and ID-based navigation implement this
choice. This selects the direct-input approach permitted by VIEW-R9, not removal
of its future context/fallback obligations. Addresses links remain unassessed and
unpinned; current representations do not establish full accessibility support.

## 6. Display definition content as literal text

- **Subject:** Definition rendering.
- **Alternatives:** Literal text; sanitized Markdown; embedded authored HTML.
- **Chosen alternative:** Display CLI-provided definition content as text, not HTML.
- **Rationale:** Preserve content with a small, non-executable rendering boundary.
- **Consequences:** Markdown formatting is visible. Relationship navigation uses
  structured CLI data; authored content cannot trigger scripts or external loads.
- **Candidate links:** Addresses VIEW-R2/R13/R20.

Handoff: [VIEW-D9 — Display Definition Content as Literal Text](../../../systura/decisions/systura-viewer/decisions/VIEW-D9-display-definition-content-as-literal-text.md).
The literal DOM renderer and structured relationship controls implement this choice.
It selects rendering, not a replacement for service safety or offline verification.
Addresses links remain unassessed and unpinned.

## 7. Restrict the service's exposed resources and origins

- **Subject:** Local HTTP boundary.
- **Alternatives:** Fixed assets/routes with Host/origin checks; general filesystem
  serving; loopback binding alone.
- **Chosen alternative:** Serve only packaged assets and allowed operations. Reject
  unexpected Host values, cross-origin API requests, and unsupported methods/routes.
  Do not enable cross-origin access or expose arbitrary repository paths. The
  [HTTP request policy](design/http-request-policy.md) specifies the canonical
  numeric loopback Host/port and requires same-origin fetch metadata for read API
  calls. Origin may be absent; a present Origin must match the service origin.
- **Rationale:** Loopback alone does not constrain browser-originated requests.
- **Consequences:** Direct-request tests are required. These checks supplement, not
  replace, VIEW-D3's secret write token when writes are introduced. Direct API
  navigation and clients without fetch metadata are rejected; local programs
  that can supply these headers are not authenticated by this policy.
- **Candidate links:** Addresses VIEW-R13; Related to VIEW-D3.

Handoff: [VIEW-D10 — Restrict Service Resources and Origins](../../../systura/decisions/systura-viewer/decisions/VIEW-D10-restrict-service-resources-and-origins.md).
The fixed asset/routes and HTTP admission policy implement this choice. This adds
a browser request boundary without replacing VIEW-D3 write protection or resolving
its token lifecycle. The Addresses link remains unassessed and unpinned.

## 8. Start with desktop Chromium support

- **Subject:** Supported browser baseline.
- **Alternatives:** One desktop browser baseline; immediate cross-browser/mobile support.
- **Chosen alternative:** Initially support current desktop Chromium; record the exact
  acceptance version. Retain keyboard and narrow-layout checks. Task 014 uses
  accessibility-tree checks, not spoken screen-reader verification; see task decision 7.
  This task limit does not claim full product accessibility satisfaction.
- **Rationale:** Bound prototype verification without removing accessibility obligations.
- **Consequences:** Other engines remain unverified, not inherently incompatible.
- **Candidate links:** Addresses VIEW-R11/R14.

Original handoff (now retired): [VIEW-D11 — Start with Desktop Chromium Support](../../../systura/decisions/systura-viewer/decisions/archived/VIEW-D11-start-with-desktop-chromium-support.md).
Real Chromium checks implement this baseline; the recorded acceptance browser is
Google Chrome 157.0.8103.51. Keyboard, layout, and accessibility-tree evidence do
not establish spoken screen-reader announcements. Addresses links remain unassessed
and unpinned. Other browser engines remain unverified.

Current decision: [VIEW-D12 — Use Desktop Chromium with Basic Accessibility Checks](../../../systura/decisions/systura-viewer/decisions/VIEW-D12-use-desktop-chromium-with-basic-accessibility-checks.md).
It replaces VIEW-D11 after the user narrowed VIEW-R11 to basic accessibility.
Screen-reader acceptance is no longer a product obligation.

## Completion handoff

Review these choices against the completed implementation. For each, add a Systura
`decision` under `systura-viewer`, or identify an existing decision that already
records it. Preserve subject, alternatives, choice, rationale, and consequences;
record the resulting ID/path here. Allocate IDs only then, after index discovery.
Follow Systura revision, recording, and relationship rules. Candidate links require
review; do not invent reviewed pins or infer satisfaction from task completion.
Regenerate/check indexes and distinguish expected benefits from test evidence.

Do not duplicate VIEW-D1's browser delivery, VIEW-D2's review checks, VIEW-D3's write
token, or existing CLI/repository authority requirements. Read-only scope, the initial
two-command subset, list/detail-first delivery, and deferred features are task limits,
not permanent product decisions. Write-token lifecycle remains unresolved.
