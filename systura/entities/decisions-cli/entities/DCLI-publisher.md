# DCLI-publisher Bound preview and apply publication

## Definition

Supplies manifest capture, canonical JSON/token handling, request binding, diffs,
preview presentation, saved-preview loading, and guarded apply. A preview is a
caller-carried request with a content hash, not server-side session state. Publication
uses fresh proposal computation, exact comparisons, a recovery journal, and verified
working-file replacement under a lock held by the caller.

## Boundary

Does not infer authorization from a token or prove semantic correctness. It does not
stage or commit. Cooperating invocations serialize, but arbitrary editors/Git need not
cooperate. Multi-file publication is recoverable, not one atomic filesystem transaction.

## Identity rationale

Captures the shared publication boundary across all writer families.

## Kind labels

- service

## Source locators

- scripts/systura_publish.py — capture, bound_request, presentation, load_preview, apply, publish

## Relationships

### part-of DCLI-cli responsibilities

Supplies this responsibility within DCLI-cli.

### uses DCLI-repository-io

Reads managed files, HEAD/refs/index/configuration and inventory for exact manifests.

### uses DCLI-request-validation

Rejects malformed saved request structures before dispatch or token comparison.

### uses DCLI-request

Builds and verifies the caller-carried operation/capture/proposal contract.

### uses DCLI-proposal

Uses request/before/after values from validated writer proposals; the public request is a different contract.
