# DCLI-capture Current-state capture and race checks

## Definition

Coordinates one working capture with HEAD/index catalog parsing and exact pending
comparison. Reads bind repository observations, refs, working bytes/inventory, and
validated conflict-file digests, then re-observe them before reporting success.
Writers start from a manifest-bound capture and require the current write layout;
bounded init/reindex can defer working catalog parsing. Post-write capture supplies
current pending and diagnostic context.

## Boundary

Does not supply an OS lock or infer materiality. A repeated observation detects
specified input movement, not every possible external race. Pending means exact bytes
or indexed metadata differ from HEAD, not that a semantic change is proven.

## Identity rationale

Connects separately captured states without allowing a mixed-state success claim.

## Kind labels

- service

## Source locators

- scripts/systura_capture.py — current_state, first_capture, read_capture, fingerprint, recheck

## Relationships

### part-of DCLI-cli responsibilities

Supplies this responsibility within DCLI-cli.

### uses DCLI-repository-io

Reads current snapshots and repository/ref observations.

### uses DCLI-catalog-parser

Validates captured HEAD/index/working as required by the operation.

### uses DCLI-catalog

Compares exact record keys for pending IDs.

### uses DCLI-publisher

Writer first_capture uses publish.capture to bind the bytes and input manifest.
