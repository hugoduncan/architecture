# Record allocation and source baseline

## Allocation check — 2026-11-19

Checked at `f83d8a04e6636849c244dccc638dd9ae5514d6b4` with a clean worktree.
`git rev-parse --is-shallow-repository` returned `false`; `git replace -l`
was empty and `.git/info/grafts` was absent or empty.

Enumerated catalog-changing commits with `git rev-list --all --` for all four
current and legacy active/archived Decisions catalog paths:

- `systura/decisions-index.tsv`
- `systura/archived/decisions-index.tsv`
- `systura/decisions/decisions-index.tsv`
- `systura/decisions/archived/decisions-index.tsv`

For each commit, read catalog blobs with `git ls-tree -r` and `git cat-file blob`.
Deduplicated by blob ID, not by current path. The scan covered 60 catalog-changing
commits and 71 distinct catalog blobs. The only retained CLI decision IDs were
CLI-D1, CLI-D2, CLI-D3, and CLI-D4. CLI-D1 occurs in legacy, current active, and
current archived paths. CLI-D2–CLI-D4 occur under the current Decisions root.

**Selected unused IDs:** CLI-D5 for P1's interface replacement; CLI-D6 for P2's
routing component and guarded delegation. These IDs are not yet authored or
published. Recheck if other model work occurs before authoring. This scan covers
reachable indexed allocations, not unreachable objects or external repositories.

Enumerated all commits that change the retained CLI-D4 definition path, then read
each distinct definition blob. One blob was found, with `Revision: 1`. The next
unused lifecycle revision is **2**. Do not change CLI-D4's established choice in
place: author CLI-D5 with Replaces, then retire CLI-D4 and repair navigation without
redirecting incoming targets or updating pins. Review incoming links separately.

CLI-D2's optional preview/direct apply and coordination rules remain unchanged.
CLI-D3's shared public boundary remains unchanged; this task implements only its
Decisions route. CLI-R16 prototype maturity remains an acceptance constraint.

## Committed source baseline for UCLI

Use existing implementation commit
`f83d8a04e6636849c244dccc638dd9ae5514d6b4` as the source baseline. No empty
baseline commit is needed. Source locations below are from that commit:

| Responsibility or contract | Source location |
| --- | --- |
| Public entry and direct delegation | `scripts/systura.py::main`, `run`, `CAPABILITIES` |
| Protocol/group/operation parser composition | `scripts/systura.py::command_tree`; `scripts/systura_cli.py::parser`, `decisions_parser`, `GLOBAL_OPTIONS` |
| Leading-path help before admission | `scripts/systura.py::help_text`; `scripts/systura_cli.py::main` |
| Argument validation before repository lookup | `scripts/systura.py::arguments`; capability `validate_arguments` functions |
| One guarded invocation and recovery exception | `scripts/systura_cli.py::main` |
| Review handler/parser contract | `scripts/systura_review.py::register_commands`, `validate_arguments`, `run` |
| Maintenance handler/parser contract | `scripts/systura_maintain.py::register_commands`, `validate_arguments`, `run` |
| Relationships handler/parser contract | `scripts/systura_relationships.py::register_commands`, `run` |
| Result envelope, errors, and JSON output | `scripts/systura_cli.py::envelope`, `error_result`, `main` |

Handlers accept `(args, context)` and return result dictionaries. Shared dispatch
constructs context with root and HEAD under the lock, admits explicit validated
recovery, and calls the selected handler while holding ownership. Review and
relationships use `args.command`; maintenance uses `args.operation`. Result JSON
serialization follows handler completion and lock release; do not model serialization
as lock-protected. Operation result construction is inside the guarded call.

The shared dispatch docstring still says “three entry points.” This is stale internal
guidance, not evidence of supported public routes; correct it in the guidance slice.

This evidence selects a source basis, not an Entities revision or conformance claim.
UCLI uniqueness, authoring, catalogs, relationship checks, and preservation of DCLI/SCLI
remain open. Runtime evidence is in the preceding slice records; no new runtime test
was needed for this allocation and source-inspection pass.

## UCLI identity recheck — 2026-11-19

Checked at `2b855edfe5652384dba523d6e674135accd84734` with a clean worktree.
The repository is not shallow, `git replace -l` is empty, and
`.git/info/grafts` is absent or empty.

Enumerated `git rev-list --all --` for both catalog paths:

- `systura/entities/models-index.tsv`
- `systura/entities/archived/models-index.tsv`

For every returned commit, enumerated catalog objects with `git ls-tree -r`
and read each distinct blob with `git cat-file blob`. Checked three-field rows
and compared their first fields exactly. Also read both current working catalogs.
The scan found **1 catalog-changing commit, 2 distinct catalog blobs, and 2 retained
rows**. The only allocated model IDs are **DCLI and SCLI**; the archived catalog
is empty. **UCLI has no collision in these catalogs.**

As a supplementary check, enumerated all commits affecting `systura/entities/`
and inspected all retained `model.md` blobs, including headers not selected through
a catalog. This found 1 branch-changing commit and 2 distinct model-header blobs.
Their headings identify DCLI and SCLI; neither contains UCLI. The selected directory
`unified-cli-routing` does not exist in the working collection.

This establishes availability within current and reachable retained local data only.
It does not cover unreachable Git objects, external repositories, or concurrent
allocations after this check. Recheck if collection changes occur before creation.
No model was authored, no catalog was changed, and historical DCLI/SCLI bytes remain
unchanged. The next step is to read the Entities authoring rules and create UCLI
against the committed source baseline above. This check is not semantic approval
or runtime-conformance evidence.
