# DCLI-apply Apply a saved preview

## Definition

Loads and checks the saved request/token, retains saved conflict paths when the apply
option was omitted, verifies repository and operation equality, and refuses an existing
journal. Invokes a fresh-computation callback and compares its complete request with
the saved one. Supplies another computation check immediately before publication,
then returns request/before/after for the result presentation.

## Boundary

Caller holds the operation lock. The token is not access authorization. The callback
is recomputed, not trusted cached bytes; it may execute more than once. No-op writes
still recheck. Post-write catalog/result capture is performed by the command handler.

## Identity rationale

Separates preview identity/freshness checks from physical file publication.

## Kind labels

- operation

## Source locators

- scripts/systura_publish.py — apply

## Relationships

### part-of DCLI-publisher responsibilities

Supplies this responsibility within DCLI-publisher.

### uses DCLI-request

Compares the validated saved request with the freshly computed request.

### uses DCLI-coordination

Requires a held operation lock and checks journal admission.

### calls DCLI-publish-files

Directly calls publish with recomputed bytes and the immediate recheck callback.
