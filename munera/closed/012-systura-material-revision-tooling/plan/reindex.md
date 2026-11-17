# Bounded reindex preparation

`reindex --non-material` repairs working navigation/index drift; it is neither an
ordinary catalog read nor migration. The flag affirms the proposed repairs are
non-material; it does not classify earlier authored changes or approve any pin.
Use the shared captured bytes/parser/publisher, not a second permissive catalog grammar.

## Admission and sequence

1. Capture the full maintenance inventory under [snapshots](snapshots.md), including
   prior type indexes, indexed old paths (absence included), all canonical definitions,
   navigation Markdown and output destinations. Validate HEAD and staged catalogs
   normally. Staged title/path drift, unindexed additions, missing/malformed markers,
   unmerged stages and symlinks are errors even if working repair would fix them.
   A coherent staged edit is allowed; staged equality with HEAD is not required.
2. Parse working definitions independently of index equality: require canonical
   headings/locations, unique IDs, valid markers, safe regular files and typed assertion
   grammar. Parse prior working index rows as navigation metadata: four nonempty
   fields, unique IDs/paths, canonical entity/type/lifecycle path ownership, safe paths.
   An existing old path must still belong to its indexed ID. A missing old path is
   permitted only when that same ID has exactly one canonical working definition.
   Malformed rows or ambiguous ownership are not repairable drift.
3. Admit ONLY stale index titles/paths, missing rows for genuinely new numbered IDs,
   stale/missing derived relationship TSV, and supported navigation label/path drift
   caused by the admitted title/path changes. Require every prior indexed ID and every
   HEAD ID still present in working definitions. Every HEAD ID must retain a prior row:
   deleting old indexes/rows must not erase navigation provenance. Prior rows and
   definitions must preserve HEAD identity/entity/type; working definition lifecycle
   must agree with its prior row. A coherent already-prepared lifecycle change may
   differ from HEAD; reindex neither prepares nor reverses it. For IDs absent from
   HEAD, compare their prior rows when present. A repair move stays within entity/type/lifecycle;
   use explicit retire/restore for transitions, not reindex. Reject identity/type/entity
   reassignment, duplicate definitions, missing formerly indexed IDs and unsafe paths.
   New IDs absent from retained history start at 1; a retained ID is not a new addition.
   No marker is inserted, normalized, advanced or rolled back. Existing valid pending
   marker/prose edits remain exact bytes, not materiality judgments supplied by reindex.
4. Build an in-memory authoritative definition map and derived rows. Prior rows provide
   old origins for rebasing moved definitions and repairing supported incoming links.
   Defer only index equality and affected navigation title/path endpoint checks until
   repair. Require declared logical targets, valid pins/kinds and unique triples now;
   never derive identity from stale prose or guess an unknown target. Preserve numbers,
   missing pins, custom labels, standalone citations and examples. Unsupported affected
   syntax fails. Reject unresolved bad links and Refines violations in the proposal.
5. Derive type indexes and relationship TSV, preserving existing empty indexes. Validate
   the COMPLETE repaired working catalog with the ordinary strict validator, including
   endpoint paths/titles, types, markers and Refines. No preview success or write until
   this passes. Apply repeats preparation/validation under the common lock and exact
   request/token rechecks; raw pre-repair bytes, not repaired substitutes, bind capture.

Current validation errors carry `error.detail.input_state: head|index|working` and
offending ID/path diagnostics; no preview payload or verified pending claim.
No staged repair is offered: unstage the incoherent edit or make it a complete valid
staged catalog explicitly. Ordinary reads, relationship build, other maintenance
commands and historical catalogs gain no reindex exception. New unnumbered drafts use
init-marker's separate bounded adapter. Known-conflict rules remain unchanged.

## Pending projection without a fictitious valid input catalog

For preview, HEAD and staged pending comparison uses their validated catalogs normally.
The working preparation view is NOT labeled a validated indexed catalog. For each ID
in the union of HEAD, staged, working definitions and prior working rows, working is
pending if exact definition bytes or definition-derived metadata differ from HEAD,
OR its prior row differs from HEAD's row (including missing/extra rows). Metadata means
entity/type/title/location/lifecycle; the marker and pins are included in exact bytes.
No fallback to stale row titles/paths as authoritative definition values. A malformed
input yields an error, never an empty verified pending array.

Preview `pending` is the sorted union of staged and pre-repair working differences,
not the hypothetical repaired catalog's pending set. It includes manual moves/titles,
new unindexed IDs and stale-row-only differences; derived relationship TSV drift alone
adds no IDs. Navigation-only edits outside definitions add no proposition pending IDs.
Apply reports post-write pending from the strictly validated repaired working catalog
and unchanged staged/HEAD catalogs. Thus a stale-row-only repair can clear pending;
a repaired definition remains pending until committed. This intentional distinction
is the common preview-versus-write envelope rule, not inconsistent preview content.

Named acceptance cases are in [follow-up verification](follow-up-verification.md).
