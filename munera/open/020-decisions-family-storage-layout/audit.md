# Migration audit

## Current layout

- Standalone rules: `systura-decisions-protocol.md` and
  `systura-decisions-protocol/`; skill copy matches and its detail link resolves.
- Family orientation: `systura/INDEX.md`.
- Decisions catalogs/models: `systura/decisions/`.
- Protocol development model: `systura/decisions/systura-decisions-protocol/`.
- Entities placement: proposed only; no `systura/entities/` directory created.

## Expected legacy spellings

- Retained Git catalog paths and metadata are original, not aliases to current paths.
- D34 naming and D35 terminology preserve their earlier migration scopes. D38 records
  the separate path choice. D1/D2 retain their old choices as retired records.
- Closed-task artifacts, frozen baseline data, experiments, dated assessment records,
  and old command transcripts remain historical evidence. Ordinary navigation links
  were repaired; literal command/result claims were not reinterpreted.
- Runtime legacy constants, historical admission tests, and fixtures that exercise
  old/new transitions are intentional. `systura/2` is a result marker, not a data path.
- Product/command/skill names remain Systura; no command migration was requested.

## Preserved invariants

`verify-migration.py` compares original identities, titles, types, existing edges and
pins, model rename, selected lifecycle/revision changes, JSON evidence bytes,
packaging, definition links, retained content, and pending state. D1/D2 alone advance
among pre-existing records, because they retire. D36–D38 alone are new IDs.

## Review limits

- Structural validity and tests do not approve relationships. There are 126
  incomplete links; incoming D2 pins remain attached to the retired decision.
- Repository reindex preview is blocked by the pre-existing tracked Markdown skill
  symlink `.psi/skills/terminology.md`. The migration does not relax that navigation
  safety rule or replace the symlink. Clean-fixture maintenance must pass separately.
- No commit or closure is performed. Current model changes remain pending.
