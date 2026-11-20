# DCLI-navigation Bounded Markdown navigation repair

## Definition

Transforms supported relative inline links for path/title changes, including links
inside moved definitions. Preserves revision pins, exact-citation labels, external URLs,
fenced blocks, and code spans. Detects unsupported affected navigation and rejects it
rather than guessing a rewrite.

## Boundary

Not a general Markdown parser, semantic reference migration, or proof that every
external consumer is repaired. Does not change relationship bases or perform disk I/O;
maintenance supplies text, original/destination paths, moves, and title mappings.

## Identity rationale

Keeps syntax-limited navigation transformation separate from identity and file moves.

## Kind labels

- service

## Source locators

- scripts/systura_navigation.py — rewrite, prose, transform_link, validate_remainder

## Relationships

### part-of DCLI-cli responsibilities

Supplies this responsibility within DCLI-cli.
