# Combine the Decisions tools under one Systura CLI entry point

## Intent

People and automated callers use one public command entry to discover and invoke
Decisions capabilities. Existing operation groups remain explicit, while operation
meaning, results, repository safety, and viewer behavior remain unchanged.

## Context and governing propositions

The user requested one CLI entry point with the three existing entry points exposed
as `decisions` subcommands. [Task 023](../../closed/023-explicit-decisions-cli-scope/design.md)
required protocol selection on each tool but deliberately deferred consolidation.

1. [CLI-D3](../../../systura/decisions/systura-cli/decisions/CLI-D3-use-one-cli-with-explicit-protocol-command-groups.md)
   selects one public CLI and explicit protocol groups.
2. [CLI-D4](../../../systura/decisions/systura-cli/decisions/CLI-D4-require-explicit-decisions-selection-on-current-entry-points.md)
   selects the transitional interface; replace it explicitly.
3. CLI-R1/R6/R14 require reliable, predictable, discoverable interfaces. CLI-R16 retains
   prototype maturity; no measured improvement is claimed.
4. CLI-D2/CLI-R17 retain preview/apply policy, single worktree operation ownership,
   capture checks, atomic replacement, and guarded recovery.
5. EM-D1 retains protocol independence. VIEW-R15/VIEW-R16 retain viewer access through
   public CLI reads rather than private imports.

Resolve other propositions through the [requirements index](../../../systura/decisions/requirements-index.tsv)
and [decisions index](../../../systura/decisions/decisions-index.tsv).

## Selected public interface

Provide one repository-local entry point:

```text
python3 scripts/systura.py [GLOBAL_OPTIONS] decisions GROUP OPERATION [ARGUMENTS]
```

| Group | Existing capabilities |
| --- | --- |
| `review` | current, resolve, history, status, find, node, graph, validate, pin, revision, init-marker |
| `maintain` | change, retire, restore, reindex, recover |
| `relationships` | check, build |

The names preserve the existing tool groupings, including authoring under `review`.
Do not flatten operations directly under `decisions`, rename them, or introduce group
aliases. Global options remain before `decisions`; operation options remain after the
operation. Keep explicit `decisions`, repeated `--known-conflict`, and operation-level
`--` handling. Tokens after `--` are operands, including option-like IDs and group names.

Examples of the proposed interface:

```sh
python3 scripts/systura.py --root /absolute/worktree decisions review graph --state working
python3 scripts/systura.py decisions maintain reindex --non-material --apply
python3 scripts/systura.py decisions relationships check --state working
```

### Help and rejection

Top-level help identifies protocol support; Decisions help lists the three groups;
group help documents its operations; operation help describes its arguments. All work
without a repository. Preserve task 023's informational help precedence for `-h` or
`--help` before the first `--`, even beside invalid arguments. Use the deepest recognized
leading command path for help; unknown paths fall back to the last recognized parent.
A help token after `--` is data, not a help request.

Except for informational help, missing or unsupported protocols, groups, operations,
misplaced globals, and invalid operation arguments return one `systura/2` JSON usage
error and exit 2 before repository admission. Do not infer omitted command levels.
Reject Entities and analysis requests without claiming support.

### One execution boundary

Route to the selected capability in-process. Do not launch the old tools as subprocesses,
re-enter their public dispatchers, or acquire nested operation locks. Exactly one
invocation boundary owns argument admission, repository access, operation lock lifetime,
journal admission, execution, and result construction. Explicit `maintain recover --apply`
retains its exception to the unfinished-journal barrier; other operations remain blocked.

Keep result envelopes, `systura/2`, operation scope values, payloads, error codes, and
exit codes unchanged. Command grouping is not a result-schema change. Preserve reads,
optional preview, direct apply, semantic input requirements, pending state, historical
retrieval, conflict handling, publication checks, and no automatic staging or commits.
Existing unfinished Decisions journals remain recoverable through the new entry point;
no lock-path or journal-format migration is selected.

### Retire old executable interfaces

Migrate maintained callers to the single entry point, including the viewer's six reads.
Remove the old public executable interfaces by completion; no compatibility wrappers,
forwarders, or alternate public `main` routes remain. Implementation modules may remain
as internal capability modules, but direct script execution must not execute operations
or silently succeed: it must fail nonzero without repository access. Removed script
paths may fail through Python's normal missing-file error; they need not emit JSON.
The structured public contract applies to `scripts/systura.py`.

## Boundaries and model obligations

Add thin public routing, not a plugin framework or second execution lifecycle.
Record the component choice and model unified routing in Systura Entities. Define
model identity and scope before acceptance; preserve historical DCLI/SCLI trials
without presenting them as current runtime evidence.

Cover current callers, fixtures, process tests, CLI/viewer guidance, and governing
model records. Preserve historical task evidence and retained citations. Decisions
operations must remain independent of missing or malformed unrelated Entities data.

Exclude packaging/installers, a shell-installed `systura` command, Entities operations,
cross-protocol analysis, plugin loading, result redesign, storage changes, publication
redesign, viewer features, and unrelated internal refactoring.

## Alternatives

Reject subprocess wrappers, flat operations, and permanent aliases: they add execution
layers, lose the requested groups, or retain multiple interfaces. Select one grouped
entry with existing execution safeguards.

## Acceptance criteria

1. Every operation in the mapping is available through its selected group. No old
   public invocation remains supported. Raw process tests cover every group and
   distinguish removed scripts from retained internal modules.
2. Help at each level works outside Git. Invalid non-help invocations fail before
   repository admission. Retain direct Git-access observation with valid-call positive
   controls, lock/journal barriers, global-option tests, and literal operands after `--`.
3. Public dispatch owns one lock through publication and result construction, releases
   it on completion/failure, and admits explicit recovery without bypassing other safety
   rules. Test competing real processes rather than a lock acquired by a test helper.
4. Existing result contracts and operation semantics pass relevant regressions. Show
   recovery of an existing-format journal and preservation of unrelated bytes, Git
   index, HEAD, history, pins, and revisions within existing operation guarantees.
5. The viewer's graph, node, validate, status, history, and resolve reads use the new
   entry and `review` group through real processes. Viewer launch syntax and read results
   remain unchanged.
6. Maintained callers and guidance agree on the new grammar. Searches classify old
   names as internal implementation or historical evidence, not supported public usage.
7. Decisions operations preserve Entities isolation. No Entities or analysis runtime
   support is claimed.
8. Record the interface/component decisions, replace CLI-D4 explicitly, and model the
   routing responsibility. Record bounded verification and unresolved review pins
   without claiming semantic approval, production readiness, or future feature delivery.
