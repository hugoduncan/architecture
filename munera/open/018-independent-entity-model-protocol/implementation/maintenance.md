# EM-D20 — Previewed maintenance

2026-11-19: The user adopted and authorized committing the maintenance rules.
Recorded EM-D20 at revision 1: preview/apply display-name changes, whole-model moves,
lifecycle transitions, catalog-only reindexing, and bounded navigation repair. Preserve
identity/citations and unrelated edits; require semantic judgments separately. Missing
records cannot disappear through reindexing. Applied changes remain pending until
committed. Coordination/interruption handling is implementation-specific; partial
operations are not valid completed results.

Updated design, examples, decisions, steps, family guidance, and orientation. Moved
the unchanged out-of-scope section to design/scope-limits.md to keep the entry small.
EM-D19 receives navigation to EM-D20 and retains revision 1. EM-D20 adds unassessed
Addresses links to EM-R2 and EM-R3; no existing pin changes. No new repair engine,
lock service, transaction design, parser, or store is implemented.

Catalog validation and regenerated relationship-index checks pass: 179 records,
443 edges, and 155 incomplete pins. Local Markdown targets and whitespace checks
pass. Cases cover names, same-lifecycle moves, lifecycle commits, preview/apply,
missing indexed records, catalog defects, preserved bare-ID links, bounded navigation,
external consumers, semantic-operation exclusions, and interrupted results. These
are design checks, not maintenance-tool conformance or complete requirement satisfaction.

Structural/semantic validation operations and standalone publication remain open.
