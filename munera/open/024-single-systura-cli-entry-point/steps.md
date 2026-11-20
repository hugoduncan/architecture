# Steps

- [ ] Review the design, decision replacement, component boundary, and model scope.
- [ ] Inventory public/imported callers, parser/dispatch contracts, help, and recovery.
- [ ] Run and record a focused baseline before consolidation.
- [ ] Implement the unified protocol/group/operation interface with one execution owner.
- [ ] Remove old public executable routes and any temporary compatibility shims.
- [ ] Migrate all maintained callers, test builders, and the viewer's six reads.
- [ ] Verify help, admission order, global options, `--`, and unsupported routes.
- [ ] Verify dispatcher-owned locking, existing-journal recovery, and operation semantics.
- [ ] Record enduring decisions, replace/retire CLI-D4, and model the routing component.
- [ ] Update maintained guidance and orientation; audit retained historical references.
- [ ] Run relevant CLI/contract and viewer-boundary regressions; record exact results.
- [ ] Map acceptance criteria to evidence, review the diff, and record remaining limits.

Record findings and evidence in [implementation.md](implementation.md). Task creation
and planning do not complete implementation items.
