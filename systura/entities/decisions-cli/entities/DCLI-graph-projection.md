# DCLI-graph-projection Selected-state graph projections

## Definition

Pure projections over validated catalogs produce current node metadata, literal
casefolded title search or exact-ID lookup, node neighborhoods, complete node/edge
export, and structural counts. Selected records/edges supply content; HEAD/index/working
comparisons supply committed-reference and pending metadata.

## Boundary

No filesystem access, parsing, writes, transitive reasoning, or approval inference.
Validate counts catalog nodes/edges and incomplete pins; it does not check relationship
TSV equality or retained pin provenance. Unknown exact IDs fail; empty title search
results can succeed.

## Identity rationale

Keeps reusable discovery projections separate from capture and history services.

## Kind labels

- service

## Source locators

- scripts/systura_graph.py — node, find, neighbourhood, graph, validate

## Relationships

### part-of DCLI-cli responsibilities

Supplies this responsibility within DCLI-cli.

### uses DCLI-catalog

Reads selected records/edges and exact comparison keys; outputs operation payloads.
