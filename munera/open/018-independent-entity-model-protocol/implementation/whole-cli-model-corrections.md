# Whole-CLI model review corrections

Follow-up to the independent review of the initial DCLI trial. The review failed on
two source claims; its other coverage and abstraction checks found no concrete issue.
This record supersedes the earlier trial note's statement that review was still running.

## Corrections

- DCLI-maintenance-proposal now limits HEAD/index/working lifecycle/revision agreement
  and allocation to explicit retire/restore operations. Reindex compares lifecycle
  against the working index row, not HEAD. Coordinated manual lifecycle changes to
  both definition and row can pass without a revision advance.
- DCLI-repository-io now distinguishes rejection of unsafe ancestor/path types from
  capture of managed symlink leaves as Snapshot.symlinks. Catalog validation rejects
  those leaves later; capture alone does not establish catalog validity.

These corrections change asserted behavior and responsibility boundaries. They are
material under the existing Entities rules, not editorial changes. Model purpose,
subject, membership, and entity referents continue, so IDs remain unchanged. DCLI
advances once from pending revision 1 to pending revision 2 for the combined change.
No new protocol or CLI architecture decision is needed. No source code changed.

Revision 1 was never committed; its earlier evidence digest does not provide a retained
Git occurrence. Revision 2 also remains uncommitted. No prior allocation was found in
the managed-path history query across refs and HEAD. Full history validation remains
incomplete; this correction does not create exact historical retrieval evidence.

## Verification

Bounded structural checks passed again: DCLI still has 29 entities and 90 relationships.
Catalogs require no changes because identities, names, paths, and relationship entries
are unchanged. All SCLI model-directory file digests remain unchanged.

Two in-memory source checks passed with bytecode writes disabled:

1. An active HEAD record and a matching retired working definition/index row pass
   reindex admission and proposed-output validation while retaining revision 1.
2. read_blobs records a managed definition symlink as metadata; parsing that snapshot
   then raises invalid-catalog.

No CLI handler, lock, publication, or recovery write was executed. Author follow-up
review confirms both requested corrections against source and these checks. The
independent review covered the prior draft; no independent re-review is claimed.

The corrected pending DCLI directory digest is
`1c40803cc92622a5646c04dc112fc6ed20112a0e35a81cebd1b3232a371029dd`.
It uses the same sorted root-relative path, NUL, bytes, NUL digest procedure as the
original trial. This is evidence identification, not a committed model reference.
