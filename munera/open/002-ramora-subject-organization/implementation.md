# Implementation notes

## 2026-11-12 — Scope

Interpret system-design as a top-level subject within ramora, retaining
ramora/INDEX.md as the protocol entry point. Move the existing architecture index
unchanged to system-design/INDEX.md. Existing viewer work is unrelated and remains
untouched.

## 2026-11-12 — Completed relocation

Moved all 120 existing documents with git mv, preserving contents byte-for-byte.
Created a new root subject index linking to system-design/INDEX.md. All 186 local
Markdown file links resolve; no inbound references required adjustment. Staged
and unstaged diff checks passed. Task remains open for human review.
