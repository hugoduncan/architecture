# Adopted identifier and path cases

These illustrate EM-D16, not implemented parser/filesystem conformance tests.

- Model IDs SYSFCA and VIEW2 are valid. sysfca, 2VIEW, and SYS-FCA are invalid.
- Local IDs publication, render-view, http2-client, and stage-2 meet the lowercase
  grammar. Publication, 2stage, render_view, render--view, render-, and render@3 do not.
- SYSFCA-render-view splits into model SYSFCA and local ID render-view at the first
  hyphen. A local-ID grammar does not replace the full ID required in links.
- Kind/decomposition keys use the same lowercase grammar but remain separate typed
  namespaces. A key appearing once in each category is permitted.
- Model directory viewer-concepts is valid; archived is reserved. Changing a directory
  name or Unicode display name does not alter declared model/entity IDs.
- The entity SYSFCA-publication uses entities/SYSFCA-publication.md within its model.
  A differently cased or extra-nested filename does not meet the selected layout.
- Catalog paths include the repository-relative systura/entities/ prefix. Absolute
  paths, backslashes, doubled separators, dot/dot-dot components, query strings, or
  fragments are invalid; do not normalize them into an accepted target.
- A regular definition reached through a symlinked parent directory is still invalid.
- Historical lookup validates the selected commit's paths and file modes, not the
  current directory name or current filesystem symlink state.
- A display name can contain Unicode and spaces, but cannot contain a tab or line
  break under TSV rules. A source locator is not subject to catalog-path grammar
  and must not be silently treated as a file-access request.
- Exact ID spelling matters; do not silently lowercase input or reassign an ID.
