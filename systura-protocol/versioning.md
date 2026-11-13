# Proposition versions and historical references

A logical proposition ID names a continuing requirement, decision, or quality.
A version identifies one retained state, not merely the logical ID.

## Required version changes

Every requirement-definition content change requires a new recorded version.
This includes subject, obligation, scope, applicability, satisfaction criteria,
rationale, relationships, and wording corrections. Every resolution of an Unknown
also requires a new version, for any proposition type and field, including choices,
obligations, assessment methods, and evidence. An unchanged read or reassessment
recorded separately does not itself change a proposition version.

Revising a continuing requirement or completing an Unknown retains the logical ID
but never its version. Introducing a different proposition as a replacement requires
a new logical ID and a Replaces assertion. Do not repurpose IDs for unrelated subjects.

Material changes to an established decision's choice, scope, or applicability, or a
quality's characteristic/assessment meaning still require retirement and a new-ID
replacement. Resolving an Unknown alongside such a change does not exempt it.
Meaning-preserving corrections to those types may retain their logical IDs.
A changed obligation in a continuing requirement now requires a new version rather
than automatic retirement and a new logical ID.

## Baseline version mechanism

Use Git-retained states. Identify a version by logical ID, full commit SHA, and
repository-relative definition path at that commit. The commit must contain that
definition change; unrelated commits do not change versions of untouched records.
No additional TSV column or mandatory definition field is introduced.

Preserve old states in reachable Git history. Uncommitted edits are pending versions,
not durable reviewed states. Record each distinct state intended for review before
relying on it. Committing only a final state does not preserve an intermediate
Unknown resolution. History rewrites must not destroy cited states.

Retirement and restoration must be recorded as distinguishable lifecycle transitions,
even when restoration returns identical text. The definition and its index entry
still move to or from archive locations as specified by the lifecycle rules. Only
one current definition and index entry exists per logical ID. Historical versions
are Git states, not duplicate current definitions.

## Navigation and assessment

Ordinary definition links navigate to logical propositions. On moves, update those
links while preserving their intended targets. Historical citations identify exact
versions and retain the SHA and path at that commit; do not rewrite them to point
to current files or replacements.

A dependency assessment must identify both source and target versions and an
explicit outcome. A changed endpoint, including Unknown completion, requires
reassessment. Prior assessments remain historical and cannot establish current
validity. Review affected dependencies rather than automatically invalidating their
content or redirecting their targets. New evidence may require review without
itself selecting a replacement.

## Implementation boundary

These are adopted version obligations, not adoption of the experimental ledger,
sequential revision numbers, or checkpoint mechanism. Document authority remains.
Assessment storage and automatic review detection remain unresolved. The structural
relationship checker does not validate version citations, enforce commits, or establish
currency. Git-backed history alone does not fully implement dependency review or
eliminate manual maintenance; the evolution requirements remain unmet in those respects.
