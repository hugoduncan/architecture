# VIEW-D30 Use the systura/2 Same-checkout CLI Contract

Revision: 1

## Subject

CLI integration and compatibility for the Systura viewer.

## Alternatives

- Invoke public commands from the CLI in the viewer's checkout.
- Call private CLI implementation modules.
- Parse model files with an independent viewer implementation.
- Support arbitrary installed CLI versions.

## Chosen alternative

Invoke the same-checkout CLI through bounded subprocesses. Supply an explicit
worktree root and fixed supported operations with validated arguments. Use argument
arrays without a shell. Validate required fields of the [current `systura/2` result contract](../../systura-cli/result-contract.md)
and test the supported command/output subset. Require `model` at grouping-field
locations and reject legacy `entity` keys there, including dual keys. Reject other
result versions; do not add aliases or version negotiation. Preserve exact revision and pin values,
operation diagnostics, and pending-state meaning. Do not retry or repair automatically.

The supported operations must be explicit. Task 014 starts with working-state graph
and node reads; that subset is a task limit, not a permanent restriction on the
product. Its adapter uses a 30-second deadline and terminates and reaps children on
timeout or shutdown. Missing or incompatible output must fail explicitly.

## Rationale

Task 019 selects one coordinated breaking result change for model terminology.
This replaces VIEW-D7’s explicit older result-version choice, not the public CLI
boundary, subprocess controls, or historical source support.

Public command invocation preserves one authority for model rules. Selecting the
CLI from the viewer's checkout bounds the compatibility target without promising
support for arbitrary installed versions. This makes VIEW-D1's public-interface
boundary concrete rather than replacing its delivery choice or the provider
obligations in VIEW-R15 and VIEW-R16.

## Consequences

Process overhead and lossless numeric handling are required. A format marker alone
does not establish compatibility; required fields and operation behavior need tests.
New operations require explicit adapter support. No fallback parser may conceal
missing CLI capabilities. Reduced compatibility scope is an expected benefit, not
a measured performance or reliability result.

Separate command results do not establish one snapshot or review agreement. Future
writes still require the product's publication and request-protection checks. The
read adapter does not establish those obligations or accept the CLI's own tasks.

The Addresses links identify intended contributions and remain unassessed and
unpinned. Read-contract tests do not establish full requirement satisfaction.

## Relationships

- Replaces: [VIEW-D7 — Invoke a Same-checkout CLI Through Bounded Subprocesses](archived/VIEW-D7-invoke-a-same-checkout-cli-through-bounded-subprocesses.md)

- Addresses: [VIEW-R15 — Use the Systura CLI as the Graph Provider](../requirements/VIEW-R15-use-the-systura-cli-as-the-graph-provider.md)
- Addresses: [VIEW-R16 — Use the Systura CLI for Model Operations](../requirements/VIEW-R16-use-the-systura-cli-for-model-operations.md)
- Addresses: [VIEW-R19 — Make CLI Compatibility and Availability Explicit](../requirements/VIEW-R19-make-cli-compatibility-and-availability-explicit.md)
- Related to: [VIEW-D1 — Use Browser-based Local Delivery](VIEW-D1-use-browser-based-local-delivery.md)
