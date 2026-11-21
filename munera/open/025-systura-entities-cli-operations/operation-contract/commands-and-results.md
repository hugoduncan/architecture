# Commands and results

## Common boundary

Prefix all commands with `python3 scripts/systura.py --root PATH entities`.
Require explicit `--root` for Entities; preserve the Decisions default. Global
options precede the protocol. Keep the existing exact-token `-h`/`--help` gate and
leading-path help selection. Help at entry, protocol, group, and operation levels
shows supported children and useful arguments without Git access. Disable argument
abbreviation. Reject unknown options, extra operands, and invalid combinations before
repository admission. Invalid file contents require admission, not argument parsing.

Reserve global repeatable `--known-conflict FILE` for Entities-specific conflict
inputs. Do not parse them with the Decisions conflict schema. File schemas and
admission order remain contract-gate work.

`M` is a model ID, `E` a full entity ID belonging to M, `R` a positive revision
without leading zeroes, and `C` a full commit object ID (40 or 64 lowercase hex
digits, checked against the repository object format after admission). Do not accept
branch expressions as exact occurrences. `D` is a non-reserved model directory token.
Names and search text are literal case-sensitive strings; names must fit one nonempty
TSV field. Empty search text matches all entries.

## Operation grammar

Options are optional unless marked required. No implicit model selection is allowed.

| Command after `entities` | Options and defaults | Result data |
| --- | --- | --- |
| `models list` | `--state head\|working` (working), `--lifecycle active\|retired\|both` (both) | `models` rows |
| `models find TEXT` | same selectors; required `--field id\|name` | matching `models` rows |
| `members list M` | `--state head\|working` (working) | `entities` rows |
| `members find M TEXT` | same state; required `--field id\|name` | matching `entities` rows |
| `members read M E` | state or exact selector below | `entity`, `occurrence`, `content` |
| `relationships find M E` | state or exact selector; `--direction incoming\|outgoing\|both` (both), `--relation TOKEN`, `--key KEY`, `--include-content` | `relationships`, `occurrence` |
| `model current M` | none | `observations`, `committed`, `pending` |
| `model history M` | none | `occurrences`, `history_basis` |
| `model resolve M R` | `--commit C`, `--include-content` | `occurrences`, `history_basis` |
| `validate structure` | `--model M` (whole collection), state or `--commit C` | `checks` |
| `validate change M` | required `--before C`, `--after head\|working\|C`; `--review FILE`, repeatable `--reference FILE` | `checks`, `comparison`, `history_basis` |
| `maintain name M NAME` | `--entity E` (model name), `--review FILE`, `--apply` | proposal fields |
| `maintain move M D` | `--review FILE`, `--apply` | proposal fields |
| `maintain retire M` | `--review FILE`, `--apply` | proposal fields |
| `maintain restore M` | `--review FILE`, `--apply` | proposal fields |
| `maintain reindex` | `--model M` (collection), `--review FILE`, `--apply` | proposal fields |
| `maintain recover` | required `--apply` | `recovered`, `changed` |

For member reads and relationship discovery, select either `--state head|working`
(default working) or both `--revision R --commit C`. Reject partial exact selectors
and explicit state combined with exact selectors. Structural validation accepts
`--state head|working` (working) or `--commit C`, never both. Change validation has
no implicit comparison basis. Index is observable only through current, not a general
selector. A missing review input yields incomplete change validation, not presumed
non-materiality. Maintenance must not produce an applicable proposal without required
review. Lifecycle and review semantics still require the companion contract.

Relationship tokens are the protocol's six catalog tokens. A key filter can accompany
`part-of` or no relation filter; reject it with another relation. A self-link that is
otherwise legal appears once with direction `both`. Assertion content comes from the
source definition in the selected occurrence, including incoming results.

## Result boundary

Emit one JSON object on stdout, exit 0 for success and 2 for tool errors or incomplete
requested validation. Help is text, exit 0. Do not change Decisions `systura/2` results.
Entities results use `format: systura-entities/1` with these required fields:

- `repository`: resolved worktree root or null before admission.
- `operation`: command path or null before valid parsing.
- `effect`: `read`, `preview`, `write`, or `none` on rejection.
- `scope`: model/entity selection or collection, null before valid parsing.
- `basis`: observations with state, exact commit where applicable, and lifecycle.
- `outcome`: `passed`, `failed`, or `incomplete`.
- `diagnostics`: ordered findings with code, message, location, and affected IDs.
- `data`: operation-specific fields; null when no valid result exists.
- `error`: null on success; otherwise code, message, and structured detail.

Before a protocol is parsed, retain the existing `systura/2` usage-error envelope.
After Entities is selected, use its envelope for admission and execution errors.
No error may claim a successful partial read. Validation may report completed checks
alongside failed/incomplete checks, but must exit 2 for the requested scope.

Rows preserve protocol catalog tuple order; merged lifecycle results sort by model
ID. Relationship rows use catalog tuple order, not traversal order. Occurrences sort
by numeric revision then commit ID; this is presentation order, not semantic order.
Do not group identical occurrences initially. Include every retained commit provenance.
Diagnostic order is location, code, affected IDs. Content is exact decoded UTF-8,
represented as JSON strings, not normalized Markdown. Whole-model content is a map
of original root-relative authoritative file paths to strings. Catalogs are metadata,
not authoritative model content.

## Payload and error requirements

Model rows contain `id`, `name`, `path`, `lifecycle`; entity rows contain `id`,
`name`, `path`. An occurrence contains model ID, revision, lifecycle, header path,
state, and commit (null for working/index), plus header metadata. Each history
entry identifies its retained commit. Relationship rows contain source, relation,
target, key, and direction; requested content adds source-owned assertion prose.

Current reports separate HEAD, index, and working observations. `committed` is the
HEAD occurrence or null for a new model. `pending` separately identifies index and
working differences from HEAD, including same-revision byte or metadata changes.
Unknown IDs fail only when absent from all three observations. Invalid observations
fail the operation rather than being interpreted as absence.

Validation `checks` contains separate structural, change/history, and semantic-evidence
categories, each with outcome, performed checks, not-performed checks, findings, and
basis. Supplied semantic evidence is not automatic approval. Proposal data contains
`applied`, sorted `changed` paths, unified text `diffs`, proposed revision, supplied
review evidence, navigation scope, and unresolved external-consumer notice. Applied
results declare pending state and never claim a new committed reference.

Stable error classes: `usage`, `invalid-catalog`, `invalid-definition`, `unsafe-path`,
`unknown-model`, `unknown-entity`, `missing-revision`, `invalid-occurrence`,
`history-unavailable`, `unmerged-state`, `identity-conflict`, `allocation-conflict`,
`review-incomplete`, `review-mismatch`, `invalid-review`, `destination-exists`,
`pending-transition`, `unsupported-navigation`, `writer-busy`, `recovery-required`,
`unsafe-recovery`, and `capture-race`. Specific diagnostics refine these classes.
The review and write-policy drafts must settle error precedence before coding.

## Examples and verification cases

Each example starts with the common prefix. These are contract cases, not executed tests.

| Case | Invocation | Required observation |
| --- | --- | --- |
| Clean model | `model current DEMO` | HEAD basis; no staged or working difference |
| Same-revision edit | `model current DEMO` | working pending even if revision unchanged |
| Retired discovery | `models list --lifecycle retired --state head` | only HEAD retired rows |
| Empty search | `members find DEMO absent --field name` | empty array, exit 0 |
| Unknown member | `members read DEMO DEMO-absent` | unknown-entity, exit 2 |
| Exact read | `members read DEMO DEMO-api --revision 2 --commit FULL_ID` | only that occurrence's content |
| Revision variants | `model resolve DEMO 2` | all exact retained occurrences; no guessed selection |
| Missing exact commit | `model resolve DEMO 2 --commit FULL_ID` | explicit failure; no HEAD fallback |
| Stale catalog | `members list DEMO` | invalid-catalog; no repair |
| Missing judgment | `validate change DEMO --before FULL_ID --after working` | incomplete, exit 2 |
| Invalid selectors | `members read DEMO DEMO-api --revision 2` | usage before Git access |
| Help | `maintain move --help` | operation operands/options, no Git access |

Use real temporary repositories for state/history and preservation cases. Use Git
traces with valid-command positive controls for pre-admission claims. Test result
expectations independently of parser registration. Preview, read, and rejection tests
compare worktree bytes, index, and HEAD; allowed lock metadata is tested separately.
