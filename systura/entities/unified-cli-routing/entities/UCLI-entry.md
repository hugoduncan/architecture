# UCLI-entry Public CLI entry

## Definition

Expose the repository-local systura.py command and connect argument admission, selected-handler routing, and help selection to the shared invocation owner. Return its process exit code.

## Boundary

Includes main and script execution. Excludes alternate public entry points, subprocess forwarding, and shell installation.

## Identity rationale

Separates the supported public entry from reusable internal capability modules.

## Kind labels

- responsibility

## Source locators

- Baseline `f83d8a04e6636849c244dccc638dd9ae5514d6b4`: `scripts/systura.py::main, __main__`.

## Relationships

### calls UCLI-invocation

Pass the argument, routing, and help callbacks to the single invocation owner.
