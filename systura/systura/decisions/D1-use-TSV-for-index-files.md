# D1 Use TSV for index files

## Alternatives

TSV, CSV, EDN, JSON, YAML

## Chosen

Use TSV.

## Rationale

- The index file entries all have the same fields.
- Fields are simple strings
- One line per requirement or decision, so grep naturally reports found items.
- TSV is most easily parsed with CLI tools
- Minimal syntax
- Maximal compactness

## Relationships

- Addresses: [R1 — Relevant Propositions are Discoverable](../requirements/R1-relevant-propositions-are-discoverable.md)
