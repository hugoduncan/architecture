# Acceptance scenarios — design, not results

Each task requirement's individual criteria must map to named tests or an explicit
bounded manual check in the implementation acceptance matrix. These scenario families
are the minimum coverage organization, not a substitute for those criteria or a plan.

| Family | Required observations | Task requirements |
|---|---|---|
| Catalog/grammar | Single marker, final-@ split, mixed pinned/unpinned edges, invalid numbers/types/paths, duplicate logical edges, fenced examples, symlinks, old-index drift; requirement-only Refines, multiple parents, self/cross-entity/archive cycles | R19 |
| Current/pending | HEAD marker, new definitions, staged-only and worktree-only edits, pin-only changes, no maximum-number currency inference | R20, R21 |
| Retained occurrences | Multiple exact states at one number, historical paths, full commit matching, reachable refs, no guessed representative, no SHA fallback | R20, R24 |
| History boundary | Actual unnumbered ancestry and branches, numbered adoption, malformed numbered state, later missing marker, incomplete catalog, shallow/grafted/replacement objects | R19, R20 |
| Rewritten topology | Rebase/cherry-pick/merge unchanged revision; squash retaining refs versus lost exact state; identity stays stable, unavailable history fails | R20 |
| Local propagation | A → B → C, basis-only stop, material intermediate change, both review kinds, higher-but-not-current pin, cycles without inferred approval | R21, R25 |
| Report honesty | Missing/unavailable/invalid/pending precedence, retired endpoints, adverse prose with matching pins, no clean/approval or event dependence | R21, R24 |
| Explicit authoring | New marker initialization, caller materiality, explicit current target and affirmation, pending reviewed source, dirty target refusal, replacement not inferred | R22 |
| Publication | Preview nonmutation, input token/HEAD/refs/index rechecks, two writers, failed validation, interrupted writes, later edits preventing recovery | R22, R23 |
| Navigation/lifecycle | Pinned/unpinned incoming labels, archives, custom labels, examples, exact citations, unsupported syntax, separate retire/restore allocation, unchanged source pins | R23 |
| Breaking interface | New query/authoring usage, structured output/error exits, old assess/check rejected, history requires ID, old events untouched/ignored | R24 |
| Discovery | Exact-ID/title-substring search, selected content, incoming/outgoing edges, isolated/retired records, empty search vs unknown ID, no mutation | R26, R24 |
| Graph data | All node/edge fields, Refines direction, reviewable-kind distinction, isolated/retired nodes, deterministic complete scope, HEAD/working coherence, capture races, valid empty vs failure | R27, R24, R25 |
| Independent consumer | Parse documented JSON only, render node labels/typed adjacency/definition navigation without Markdown or internal imports; identify pending scope and no approval | R26, R27, R25 |
| Repository adoption | Current models read without changes; original outstanding issues remain; derive counts including task additions; model/protocol/usage agree | R25 |

Use Python standard-library tests with real temporary Git repositories. Exercise
filesystem semantics and subprocess command behavior directly, not mocks of Git,
locking, or atomic publication. Test helpers may set up records and inject bounded
publication failures, but must not introduce runtime auto-approval pathways.

No write acceptance scenario runs against live governance records. Read-only smoke
checks may use the real repository or an exact temporary clone. Capture the commit,
worktree/index cleanliness, platform/Python/Git versions, and expected entities/bases.
When evaluating fresh statuses, use committed fixture endpoints; pending task design
records cannot be silently treated as committed targets.

Safety and semantic limits need separate assertions: a validated pin is not an
approval, no test proves caller materiality judgments true, and same-number byte
variation does not demonstrate semantic equivalence. Supplied known-conflict inputs
must block affected operations; discovering arbitrary conflicts is outside scope.

Acceptance cannot cite a killed or interrupted suite as passing. Record all failures,
repair/re-run evidence, and explicitly unsupported cases. A measured runtime can be
reported without claiming an improvement or imposing an invented performance target.
