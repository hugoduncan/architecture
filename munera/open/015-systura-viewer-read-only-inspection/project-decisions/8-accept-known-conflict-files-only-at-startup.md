# Project decision 8: Accept known-conflict files only at startup

Part of the [project decisions](../project-decisions.md) for Systura handoff.

- **Subject:** Caller-asserted known conflicts.
- **Alternatives:** Repeatable startup option passed to every read; browser-supplied
  files; no support.
- **Chosen alternative:** A repeatable `--known-conflict FILE` startup option. The
  service passes the files to every CLI read. The browser cannot change them.
- **Rationale:** VIEW-R6 requires known identity conflicts to block confirmation.
  Without confirmation, the viewer shows them as evidence errors. Startup-only
  configuration keeps browser input away from file paths (VIEW-R13, VIEW-D6).
- **Consequences:** Restart to change the files. The CLI validates them. A matching
  conflict makes a whole `status` stream unavailable, as in
  [decision 5](5-keep-structural-and-freshness-findings-as-separate-streams.md).
  VIEW-R4 allows this, because unavailable evidence blocks confirmation, not all
  exploration: without a catalog error (decision 5), `graph`, `node`, and
  `validate` stay available.
- **Candidate links:** Addresses VIEW-R6/R13; Related to VIEW-D6.
