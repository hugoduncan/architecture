# Require explicit Decisions protocol scope in the current CLI

## Intent

Callers explicitly identify the protocol for every current CLI operation. Missing or
unsupported protocol selection cannot silently invoke Decisions behavior. Existing
operation semantics, repository safety, and viewer behavior remain intact.

## Context and governing propositions

The user requested this task after selecting
[CLI-D3 — Use One CLI with Explicit Protocol Command Groups](../../../systura/decisions/systura-cli/decisions/CLI-D3-use-one-cli-with-explicit-protocol-command-groups.md).
The current tools expose Decisions operations through three Python entry points,
originally without a protocol argument. Their shared invocation boundary is Decisions-specific.
The bundled viewer calls the review entry point through a fixed public read table.

1. CLI-D3 selects one public CLI with explicit protocol groups and allows later
   operations, such as analysis, that span Decisions and Entities. This task supplies
   explicit Decisions selection, not the complete unified executable.
2. EM-D1 keeps Entities authority and lifecycle independent. A shared command boundary
   must not imply Entities support or require Entities data for Decisions operations.
3. CLI-R1/R6/R14 require reliable operations, predictable interfaces, discoverable help,
   and explicit unsupported-request errors. CLI-R16 retains prototype maturity.
4. CLI-D2 and CLI-R17 retain optional preview, explicit apply, operation locking,
   input checks, atomic replacement, and recovery. Protocol selection changes none
   of these guarantees or the caller's semantic responsibilities.
5. VIEW-R15/VIEW-R16 require the viewer to use the public CLI. Its existing six read
   operations must continue through that boundary, not private module calls.

Resolve other propositions through the [requirements index](../../../systura/decisions/requirements-index.tsv)
and [decisions index](../../../systura/decisions/decisions-index.tsv).

## Selected interface

Require the literal positional argument `decisions` between global options and the
operation on each existing entry point:

```sh
python3 scripts/systura_review.py [GLOBAL_OPTIONS] decisions OPERATION [ARGUMENTS]
python3 scripts/systura_maintain.py [GLOBAL_OPTIONS] decisions OPERATION [ARGUMENTS]
python3 scripts/systura_relationships.py [GLOBAL_OPTIONS] decisions OPERATION [ARGUMENTS]
```

The parsers and viewer callers now implement this interface. Safety and Entities
isolation checks pass. Bounded acceptance verification is complete; see
[implementation evidence](implementation.md). Maintained guidance uses the new syntax. Examples:

```sh
python3 scripts/systura_review.py --root /absolute/worktree decisions graph --state working
python3 scripts/systura_maintain.py decisions reindex --non-material --apply
python3 scripts/systura_relationships.py decisions check --state working
```

Keep global options before `decisions` and operation options after the operation.
Keep operation names, arguments, defaults, and `--` handling unchanged. An ID after
an operation's `--` remains data even if it resembles an option or protocol name.

For non-help invocations, missing, unknown, misplaced, or unsupported protocol
selection returns the existing structured `usage` error and exit 2 before repository
access, lock acquisition, conflict-file reads, or journal handling. Reject `entities`
and unscoped legacy operations; do not infer a protocol from paths, names, or IDs.
There is no default protocol, compatibility alias, or alternative `--protocol` flag.
A valid protocol with an invalid operation also fails as a usage error.

Top-level `--help` remains available without a protocol or repository. Scoped help
must explain the Decisions operations and unsupported-protocol limit. Preserve help
recognition before `--`; do not interpret a literal `--help` operand after it as help.
Help remains informational and performs no repository operation.

Keep the existing `systura/2` result envelope, operation scope values, payloads,
exit codes, and error codes. Do not add a result field or version merely to repeat
the selected protocol. A future multi-protocol result contract remains separate work.

## Scope and invariants

Cover all three public entry points, their shared argument boundary, maintained
callers and test helpers, current command guidance, and the bundled viewer's fixed
six-read invocation table. Review repository scripts, skills, and workflow guidance
for active command invocations. Distinguish maintained instructions from historical
examples and task evidence; do not rewrite retained evidence or historical Entities
trial models to claim that the new syntax existed earlier.

Use the existing invocation and operation responsibilities. No new service, plugin
framework, or architectural component is selected. If implementation requires a new
component, record that choice and model the component before acceptance.

After successful argument validation, preserve current read, preview, apply, and
recovery semantics. Preserve the operation-lock lifetime, capture checks, known
conflicts, journal barriers, pending-state rules, pins, revisions, and unrelated work.
No operation gains automatic staging or committing. Decisions operations remain
independent of Entities data and validity.

## Alternatives and exclusions

- Implicit Decisions default: preserves old callers but fails explicit selection.
- Optional or required `--protocol decisions`: possible, but not selected; the
  positional form follows CLI-D3's protocol-command grouping.
- Consolidate the three tools now: advances the final single-CLI boundary but adds
  operation routing and executable migration beyond this request.
- Required positional selection on current tools: selected bounded transition.

Exclude executable consolidation, installation or packaging changes, Entities
operations, cross-protocol analysis, generic extension loading, storage migration,
protocol-rule changes, result-schema redesign, and viewer features or write flows.
Executable consolidation and cross-protocol result/operation design are adjacent
work, not hidden acceptance requirements.

## Acceptance criteria

1. All three entry points require `decisions` for non-help operations. Representative
   reads, previews, applies, and explicit recovery retain their prior semantics.
2. Missing, unsupported, and misplaced protocol arguments, unscoped legacy operations,
   and invalid operations return structured usage errors without repository access or
   mutation. Test rejection outside a Git repository and with a busy lock or unfinished
   journal to show that argument rejection precedes repository admission.
3. Top-level and scoped help work without a repository and document the selected
   grammar. Global options and option-like operands after `--` retain their meanings.
4. Existing JSON result contracts remain unchanged. The viewer's graph, node,
   validate, status, history, and resolve reads use the explicit argument and pass
   through real CLI processes, including existing error handling.
5. Focused integration tests and relevant existing regressions preserve publication,
   locking, recovery, history, conflict, and unrelated-file guarantees. Reuse existing
   safety tests rather than duplicate each guarantee for every operation.
6. Maintained examples and callers use the new syntax and identify the breaking
   invocation change. Historical evidence remains unchanged and clearly distinguished.
7. Decisions operations work without an Entities store and do not validate unrelated
   Entities content. No help or result claims implemented Entities or analysis support.
8. Project/task decisions and verification evidence record the transition and its
   limits. Passing tests do not establish protocol conformance, semantic approval,
   or completion of CLI-D3's unified executable.
