# Plan

1. Read every endpoint and record 11 explicit compatibility judgments using the
   production assessment tool. Do not commit automatically.
2. Add a bounded Markdown link transformer and pure planned file-map transformation.
   Discover definition metadata from headings and canonical paths; derive TSV indexes.
   Use existing relationship parser/validator before and after edits.
3. CLI previews by default. Apply with precondition checks and a retained rollback
   journal under Git metadata; individual file writes are atomic. Recovery refuses
   to overwrite later unrelated edits. Document the stable-worktree requirement.
4. Exercise active/retired incoming references, moved outgoing links, empty indexes,
   new definitions, invalid paths/collisions, unsupported syntax, and recovery.
5. Record decision and independent protocol/development usage, run tests, review.
