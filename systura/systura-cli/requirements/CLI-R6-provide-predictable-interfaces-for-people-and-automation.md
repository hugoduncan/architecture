# CLI-R6 Provide Predictable Interfaces for People and Automation

Revision: 1

## Subject

The CLI's discoverability, result interpretation, repository targeting, and failure contract.

## Required outcome or constraint

Make supported operations, inputs, scope, prerequisites, and effects discoverable from
help and usage guidance. Let people inspect results and automated callers distinguish
successful computation, outstanding model work, and operational failure without
reverse-engineering implementation internals or scraping incidental progress prose.

Identify the repository and state to which results apply. Reject invalid or unsupported
requests explicitly, without silently selecting another identity or operation. Report
limits and nonconformance honestly; a successful report can contain outstanding work
and must not become an approval gate by implication. Do not require caller knowledge
of Python module internals, undocumented schemas, or hidden side effects.

## Rationale/source

The user requested a persistent systura-cli model starting with big-picture CLI goals.
This candidate product requirement is derived from the current command responsibilities
and intended protocol behavior, not an assertion that observed implementation choices
are mandatory. See [tooling observations](../tooling-observations.md) for the bounded
inspection and current gaps. Task-012 implementation obligations are separately scoped.

## Satisfaction criterion

- From documented help, a caller selects an operation and repository and determines
  whether it reads, previews, or writes before invoking it.
- An automated caller can consume structured results and distinguish invalid input,
  unavailable data, successful reports with outstanding needs, and successful changes.
- Invocation against the wrong/missing repository fails or identifies explicit targeting;
  it never silently operates on a different model.
- Documented examples and observed output agree, including current implementation limits
  and the distinction between freshness, structural success, and semantic approval.

These are proposed acceptance scenarios, not executed evidence or measured benefits.

## Relationships

- Related to: [CLI-R1 — Operate Systura Models Reliably from the Command Line](CLI-R1-operate-systura-models-reliably-from-the-command-line.md)
