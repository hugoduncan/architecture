# Adopted reference cases

These illustrate EM-D10; no parser or citation integration is implemented.

- `SYSFCA` identifies a continuing model. `SYSFCA-publication` identifies a
  continuing entity within it. Neither selects a revision or exact content.
- `SYSFCA@3` selects model revision 3. `SYSFCA-publication@3` selects that entity
  within SYSFCA revision 3, not an independent entity revision.
- `SYSKAOS-publication@3` selects a different model and entity. Shared suffixes
  and revision numbers establish no equivalence.
- Two retained commits contain SYSFCA revision 3 with reviewed non-material text
  differences. Revision-only lookup returns their occurrences. Exact selection
  requires the full commit ID as a separate component and matching model/revision.
- A separate commit component names a commit where SYSFCA is revision 4, or where
  SYSFCA-publication is absent: reject the exact revision 3 entity request. Do not
  substitute another occurrence.
- `SYSFCA@0`, `SYSFCA@03`, and `SYSFCA@` have invalid revision syntax. A local ID
  containing `@` is invalid because that character is reserved from identifiers.
- A full commit without the model revision does not constitute the selected exact
  citation. A branch expression is not a full commit object ID under EM-D8.
- An external citation needs repository context as well as reference and, for exact
  content, commit. Repository identifier encoding is not selected here. A current
  path or changed repository location does not replace or change the logical ID.
- Within an occurrence of SYSFCA, a link to `SYSFCA-publication` resolves there.
  Do not put `SYSFCA-publication@3` or a commit on an authored model-local link.
- A link from SYSFCA to `SYSKAOS-publication` remains invalid: a readable full
  prefix is not permission for cross-model links. Historical citation syntax does
  not change that boundary or create Decisions pins/freshness checks.
