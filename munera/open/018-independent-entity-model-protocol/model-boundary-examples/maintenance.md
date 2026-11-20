# Adopted maintenance cases

These are design checks for EM-D20, not implemented file-maintenance tests.

- Rename an entity display name: update its heading/catalog name while retaining
  the full ID and filename. A semantic interpretation change still needs review.
- Move a model within active placement: preserve IDs and revision after justified
  non-materiality review; update catalog paths and supported affected navigation.
  Do not use this operation to cross active/retired placement.
- Retire then restore: use the selected whole-directory/catalog transitions,
  revision advances, and separate commits. Display-name or directory repair does
  not substitute for lifecycle operations.
- Preview returns changed files/diffs without writes. Explicit apply leaves pending
  work; it does not stage or commit, discard unrelated edits, or overwrite destinations.
- An entity formerly in the index is absent: reindex cannot silently omit it. Require
  explicit reviewed membership removal or a located move; material changes need
  their separately selected revision action. Missing models are reported.
- Reindex rejects duplicate IDs, invalid definitions, unresolved endpoints, and
  unsupported relations. It derives catalogs without changing definitions or making
  semantic judgments. A stale-index read fails rather than invoking it automatically.
- A model move leaves bare-ID relationship headings unchanged. Supported navigation
  from retired sources is included in repair; logical IDs, revision references,
  exact commits, and external citation meaning remain unchanged.
- Affected unsupported navigation syntax causes rejection rather than a guess.
  The preview states repair scope and unresolved external consumers; it cannot
  promise all external links were found or repaired.
- Entity-ID rename, transfer to another model, or model merging is outside ordinary
  name/path maintenance and cannot be inferred from a filesystem change.
- An interrupted move leaves an inconsistent catalog: report incomplete maintenance,
  not a successful result. The protocol does not prescribe locks or journals.
