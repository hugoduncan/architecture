# Concepts and analysis checks

## Machine, world, and requirement

The **machine** is the software under development. The **problem world** contains
the domains in which its effects matter. Draw the boundary for the analysis at
hand: existing software, a runtime, or a remote service can be a world domain.
Keep boundary alternatives explicit if the scope is not settled.

A **context diagram** identifies the machine, world domains, and interfaces.
A **problem diagram** adds a requirement and its references and constraints.
A **problem frame** describes a recurring problem structure and the concerns
that must be addressed to solve it. It is not a solution pattern.

In Problem Frames, a **world requirement** states a desired condition in the world.
A **machine specification** describes machine behavior at its interfaces. Domain
properties explain how the world behaves independently of the requirement. Do not confuse these three statements.

A useful correctness obligation is:

**domain properties and assumptions + machine specification ⇒ requirement**

This is an argument to establish, not a result obtained by drawing a frame.
Check that the assumptions and specification are jointly possible; contradiction
must not make the implication appear sufficient. Implementation conformance to
the specification is a separate obligation.

## Domains and phenomena

Use these domain characteristics where useful:

- **Causal:** behavior follows relevant causal laws or rules. Examples include
  equipment and an external system with specified behavior. This does not imply
  perfect reliability or complete determinism.
- **Lexical:** symbolic values have relevant structure and can be read, compared,
  or manipulated. Examples include source documents and output files.
- **Biddable:** behavior can be requested but is not fully determined by reliable
  causal rules. People are the usual example. Do not assume that a displayed
  instruction makes a person obey it.

A domain can need different projections for different subproblems. Explain each
projection instead of treating a type label as a full domain description.

**Shared phenomena** occur at an interface between domains: events, states, or
values in which both participate. Record which domain controls each phenomenon.
A command is controlled by its issuer; the resulting physical change can be
controlled by a different domain. Ownership of a business process is not the
same as control of a phenomenon.

Distinguish private world phenomena from those shared with the machine. Required
claims about private phenomena need a justified connection to observations and
controls at the interface. Record sensor delays, data transformations, physical
limits, and other dependencies in that connection.

Problem Frames requirement links have two roles (not ISO constraint categories):

- **Reference:** the requirement mentions phenomena of a domain.
- **Constraint:** the requirement restricts domain behavior or properties.

A constrained domain is also referenced. Keep the constraint distinction visible.
Neither link is an interface or a message flow.

## Five basic frames

These are summaries, not exhaustive definitions. Role names describe the problem,
not mandatory component names.

| Frame | Typical world roles and required relationship | Central concern |
| --- | --- | --- |
| Required Behaviour | A controlled domain must exhibit prescribed behavior under the machine's control. | Can available observations and controls, with the domain's causal properties, establish that behavior? |
| Commanded Behaviour | An operator issues commands; a controlled domain must respond according to the command rules. | Which commands are admissible, what effects do they require, and how do domain limits or competing commands affect compliance? |
| Information Display | An information domain supplies facts; a display must show information about those facts. | Does the displayed information correspond to the world, with the required accuracy, meaning, and timeliness? |
| Simple Workpieces | A user gives edit commands; a lexical workpiece must reflect the permitted edits. | Do command meanings and edit effects preserve the workpiece rules and the required relationship to the user's commands? |
| Transformation | Lexical inputs must yield lexical outputs related by a specified transformation. | Is the input/output relation defined, including validity, completeness, and termination conditions? |

For each match, identify the machine role, actual domain roles, phenomena,
requirement, domain properties, and the resulting correctness obligation.

Do not confuse nearby frames:

- Commanded Behaviour concerns effects in a controlled domain; Simple Workpieces
  concerns edits to a symbolic artifact.
- Information Display reports world facts; Transformation relates symbolic inputs
  and outputs. A report can require both, as separate subproblems.
- Required Behaviour can coexist with Commanded Behaviour, for example an
  automatic safety constraint alongside operator control. Their interaction
  needs its own argument.

A frame mismatch is useful evidence. Refine the boundary, separate concerns, or
retain a custom problem structure. Do not rename a problem merely to fit a frame.

## Concern checklist

Use the applicable checks, not a fixed demand for every system:

- **Reachability:** Can the machine observe enough and influence enough to meet
  the requirement? Does an unobservable distinction change the required response?
- **Correspondence:** Do symbols, measurements, and displays mean what the
  requirement assumes? Are identities, units, and stale values handled?
- **Timing:** Do observation, computation, communication, and domain response
  delays fit the world deadline?
- **Failure:** What happens when a domain violates an assumed property? Which
  outcomes remain required, and which need an explicit scope decision?
- **Human action:** Does the argument depend on commands, consent, understanding,
  or compliance that the machine cannot guarantee?
- **Life cycle:** Are initial states, termination, recovery, and mode changes
  covered by the argument?
- **Composition:** Can subproblem specifications coexist without conflicting
  controls or assumptions? Does one subproblem invalidate another's reasoning?

For each material concern, record a counterexample or analysis obligation and the
evidence that would resolve it. Extra implementation detail cannot repair a false
world assumption.
