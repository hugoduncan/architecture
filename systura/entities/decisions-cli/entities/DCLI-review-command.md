# DCLI-review-command Review and authoring commands

## Definition

Public routes: current, resolve, history, status, find, node, graph, validate;
preview-pin/apply-pin; preview-revision/apply-revision; and
preview-init-marker/init-marker. Reads normally select HEAD; status defaults to
working, while resolve/history use retained occurrences. Arguments constrain explicit
judgments and exact-commit selectors. The run handler creates result envelopes and
selects read projections or preview/apply authoring.

## Boundary

The command name review does not mean approval. Find uses exact IDs or literal
case-insensitive title substrings, not the Entities discovery rule. Graph/validate
do not resolve retained pins or require relationship-index byte equality. All read
routes capture current states and recheck inputs, including retained-history routes.

## Identity rationale

Explains the public route grouping and how it selects distinct shared services.

## Kind labels

- command-family

## Source locators

- scripts/systura_review.py — arguments, run, author, main

## Relationships

### part-of DCLI-cli responsibilities

Supplies this responsibility within DCLI-cli.

### uses DCLI-invocation

Delegates parsing/invocation/reporting through cli.main and constructs common envelopes.

### uses DCLI-capture

Captures HEAD/index/working and pending context, then rechecks inputs before returning a read result; applies recapture post-write state.

### uses DCLI-graph-projection

Builds selected-state discovery, node, graph, validation, and current-node metadata.

### uses DCLI-freshness

The status route reports direct reviewable edge freshness.

### uses DCLI-retained-history

Resolve/history and status use retained occurrences; no latest-state substitution.

### uses DCLI-conflicts

Validates supplied manifests. Current, status, resolve, and history apply their scoped identity checks; structural graph projections do not infer conflicts.

### uses DCLI-authoring

Builds the selected pin, revision, or new-marker proposal from explicit caller judgments.

### uses DCLI-publisher

Presents previews and applies the selected saved authoring proposal through a fresh-computation callback.
