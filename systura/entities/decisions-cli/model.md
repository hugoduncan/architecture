# DCLI Decisions CLI responsibilities

Revision: 2

## Purpose

Explain the whole Decisions CLI through public command responsibilities, shared
services, and exchanged data contracts. Support reasoning about reads, explicit
judgments, proposed edits, publication safety, and recovery without a function inventory.

## Subject

The Decisions command-line implementation entered through systura_review.py,
systura_relationships.py, and systura_maintain.py, coordinated by systura_cli.py.

## Scope

Include all public command families and the shared services in systura_authoring,
systura_capture, systura_catalog, systura_conflicts, systura_graph, systura_history,
systura_navigation, systura_publish, and systura_request. Describe the inspected
implementation, not a proposed redesign or proof that protocol requirements are met.

Exclude the viewer, browser assets, tests as components, standard-library internals,
Git internals, runtime objects, individual parameters/fields, and complete call graphs.
Git and the filesystem are environmental dependencies described in prose. Writes
change working files, not Git staging or commits. The CLI reads and writes Decisions
records; this model does not claim that the CLI implements the Entities protocol.

## Membership criteria

Include a public command family, cohesive implementation service, independently useful
operation, or value contract when it needs its own reference to explain an end-to-end
CLI responsibility. Group declarations by meaning, not one entity per file or function.
Selected safety operations are separate because their conditions and sequencing differ.

All relationships and vocabulary resolve inside DCLI. The narrower SCLI model describes
overlapping source under a different boundary; DCLI neither imports its entities nor
claims equivalence, replacement, or shared lifecycle. Matching locators are evidence
of source overlap, not shared model identity.

## Origin

Manual source inspection for task 018 at repository commit 09fdfbff1d9bdd5580f591d642d07c71a7665826.
The thirteen scoped Python source files match that commit. Source locators use file
paths and symbols at this baseline; they are not continuously synchronized assertions.
The baseline identifies source evidence, not a committed occurrence of this new model.
