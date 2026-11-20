# DCLI-repository-io Repository and snapshot access

## Definition

Reads Git commits, the stage-0 index, working Decisions files, repository identity,
HEAD, refs, and shallow/graft/index observations. Captures exact definition/index bytes,
symlink information, and working inventory for later race checks. Supports historical
legacy Decisions layout, including explicitly indexed legacy entities-name records,
without treating independent Entities model data as Decisions content.

## Boundary

Rejects unsafe ancestor/path types and unmerged index entries. Some capture adapters
record managed symlink leaves in Snapshot.symlinks rather than reject them immediately;
subsequent catalog validation rejects those managed symlinks. A captured snapshot is
not therefore a validated catalog. Git object and filesystem implementation details
remain environmental dependencies. This service collects bytes and observations;
catalog parsing supplies semantic structure.

## Identity rationale

Separates repository observation from catalog interpretation and operation coordination.

## Kind labels

- service

## Source locators

- scripts/systura_catalog.py — worktree_root, repository, commit_snapshot, index_snapshot, working_snapshot, observe_repository, observe_refs, read_blobs, markdown_paths

## Relationships

### part-of DCLI-cli responsibilities

Supplies this responsibility within DCLI-cli.

### uses DCLI-snapshot

Produces exact-state snapshot values for parsing, capture, and retained-history work.
