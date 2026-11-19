# Design follow-ups

- [x] Verify the public compatibility decision against the complete producer/consumer
  inventory (project decision 2). List affected result fields and consumers, any
  grouping inputs, and the required rejection cases for old/unsupported markers,
  missing `model`, legacy `entity`, and dual keys. Confirm that unchanged input
  formats do not receive incidental version changes.
  Evidence: [interface inventory](design/interfaces.md).
- [x] Specify retained-read and optional grouping-declaration cases (project
  decision 3). Identify the recognized headings/labelled-field forms; distinguish
  these from ordinary entity prose. Cover path matching, both labels, mismatches,
  unchanged exact historical content/provenance, and current structured metadata.
  Preserve existing historical support limits rather than adding fallback reads.
  Evidence: [source and retained-read rules](design/retained-reads.md).
- [x] Complete the maintained-document inventory using task decision 3. Classify
  paths or sections as current guidance, historical evidence, compatibility
  reference, or actual entity usage. Identify current contract references that
  need maintained replacements while preserving historical originals.
  Evidence: [document inventory](design/documents.md).
- [x] Define separate acceptance evidence for projection-only catalog preservation
  and edited-definition pending state (project decision 4). Confirm that reviewed
  non-material edits can retain revisions but remain pending until committed;
  no special terminology exemption may suppress normal pending detection.
  Evidence: [preservation cases A and B](design/preservation.md).

- [x] Check the migration inventory and acceptance evidence against project
  decision 5: the `systura/2` result contract must not change the four-column
  headerless index layout, grouping values, or paths. The former acceptance
  exception is removed; compatibility is not an override for preservation.
  Evidence: [stored-index and path checks](design/preservation.md#c-stored-index-and-path-boundary).
