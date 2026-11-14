# Plan — Systura material-revision and pinned-link tooling

## Approach

Rebuild the Python tooling under `scripts/systura_*.py` around the material-revision
and pinned-link protocol, replacing the SHA/event interfaces without compatibility
layers (R24, D27). One shared catalog/typed-link model (D25) feeds all readers and
writers; a per-invocation retained-occurrence index (D26) serves history; a single
guarded preview/apply publication mechanism (D28) serves all record writers; discovery
and complete graph export are read-only projections of the same captured catalog (D32).
Semantic review remains external (D29); verification uses real temporary Git
repositories plus read-only smoke checks on the actual repository (D30, R25).

Key decisions:

- **Module organization.** Reuse existing module responsibilities: parsing in
  `systura_relationships.py`, Git catalog/occurrence lookup in `systura_versions.py`,
  authoring/publication in `systura_review.py` plus a shared publication helper,
  navigation/lifecycle in `systura_navigation.py`/`systura_maintain.py`. Add
  `systura_catalog.py` for the shared numbered-catalog/typed-edge model (D25) and
  `systura_graph.py` for discovery/export projections (D32). No internal imports
  are required by consumers; all consumption is via CLI JSON.
- **No event ledger.** Delete live event-ledger reads/writes and the old
  `assess`/`check` event commands. Historical assessment JSON files are left
  byte-for-byte untouched and are never parsed as live state.
- **Preserve existing judgments.** The 22 unresolved/adverse relationships and all
  historical choices remain as-is. New/revised Addresses stay unassessed unless a
  committed, non-pending target is explicitly reviewed with captured inputs.

## Frozen command inventory

All commands exit 0 on success, 1 on domain errors (structured JSON error on stdout
with `"error"` object: `code`, `message`, `detail`), 2 on usage errors. All structured
output is JSON on stdout with a top-level `"format": "systura/1"` identifier.

`python3 scripts/systura_review.py <command>`:

| Command | Arguments | Behavior |
|---|---|---|
| `current <ID>` | `--state head\|working` (default head) | Current material revision, lifecycle, location, pending flags |
| `history <ID>` | — | All retained numbered occurrences; each with revision, commit(s), path, exact-availability |
| `show <ID> --revision N [--commit SHA]` | — | Exact retained occurrence content/metadata; error if unavailable or ambiguous without `--commit` |
| `status <ID>` / `status --all` | — | Direct pin freshness per edge: `fresh\|stale\|unassessed\|pending\|unavailable\|invalid\|retired-endpoint` (precedence per review-reporting protocol); never approval |
| `preview-pin <SRC> <KIND> <TARGET> --revision N` | `--known-conflict FILE`… | Non-mutating preview; prints preview token; validates target committed & non-pending |
| `apply-pin` | `--token TOK` | Applies the exact previewed edit; refuses stale token |
| `preview-revision <ID> --material\|--non-material` | `--known-conflict FILE`… | Preview marker advance (caller supplies materiality judgment) |
| `apply-revision` | `--token TOK` | Applies previewed marker change |
| `init-marker <ID>` | `--token TOK` after preview | Initialize `Revision: 1` on an unnumbered new definition; uses the same preview/apply pattern (no direct-apply form) |
| `recover` | — | Guarded recovery of interrupted publication; refuses if later edits touched affected files |
| `find <QUERY>` | `--id` for exact, default literal case-insensitive title substring; `--state head\|working` | R26 discovery; miss = empty `results` array, unknown exact ID = error |
| `node <ID>` | `--content`, `--state` | Selected record metadata, optional content, incoming/outgoing typed edges |
| `graph` | `--state head\|working` | R27 complete graph export |
| `validate` | `--state head\|working` | Structural catalog + Refines validation; incomplete-link diagnostics; never authors pins |

`systura_maintain.py` keeps `build-index`/`check`/repair commands but becomes
pin-preserving and ledger-free. Old commands `assess`, event `check`, and SHA-based
`resolve` are removed; invoking them yields the standard usage error (exit 2).

## Frozen JSON contracts

Common envelope: `{"format": "systura/1", "repository": <abs root>, "head": <sha>,
"state": "head"|"working", "pending": [ids…], …}`.

- **Node object** (find/node/graph): `id`, `entity`, `type`, `title`, `revision`,
  `lifecycle` (`active|retired`), `location` (root-relative path).
- **Edge object** (node/graph): `source`, `target`, `kind`
  (`depends-on|addresses|refines|…` — the authored kinds), `pin` (integer or `null`),
  `reviewable` (bool; true for Depends on/Addresses, false for Refines etc.).
- **graph** adds: `scope: "complete"`, `nodes` sorted by `id`, `edges` sorted by
  `(source, kind, target)`, `reviewable_kinds` array. Empty valid model → empty
  arrays with complete-scope metadata, exit 0.
- **status edge**: `source`, `kind`, `target`, `pin`, `current_revision`, `status`,
  `reason`. No transitive statuses; no approval claims.
- **history occurrence**: `id`, `revision`, `commits` (all retained commits with that
  exact state), `path`, `exact_available` (bool).

## Frozen preview token and known-conflict input

- **Preview token**: `sha256(head_sha + "\0" + git_index_hash + "\0" +
  canonical_json(operation))` hex, where `canonical_json` is the sorted-keys JSON of
  the full operation (command, source, kind, target, pin/revision, exact target file
  blob SHA, known-conflict digests). `apply-*` recomputes all inputs; any change in
  HEAD, index, affected file bytes, or target state refuses with a structured
  `stale-preview` error. Tokens are stateless — nothing is stored between preview
  and apply besides the token string the caller passes back.
- **Known-conflict input**: `--known-conflict FILE` where FILE is JSON
  `{"source": ID, "kind": K, "target": ID, "note": str}`. Any operation whose
  (source, kind, target) matches a supplied known conflict blocks with exit 1 and a
  `known-conflict` error. The tool never discovers conflicts itself.

## Frozen snapshot capture

For `--state working` (discovery/export): record HEAD sha, index checksum
(`git write-tree` result on a temporary index copy is NOT used; instead hash of
`git ls-files -s` output), and `(size, mtime_ns)` of every catalog file before
reading; after building the projection, re-read HEAD, index listing, and file stats;
any difference → `capture-race` error, exit 1, no partial output. HEAD state reads
exclusively via `git show HEAD:path` / `git ls-tree`, never from the worktree.
Pending IDs are computed by comparing HEAD vs index vs worktree per file; staged
bytes are never mixed into working content.

## Frozen adoption-boundary detection

Walk first-parent-inclusive full history of each definition path
(`git log --follow --all -- path` is not used; per-occurrence enumeration uses
`git rev-list --all` + per-commit tree lookup of recorded historical paths). The
**numbered adoption boundary** for an ID is the earliest retained commit in which its
definition contains a valid single `Revision: N` marker. Commits before the boundary
(unnumbered prehistory) are reported as `pre-numbering` and excluded from occurrence
indexing without error. A commit *after* an observed boundary whose definition lacks
a valid marker, or has a malformed/duplicate marker, is **corrupt numbered history**:
fail closed with a structural error naming the commit. Shallow/grafted/replacement
objects making history unavailable → explicit `history-unavailable` error, never a
guessed representative or SHA fallback.

## Risks

- Treating non-material byte differences as conflicts — mitigated: tools never judge
  materiality; only caller-supplied known conflicts block.
- Mistaking unnumbered prehistory for corruption — mitigated by the frozen
  boundary algorithm above with dedicated tests.
- Stale preview inputs applied — mitigated by stateless full-input token recheck.
- Navigation/repair silently advancing pins — mitigated by pin-byte-preservation
  assertions in maintenance tests.
- History enumeration cost on large repos — accepted; measured runtime reported
  without a performance target (per design).
- Smoke checks against the live repo must remain read-only — enforced by running
  only read commands and asserting clean `git status` before/after.

## Slice order

1. **S1 — Shared catalog/link model + parsing (R19, D25).** `systura_catalog.py`,
   rewrite `systura_relationships.py` grammar: markers, final-@ pins, Refines
   validation/cycles, TSV logical projection, diagnostics.
2. **S2 — Retained-occurrence history (R20, D26).** Rewrite `systura_versions.py`:
   occurrence index, adoption boundary, exact commit selection, rewritten-topology
   handling.
3. **S3 — Freshness status (R21, D29).** `status` command: direct pin freshness with
   precedence, no approval/transitivity.
4. **S4 — Guarded authoring/publication (R22, D28).** Preview/apply token,
   known-conflict blocking, init-marker, recovery; remove event ledger and old
   commands (R24 interface break lands with S4).
5. **S5 — Navigation/lifecycle preservation (R23).** Pin-preserving repair/reindex
   in `systura_navigation.py`/`systura_maintain.py`.
6. **S6 — Discovery + graph export (R26, R27, D32).** `find`, `node`, `graph`,
   snapshot capture, independent-consumer test.
7. **S7 — Acceptance matrix, real-repo smoke, docs (R25, D30).** Complete matrix,
   read-only smoke on actual repo, README/help updates, implementation-status
   updates in selected design records.

Each slice includes its tests (real temporary Git repos, stdlib `unittest`) and a
commit; implementation.md is appended per slice.
