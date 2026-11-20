# SCLI-argument-parser Argument parser and usage signaling

## Definition

Creates an extensible argument parser with program/description text and raw-description
help formatting. Common options are --root, defaulting to the current directory as a
path, and repeatable --known-conflict FILE. Parser.error raises Usage instead of the
usual parser error exit; the invocation boundary translates Usage to a JSON error.

## Boundary

Combines the parser factory, Parser subclass, and Usage exception. Does not define
command-specific arguments or turn every parser exit into Usage. Ordinary help
handling is distinct from Parser.error; invoke intercepts help options itself.

## Identity rationale

The parser configuration and its failure signal form one reusable argument-handling contract.

## Kind labels

- operation

## Source locators

- scripts/systura_cli.py — parser, Parser.error, Usage

## Relationships

### part-of SCLI-boundary responsibilities

Supplies this responsibility within the shared CLI boundary.
