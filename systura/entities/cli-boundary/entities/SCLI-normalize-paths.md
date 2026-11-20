# SCLI-normalize-paths Normalize conflict file locators

## Definition

Resolves supplied file locators against an explicit cwd or the process working
directory using lexical path normalization, rejects duplicate normalized paths with
a usage catalog error, and returns the paths sorted. It does not resolve relative
paths against the CLI repository root.

## Boundary

Includes path preparation only. Does not follow symlinks as an identity check,
read files, or validate their conflict assertions. None or an empty input produces
an empty list here; the CLI wrapper separately preserves omitted-option None.

## Identity rationale

Captures locator-base and duplicate-handling behavior needed by the common option wrapper.

## Kind labels

- operation
- collaborator

## Source locators

- scripts/systura_conflicts.py — absolute
