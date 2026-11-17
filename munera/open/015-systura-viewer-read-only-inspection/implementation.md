# Implementation notes

## Design review

- 2026-11-17 architecture review added 3 new design steps.
  - `ramora/META.md` and `doc/architecture.md` do not exist in this repository.
    Architecture sources used: `AGENTS.md`, `systura.md`, the viewer product model
    (`systura/systura-viewer/`), `systura/systura/revision-tooling.md`, and
    `ramora/systura-viewer.md`.
  - The CLI docs show `status --all` without `--state`; the read boundary says
    the CLI was checked on 2026-11-17. Contract tests must confirm this.
  - The pin finding is classed as architectural because it concerns conformance to
    the VIEW-R4/VIEW-D2 agreement value set, not wording.
- 2026-11-17 ambiguity review added 6 new design steps.
- 2026-11-17 inconsistency review added 3 new design steps and extended the
  refresh-regions step to cover history staleness on a state change.
  - Checked against the CLI: `status --all --state head` works; `node` edges carry
    no endpoint revision, lifecycle, or pending fields; `validate` reports
    `node_count`, `edge_count`, `reviewable_count`, `incomplete_count`.
