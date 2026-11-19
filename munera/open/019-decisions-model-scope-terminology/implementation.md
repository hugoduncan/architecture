# Implementation notes

## 2026-11-18 — Terminology recorded; migration not started

Created task 019 and D35 at the user's request. Inspected representative catalog,
graph, and viewer uses of entity as grouping metadata. The full interface/history
inventory remains open. Added orientation notes that distinguish selected terminology
from current grammar/tool behavior. No code, public schema, path value, revision
pin, or viewer behavior was changed. D35 adds no relationship assertions.

## 2026-11-19 — Architecture review

- No architectural review feedback. Scope unchanged; task plan and steps not reviewed.
- `ramora/META.md` and `doc/architecture.md` are absent. Used
  `ramora/system-design/INDEX.md`, its metamodel and principles, `AGENTS.md`,
  `systura.md`, D35, and the Systura development, CLI, and viewer descriptions.
- For later compatibility decisions: `systura/systura-cli/INDEX.md` states prototype
  maturity, not a stable public interface guarantee. A breaking rename is not
  excluded on that basis; retained-history and safety obligations still apply.
