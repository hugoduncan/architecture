# SCLI-diagnostic-order Diagnostic ordering key

## Definition

Returns an ordering tuple of location, line, code, source, kind, and target.
Missing or false text values become empty strings; a missing or false line becomes 0.
The last three components order the described edge.

## Boundary

Computes the key only. Does not sort a collection, validate diagnostics, or include
message/severity in ordering. No local lambda or individual field becomes an entity.

## Identity rationale

Its ordering rule is an independently useful observable reporting behavior.

## Kind labels

- operation

## Source locators

- scripts/systura_cli.py — diagnostic_order

## Relationships

### part-of SCLI-boundary responsibilities

Supplies this responsibility within the shared CLI boundary.
