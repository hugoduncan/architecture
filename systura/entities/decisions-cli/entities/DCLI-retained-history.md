# DCLI-retained-history Retained revision history

## Definition

Builds a classified commit DAG from captured refs plus HEAD, without replacement
object interpretation. Rejects shallow/grafted or unavailable required provenance.
Classifies each state as absent, empty, unnumbered, or numbered, checks adoption
lineage, and groups exact numbered occurrences with all commit provenance. Supports
ID@N resolution, optional full-commit selection, history, known-ID tests, and retained
revision sets for allocation.

## Boundary

Uses each retained state's original layout and content. Does not choose the highest
revision as current, substitute HEAD on mismatch, or infer semantic allocation conflicts
from bytes. Historical availability and explicit caller conflicts are separate checks.

## Identity rationale

Provides the provenance and allocation boundary shared by reads and writers.

## Kind labels

- service

## Source locators

- scripts/systura_history.py — History, load, classify, resolve, history_of

## Relationships

### part-of DCLI-cli responsibilities

Supplies this responsibility within DCLI-cli.

### uses DCLI-repository-io

Reads raw refs, history configuration, and retained blobs without replacement interpretation.

### uses DCLI-catalog-parser

Uses record/edge interpretation within retained catalog classification.
