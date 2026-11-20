# CLI-D5 Expose Decisions Capabilities through One Entry

Revision: 1

## Subject

The public Decisions command grammar and replacement of transitional executable routes.

## Alternatives

- Retain three scoped executable tools.
- Flatten operations under one Decisions group.
- Provide grouped routing with legacy aliases.
- Provide one grouped entry without aliases.

## Chosen alternative

Use `python3 scripts/systura.py [GLOBAL_OPTIONS] decisions GROUP OPERATION
[ARGUMENTS]`. Select `review`, `maintain`, or `relationships` explicitly. Preserve
existing operation names, arguments, defaults, result scopes, exit codes, and
`systura/2` results. Keep global options before `decisions` and operation options
after the operation. Preserve literal operands after `--`.

Remove the executable interfaces of `systura_review.py`, `systura_maintain.py`, and
`systura_relationships.py`, without wrappers, aliases, or alternate public entry
functions. Retained capability modules must reject direct execution nonzero without
repository access. Migrate maintained callers, including all six viewer reads.

Provide repository-independent help at entry, protocol, group, and operation levels.
An exact help flag before the first `--` selects help even beside invalid arguments.
Select the deepest recognized leading command path, ignoring help flags between
command words and consuming global-option values before protocol selection. Stop at
a missing value, unknown or misplaced token, or `--`; do not scan ahead to resume.
A help flag cannot supply a missing global value. Operation arguments cannot alter
help depth. Other invalid invocations return one usage error before repository admission.

This replaces CLI-D4's transitional interface and implements only the Decisions
route of CLI-D3. Entities and analysis remain unsupported. Decisions operations
must not depend on unrelated Entities data. No installed shell command is selected.

## Rationale

The user requested one entry with the three existing capabilities as Decisions
subcommands. Explicit groups retain capability meaning while giving callers one
place to discover commands. Removing aliases avoids multiple supported interfaces.

## Consequences

Invocation syntax breaks and maintained guidance must migrate. Historical evidence
retains its original meaning. CLI-D2's optional preview, direct apply, semantic
inputs, locking, and recovery remain unchanged. CLI-R16's prototype maturity remains
unchanged. Tests and structural checks do not establish semantic approval, measured
improvement, production readiness, or future feature delivery.

## Relationships

- Replaces: [CLI-D4 — Require Explicit Decisions Selection on Current Entry Points](archived/CLI-D4-require-explicit-decisions-selection-on-current-entry-points.md)
- Related to: [CLI-D3 — Use One CLI with Explicit Protocol Command Groups](CLI-D3-use-one-cli-with-explicit-protocol-command-groups.md)
- Related to: [CLI-D2 — Use Optional Preview and Direct Guarded Apply](CLI-D2-use-optional-preview-and-direct-guarded-apply.md)
- Addresses: [CLI-R6 — Provide Predictable Interfaces for People and Automation](../requirements/CLI-R6-provide-predictable-interfaces-for-people-and-automation.md)
- Addresses: [CLI-R14 — Document and Distinguish Operation Results](../requirements/CLI-R14-document-and-distinguish-operation-results.md)
