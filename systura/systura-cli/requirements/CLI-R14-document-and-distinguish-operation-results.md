# CLI-R14 Document and Distinguish Operation Results

Revision: 1

## Subject

Command discoverability, target identification, and consumable results/errors.

## Required outcome or constraint

Provide help describing each operation's inputs, repository selection, effects, and
limits. Return documented machine-readable results and explicit error indications
suitable for automated callers, while keeping diagnostics understandable to people.
Identify the repository/state and scope behind state-sensitive results.

Distinguish operational failure from a successful computation containing outstanding
model work. Do not require scraping incidental progress messages or importing internal
modules. Unsupported requests must fail explicitly rather than silently select an
alternative action or identity.

## Rationale/source

Documented input/result boundaries make the parent human-and-automation interface goal observable without fixing command spelling.
The user requested a small lower-level set for the CLI goals. This is a product
obligation, not a task-012 allocation or a claim of current tool support.

## Satisfaction criterion

- A caller can determine read/preview/write effects and supply a repository from help.
- A script distinguishes invalid input, unavailable data, a report with review needs,
  and successful application using the documented result/exit contract.
- Results identify their scope and state; examples match observed behavior and never
  describe successful computation as semantic approval.

These are proposed checks, not recorded implementation evidence or complete coverage
of the parent goal.

## Relationships

- Refines: [CLI-R6 — Provide Predictable Interfaces for People and Automation](CLI-R6-provide-predictable-interfaces-for-people-and-automation.md)
