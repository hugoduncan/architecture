# Context and governing propositions

The user requested one CLI entry point with the three existing entry points exposed
as `decisions` subcommands. [Task 023](../../../closed/023-explicit-decisions-cli-scope/design.md)
required protocol selection on each tool but deliberately deferred consolidation.

1. [CLI-D3](../../../../systura/decisions/systura-cli/decisions/CLI-D3-use-one-cli-with-explicit-protocol-command-groups.md)
   selects one public CLI and explicit protocol groups.
2. [CLI-D4](../../../../systura/decisions/systura-cli/decisions/archived/CLI-D4-require-explicit-decisions-selection-on-current-entry-points.md)
   selects the transitional interface; replace it explicitly.
3. CLI-R1/R6/R14 require reliable, predictable, discoverable interfaces. CLI-R16 retains
   prototype maturity; no measured improvement is claimed.
4. CLI-D2/CLI-R17 retain preview/apply policy, single worktree operation ownership,
   capture checks, atomic replacement, and guarded recovery.
5. EM-D1 retains protocol independence. VIEW-R15/VIEW-R16 retain viewer access through
   public CLI reads rather than private imports.

Resolve other propositions through the [requirements index](../../../../systura/decisions/requirements-index.tsv)
and [decisions index](../../../../systura/decisions/decisions-index.tsv).
