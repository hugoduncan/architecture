# CLI-D4 Require Explicit Decisions Selection on Current Entry Points

Revision: 2

## Subject

Protocol selection during the transition from the three existing Decisions CLI
entry points to CLI-D3's unified public CLI.

## Alternatives

- Keep an implicit Decisions default or compatibility aliases.
- Require a protocol option flag.
- Require positional protocol selection on the existing entry points.
- Consolidate the executable and add protocol selection in one change.

## Chosen alternative

Require literal `decisions` after global options and before the operation in
`systura_review.py`, `systura_maintain.py`, and `systura_relationships.py`.
Reject unscoped, misplaced, unknown, and unsupported protocol selections before
repository admission, including lock, conflict-file, and journal access. Do not
provide a default, compatibility alias, or `--protocol` alternative.

Keep informational help available without a protocol or repository. Preserve help
recognition before `--` and literal operation operands after it. Retain existing
operation semantics, result fields, and the `systura/2` marker.

## Rationale

The user requested explicit Decisions scope after selecting CLI-D3. Positional
selection follows that command-group direction. Retaining the existing entry points
bounds the migration without selecting a competing separate-CLI architecture.
The exact positional grammar and no-alias policy are task-design choices.

## Consequences

The syntax change breaks existing callers; maintained callers and guidance must
migrate. Decisions operations remain independent of Entities data and validity.
Executable consolidation, Entities operations, and cross-protocol analysis remain
separate work. This transition does not complete CLI-D3 or change prototype maturity,
preview/apply policy, publication safety, or semantic review responsibilities.
No new component is selected. Test success does not establish approval or conformance.

## Relationships

- Related to: [CLI-D3 — Use One CLI with Explicit Protocol Command Groups](../CLI-D3-use-one-cli-with-explicit-protocol-command-groups.md)
- Related to: [CLI-D2 — Use Optional Preview and Direct Guarded Apply](../CLI-D2-use-optional-preview-and-direct-guarded-apply.md)
