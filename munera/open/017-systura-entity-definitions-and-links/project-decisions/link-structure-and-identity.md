# Link structure and identity

These accepted choices continue [project-decisions.md](../project-decisions.md).
They select logical link structure, not Markdown syntax, file locations, revision
rules, or implemented protocol support.

## 15. Keep outgoing assertions in their source record

- **Subject:** Link authority and content.
- **Alternatives:** Separate authoritative edge records; author both directions;
  author outgoing assertions in their source entity record.
- **Chosen alternative:** The source record owns its outgoing links. Each link has
  a relationship type, target ID, optional description, and a required decomposition
  key for Part of. Derive incoming navigation and indexes; author no backlinks or
  separate authoritative edge list.
- **Rationale:** The user accepted source ownership and minimal repeated bookkeeping.
- **Consequences:** A description is required when omission materially changes or
  obscures the assertion. Conditions, contribution, and scope can be prose. No
  assertion-status or evidence fields are introduced. Serialization remains open.

## 16. Identify links by their endpoints and relation

- **Subject:** Link identity and duplicates.
- **Alternatives:** Allocate independent link IDs; identify assertions by their
  logical endpoints, relation, and composition scope where applicable.
- **Chosen alternative:** No independent link IDs initially. Link identity is
  `(source ID, relation type, target ID)`, or
  `(source ID, Part of, target ID, decomposition key)` for composition.
  Permit one assertion per identity. Collect multiple reasons or conditions in
  its description. Distinct relation types can connect the same entities when
  they make distinct claims; do not repeat Calls, Accepts, or Returns as Uses.
- **Rationale:** The examples demonstrate no need for independent edge identity
  or parallel assertions differing only by prose.
- **Consequences:** Description edits retain link identity. Changing an endpoint,
  relation, or Part of decomposition changes it. Revision consequences remain open;
  stable link identity does not imply unchanged meaning. If one description cannot
  accurately express the cases, reconsider relation/entity boundaries rather than
  introduce parallel links without a demonstrated need.

## 17. Scope composition through explicit decomposition keys

- **Subject:** Part of interpretation and cycle checking.
- **Alternatives:** Implicit global composition; kind-derived scope; explicit
  project-defined decomposition keys.
- **Chosen alternative:** Every Part of assertion names a project-defined key with
  a short meaning in a shared glossary. Check self-links and cycles across the
  model within each decomposition. Multiple parents remain permitted. No implicit
  default or cross-decomposition inference applies.
- **Rationale:** The accepted acyclicity rule needs an unambiguous scope without
  forcing every view of composition into one hierarchy.
- **Consequences:** Decomposition keys are not kind labels: they scope composition
  checks. They do not imply directories or require separate entity records. A
  project can use one key. Glossary location, key lifecycle, and file syntax remain
  open; source and target identities do not change merely through navigation edits.

## Illustrative declarations

These show meaning, not a selected serialization:

```text
Source: CLI orchestration
Uses → Optional adapter
Description: Used when the caller selects the optional runner.

Source: Graph discovery
Part of → Systura CLI
Decomposition: logical-structure
```

`Optional adapter` is illustrative, not an inspected or allocated entity. In the
worked examples, `logical-structure` means composition by responsibility within
the named application or library. Another possible key, `code-organization`, would
mean composition of code modules and independently modeled abstractions; it is
not required merely because that example name is available.

Both endpoints must resolve under the selected validation policy. Definitions,
not labels or index presence, determine whether an assertion is semantically valid.
