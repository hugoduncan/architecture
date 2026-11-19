# Decisions storage layout

Current definitions and indexes use `systura/decisions/`; the protocol model is
`systura-decisions-protocol`. Writes require this canonical root. Read operations
admit legacy HEAD/index catalogs and retained commits under `systura/` with original
indexed paths, model metadata, and exact content. Each state is validated separately;
an old HEAD/index can coexist with migrated working files. Path and model changes
are pending changes even when a proposition's revision is unchanged.

Two populated Decisions layouts in one state are invalid. Do not merge their catalogs
or treat Entities data as Decisions. Command names and `systura/2` are unchanged.
Historical layout admission does not authorize writes to the legacy root.


Legacy model names `decisions` and `entities` can overlap today’s family branches.
Use each legacy index’s explicit ownership for retained records; do not reserve
new branch names retroactively or discover unrelated Entities data as Decisions.
