# Git-backed revision and assessment tooling

Close the production-tooling gap left after D12: compact historical references,
current committed versions, pending edits, durable assessments, and dependency
currency reports. Preserve document authority and independently complete protocol
and development instructions.

Acceptance:
- Resolve ID@SHA-prefix without authored paths; reject ambiguity, non-commit objects,
  unavailable history, duplicate IDs, invalid historical indexes/definitions, and
  commits that do not change the named proposition. Derive paths from historical indexes.
- Current version lookup ignores unrelated commits and assessment-only commits;
  distinguishes requirement changes, Unknown completion, retirement and restoration.
  Report dirty/staged/new/deleted endpoint state rather than reviewing pending content.
- Store explicit valid/invalid assessment outcomes with both compact endpoint refs,
  explanation, and verified canonical identities. Retain previous assessments without
  changing proposition definitions; never invent a successful review or redirect targets.
- A current checker reports unassessed, pending, changed bases, invalid outcomes,
  retired-target review context, and indirect affected dependency paths. Cycles terminate.
- Real temporary Git repositories test CLI, historical transitions, invalid input,
  persistence, and review isolation. Existing tooling/tests remain compatible.

Non-goals: automatic semantic validation, historical prose-link rewriting, replacing
Git, changing logical IDs automatically, full R7 mechanical rename automation, or
claiming measured maintenance benefits. Explicitly document history/merge behavior,
assessment ordering, and malformed-state failures. No automatic commits or hooks.
