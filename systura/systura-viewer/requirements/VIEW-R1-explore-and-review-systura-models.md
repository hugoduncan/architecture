# VIEW-R1 Explore and Review Systura Models

Revision: 3

## Subject

The Systura viewer as a user-facing product.

## Required outcome or constraint

Provide a local development tool for a developer working on their own repository,
using their existing operating-system and repository permissions. Enable the developer
to explore a Systura model, inspect its declared links and consistency
findings, and explicitly confirm that an outdated reviewable link needs no source
change. Record that confirmation by updating only its reviewed target revision.
Keep exploration read-only until the developer explicitly confirms a selected link
update. Do not add a separate viewer access-control system. Leave file diffs, staging,
and commits to normal Git tooling; remote and shared multi-user use are out of scope.

Fit the developer's existing editor, terminal, and Git workflow. Support exploration
and link review without requiring source editing, file-diff inspection, staging, or
commits to move into the viewer.

Distinguish structural checks, revision freshness, and human judgments about meaning.
Do not present any of these alone as model approval or requirement satisfaction.

## Rationale/source

The user requested a separate systura-viewer model for exploration, consistency
inspection, and updating outdated links after a no-change judgment. The user clarified
local developer use without separate access management or built-in file-diff review.
The user also confirmed that the viewer must fit the existing editor and terminal workflow.

## Satisfaction criterion

- A person finds a proposition, follows a declared relationship, inspects a finding,
  compares the review basis with the current target, and confirms one eligible link.
- The resulting diff changes only the selected pin, leaves the source material
  revision unchanged, and remains pending until explicitly committed.
- A developer can use the viewer alongside their editor and terminal without moving
  source editing or Git operations into the viewer.
- Exploration and cancelled review leave repository files unchanged.

These are proposed acceptance checks, not implementation or evaluation evidence.
