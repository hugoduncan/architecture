# SCLI Shared CLI boundary

Revision: 1

## Purpose

Explain how the shared Decisions CLI boundary handles arguments, repository access,
operation invocation, and result reporting. Support independent references to these
responsibilities without turning each source declaration into a model member.

## Subject

The shared boundary implemented in scripts/systura_cli.py and the direct collaborator
contracts needed to explain that boundary. This is not the whole Decisions CLI.

## Scope

Include the shared boundary, selected operations and value abstractions, and direct
repository-safety and conflict-path collaborators. Describe source behavior, not a
proposed redesign. The source is evidence, not an automatically synchronized model.

Exclude individual command implementations, catalog parsing internals, publication
transactions, standard-library entities, runtime objects, parameters, fields,
expressions, local bindings, and call sites. Describe ordering and exception handling
in prose; relationships do not encode a control-flow graph or exception taxonomy.

## Membership criteria

Include an abstraction when a distinct responsibility or interaction at this boundary
needs an independent reference. Group Parser, parser, and Usage as one argument-handling
abstraction. Model result construction separately from the result value contract so
Calls and Returns have distinct endpoint meanings. Include external collaborators
only for the behavior directly used here; membership does not make them constituents
of the shared boundary. The command-handler entity describes a callback contract,
not a particular callback or runtime closure.

## Origin

Manual source inspection for task 018. Primary source: scripts/systura_cli.py at
repository commit 09fdfbff1d9bdd5580f591d642d07c71a7665826. Direct collaborator definitions in
scripts/systura_catalog.py, scripts/systura_publish.py, and scripts/systura_conflicts.py
were inspected at the same source baseline. Source files had no working changes.
The commit identifies source evidence, not a committed occurrence of this new model.
No runtime conformance test or automatic extraction is claimed.
