# R8 Keep References Compact

## Subject

Authored references to Systura propositions and their historical versions.

## Required outcome or constraint

References must be compact without sacrificing unambiguous identification or
historical retrieval. Authors must not be required to repeat titles, paths, or
other metadata that can be deterministically recovered from the referenced state.
Permit a concise version identifier rather than requiring its longest encoding.

Compactness must not depend on guessing: unresolved or ambiguous references must
fail explicitly. A reference must not silently select a different state as the
repository evolves. This requirement concerns authored reference payloads, not
human-readable labels generated for navigation or internal canonical identifiers.

## Rationale/source

The user requested compact references after questioning mandatory historical paths
and full commit SHAs. Redundant metadata increases authoring burden and context
usage without adding identity when it is already available in retained history.

## Satisfaction criterion

- Author a historical version reference without a path or title. Recover its unique
  proposition definition and metadata from retained repository information.
- Accept a concise unambiguous version identifier without requiring its full-length
  encoding; permit the full encoding where useful.
- Reject ambiguous, missing, or invalid version identifiers rather than guessing or
  substituting the latest proposition state.
- Move or rename the current definition. The historical reference still identifies
  the same recorded state without manual path repair.
- If repository growth makes a concise identifier ambiguous, report the ambiguity;
  lengthen it only using verified evidence of the intended original state.

No globally minimal character count or measured token saving is claimed. Existing
navigation links may still duplicate metadata pending tooling changes; this does
not weaken the requirement or claim those links already satisfy it.

## Relationships

- Related to: [R7 — Minimize Mechanical Maintenance](R7-minimize-mechanical-maintenance.md)
- Affects: [Q1 — LLM Context Usage](../qualities/Q1-llm-context-usage.md)
- Affects: [Q2 — Maintenance Cost](../qualities/Q2-maintenance-cost.md)
