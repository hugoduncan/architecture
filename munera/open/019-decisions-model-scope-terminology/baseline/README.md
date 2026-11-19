# Migration baseline

Captured with tool commit `2fdc1a3c073526167bd2fe2017f8fbc2972ec459`.
These are frozen pre-migration results, not current-contract examples.

- `catalog.bundle`: complete real Git fixture, two retained exact states at R1@1,
  alpha/beta models, retired R9, and D1 Addresses R1@1 across models.
- `fixture.json`: exact commits, tool SHA, original absolute repository path.
- `clean.json` and `pending.json`: CLI argument arrays, complete results, exact
  source/index text, file hashes, and Git staging entries. Pending variant changes
  only working R1. Capture asserts reads preserve bytes and staging.
- `repository.json`: tracked Systura file inventory, all index bytes, archived
  definition hashes, and original staging entries. Compare ID/column-2/path fields
  separately from later allowed title edits. The relationship index is also captured.

## Replay

Do not regenerate these artifacts after migration. Clone `catalog.bundle` at the
absolute `repository` path in `fixture.json` (first check that the path is absent).
This retains the repository value in every result without normalizing it. If that
path is unavailable, record this limitation rather than silently normalizing fields.
The temporary source repository was removed after capture.

For each variant, reset to the second fixture commit, then write the exact files
from its `storage.files[*].content` without staging. Check Git staging against
`storage.staging`. Run each recorded command through the current
`scripts/systura_review.py --root PATH`. Compare complete results, normalizing only
`systura/1` to `systura/2` and grouping keys `entity` to `model`. Do not normalize
literal content or other strings. Check storage before and after each read series.

The fixture has canonical type-index row ordering. It has no derived relationship
index: relationship-build and reindex evidence still belongs to slice 5. This
baseline alone does not claim maintenance or new-contract verification.

`capture-baseline.py` uses the existing real-Git test helpers. It refuses to
replace existing evidence. No production component or dependency was added.
