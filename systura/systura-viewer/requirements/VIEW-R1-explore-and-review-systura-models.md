# VIEW-R1 Explore and Review Systura Models

Revision: 1

## Subject

The Systura viewer as a user-facing product.

## Required outcome or constraint

Enable a person to explore a Systura model, inspect its declared links and consistency
findings, and explicitly confirm that an outdated reviewable link needs no source
change. Record that confirmation by updating only its reviewed target revision.
Keep exploration read-only until the person authorizes a specific write.

Distinguish structural checks, revision freshness, and human judgments about meaning.
Do not present any of these alone as model approval or requirement satisfaction.

## Rationale/source

The user requested a separate systura-viewer model for exploration, consistency inspection, and updating outdated links after a no-change judgment.

## Satisfaction criterion

- A person finds a proposition, follows a declared relationship, inspects a finding,
  compares the review basis with the current target, and confirms one eligible link.
- The resulting diff changes only the selected pin, leaves the source material
  revision unchanged, and remains pending until explicitly committed.
- Exploration and cancelled review leave repository files unchanged.

These are proposed acceptance checks, not implementation or evaluation evidence.
