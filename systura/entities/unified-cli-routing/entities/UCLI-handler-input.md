# UCLI-handler-input Guarded handler input contract

## Definition

Describe the pair of parsed argument namespace and context dictionary accepted by routing and capability run functions. The namespace carries explicit protocol/group selectors and capability-specific command or operation fields. Context supplies the resolved worktree root and HEAD.

## Boundary

Describes values, not parameter or runtime-object entities. Argument validation precedes repository lookup; context is completed under ownership. Excludes capture internals and a shared schema for every operation argument.

## Identity rationale

Gives the direct callback boundary one reference without treating fields as entities.

## Kind labels

- contract

## Source locators

- Baseline `f83d8a04e6636849c244dccc638dd9ae5514d6b4`: `scripts/systura.py::arguments, run; scripts/systura_cli.py::main`.
