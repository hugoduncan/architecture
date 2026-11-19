# Approach

1. Capture the starting catalog and paths. Inspect parser, capture, history,
   maintenance, symlink boundaries, and protocol choices before moving files.
2. Introduce explicit layout handling at the existing catalog boundary. Keep new
   writes canonical; admit legacy retained/current baseline inputs only as needed
   for historical retrieval and pending comparison. Preserve original metadata.
3. Migrate files and indexes. Repair relative links based on old/new locations,
   not blind textual prefix insertion. Separate family and Decisions orientation.
4. Record the selected choice and classify conflicting governing records. Preserve
   historical evidence, pins, and revision semantics; update maintained guidance
   and standalone skill paths. Note the Entities proposal in task 018.
5. Run focused parser/history/maintenance/viewer checks and full regression. Inspect
   the real repository catalog, pending state, symlinks, navigation, and stale paths.
6. Review the diff and record results, limits, and follow-up work. Update the state
   snapshot for the new structure. Do not commit or close the task.

## Risks

- Root hard-coding extends into directory capture, safety validation, publication,
  history tree caching, and test fixtures; a parser-only change is insufficient.
- Old HEAD/index and migrated working files coexist until commit; preservation
  checks must not use the working layout to reinterpret historical paths.
- Relative links can change depth even when their destination is not moved.
- Existing decisions D2, D34, and D35 contain path choices or migration limits;
  distinguish historical scope from a material change before altering them.
- Frozen evidence must not be converted into apparent new-layout test evidence.
