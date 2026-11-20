# Storage decision

## 11. Store models as Markdown with derived indexes (EM-D11)

- **Subject:** Storage layout, content authority, and lifecycle placement.
- **Alternatives:** Separate Markdown definitions and derived TSV indexes; one large
  model file; duplicate snapshots or shared authoritative vocabulary.
- **Chosen alternative:** Use `systura/entities/`. Each model has an authoritative
  `model.md`, one file per full entity ID with outgoing links under `entities/`,
  and model-local `vocabulary.md`. Derived model catalogs discover header paths;
  per-model entity and relationship indexes discover definitions and links. All
  authoritative content remains one revision unit. Retire the whole directory and
  model-catalog entry into archived placement; restore by reversing placement.
  Location is lifecycle state, without an editable duplicate status field. Preserve
  continuing IDs and apply EM-D7 revision/commit rules. Use regular UTF-8 files;
  reject symlinks and escaping paths.
- **Rationale:** The user adopted the layout for selective reading and whole-model
  lifecycle without independent entity versions or shared mutable vocabulary.
- **Consequences:** Retired models remain editable; Git retains exact occurrences.
  Historical reads use historical catalogs/paths. Decisions does not discover or
  own Entities records. The header, entity files, vocabulary, and derived catalogs
  are modeled design components in EM-D11, not implemented software. EM-D12 selects exact index columns and encoding. EM-D13 selects model/entity fields; vocabulary entries,
  link/identifier/path grammar, and repository identifier encoding remain open. No Entities store or tooling is created.
