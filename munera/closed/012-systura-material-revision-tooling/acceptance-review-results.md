# Bounded acceptance review results

Review baseline: HEAD `34101f913480c609f994ce511b3555fc10f557f5` plus the task/status
documentation changes for bounded acceptance. Production code and tests are unchanged.
Scope and stopping rule: [acceptance review](acceptance-review.md).

## Documentation — completed; B1 resolved

The reviewer examined current README, usage and model-status documents, task
contracts and evidence, and corresponding CLI implementation. All three CLI help
commands passed. Read-only checks passed for working validation and relationship
check (108 nodes, 285 edges, 46 incomplete pins), discovery, node content, HEAD and
working graph export, current retired D4, and status (125 fresh, 46 unassessed).
Removed assess, argument-less history and hexadecimal revision selection returned
structured usage errors. Eighty actual local links in seven usage/status documents
resolved. File/index hashes and Git status were unchanged. No apply/recovery or
suite was run by this reviewer.

**B1 — contradictory current implementation status (medium), resolved.**
`systura/systura-cli/INDEX.md:13–14,57` and `systura/INDEX.md:56,115–116`
described delivered material-revision/pin tooling as unimplemented at review. This
conflicts with current CLI observations and the acceptance record. R25 explicitly
requires updated model implementation status. Readers cannot distinguish pending
implementation from pending human acceptance. Smallest remedy: correct these
status statements to implemented, human acceptance pending; identify historical
observations as historical. No proposition, pin or runtime change is needed.

The user authorized the bounded remedy. Both indexes now state that implementation
is complete and human acceptance is pending, link to this evidence, and distinguish
historical tooling observations/adoption counts from current status. No proposition,
pin, runtime or test changed. Targeted verification: all 54 local links in both
indexes resolve; stale B1 statements are absent and acceptance-pending wording
remains. Working validation and relationship check exited 0; `git diff --check`
passed. The full suite was not rerun for this documentation-only remedy.
The non-blocking wording concerns below remain open.

Non-blocking documentation concerns:

- `systure-README.md:54–55` and `systura/systura/revision-tooling.md:76`
  describe every write as preview/token-bound. Qualify recovery as the exception:
  `recover --apply` uses the retained journal, not a preview token.
- `systura/systura/revision-tooling.md:95–96` says reused requests refuse writes.
  The frozen publication contract permits repeated true no-ops. Refusal depends
  on changed inputs or proposal, not reuse alone.

## Code-shaper — completed; no blocker found

Reviewed all 13 current Systura Python modules against the code-shaper skill and
R19–R27/frozen contracts. All modules parsed with Python 3.10 grammar.
`PYTHONDONTWRITEBYTECODE=1 python3 -B -m unittest tests.test_systura_navigation`:
16 passed, exit 0. `git diff --check` passed. No files changed.

Shared catalog/edge data, common guarded publication, separate allocation/current/
freshness responsibilities, and exact-byte validation support the intended design.

The following concerns were optional at review and are now resolved after explicit
user authorization. They did not become acceptance conditions:

- Proposal tuples have different tail fields/order in `systura_authoring.py:130–134`
  and `systura_maintain.py:246–252,280`; callers such as `systura_review.py:328–338`
  require producer inspection. Current callers are correct. A small named result
  could make the fields explicit without changing the publisher contract.
- `systura_navigation.py:108–160` combines code-span handling, syntax masking,
  container refusal, rewriting and residual checks; closure state `seen` connects
  transformation to refusal. Explicit transformation results could reduce that
  reading burden without expanding supported Markdown.

### Authorized code-shaper resolution

Authoring, maintenance and relationship build now return the same keyword-only
`publish.Proposal` fields: request, before, after, pending and diagnostics. An explicit
`publication_inputs()` method supplies the unchanged publisher three-value contract.
Preview callers use named metadata, not tuple tail ordering or slicing.

Navigation now separates `transform_link`, `transform_inline` and
`validate_remainder`. Inline transformation returns consumed spans explicitly;
there is no nested transformation closure mutating `seen`. Original text and masked
syntax remain separate, and unsupported containers remain visible to validation.
No new Markdown support, CLI contract or refusal behavior was introduced.

Verification: 55 focused tests passed in 23.393 s; all 257 Systura tests passed in
275.586 s, exit 0. Existing tests were unchanged. All Systura modules parse with
Python 3.10 grammar; `git diff --check` passed. The implementation record includes
the initial focused-command loader error and its corrected successful run.

## Test-shaper — completed; no blocker found

Reviewed all 18 current Systura test modules and shared fixtures against test-shaper,
testing-without-mocks, the task requirements and frozen contracts. Real repositories,
filesystem/subprocess behavior, explicit race boundaries, literal expected bytes,
historical identity checks and independent nonmutation assertions provide useful evidence.

Non-blocking test-quality concerns:

- `test_systura_decimal_limits.py:52–55` checks oversized CLI options with other
  required pin arguments omitted. Valid `1` also returns usage. Those assertions
  do not independently establish numeric rejection. Use otherwise valid arguments
  and assert the numeric-specific error; no production decimal failure was shown.
- `systura_fixtures.py:30–34,203–217,255–281` inherits Git signing configuration
  for build/pin fixtures. A probe with signing enabled and an unavailable signer
  failed before the tested behavior; the normal test passed. Control fixture Git
  configuration, including disabled signing, for portable and clear test results.
- `test_systura_maintain.py:339–550` repeats five-operation setup across prose,
  escaped-link and escaped-backtick tests. Optionally share operation preparation
  while leaving behavioral inputs and expected bytes visible. Do not remove frozen
  operation coverage merely to reduce test count.

Reviewer verification:

- `PYTHONDONTWRITEBYTECODE=1 python3 -B -m unittest tests.test_systura_decimal_limits tests.test_systura_navigation`:
  18 passed, 1.478 s.
- `PYTHONDONTWRITEBYTECODE=1 python3 -B -m unittest tests.test_systura_authoring.RoundTripTests.test_true_no_op_can_be_repeated`:
  1 passed, 1.127 s.
- The latter with environment Git config `commit.gpgsign=true` and
  `gpg.program=/usr/bin/false`: one deliberate setup error, commit exit 128.
- Read-only parser probe: both numeric-option shapes also reject valid `1` because
  required arguments are missing. The reviewer did not run the full suite.

## Parent verification and handoff

`python3 -m unittest discover -s tests -p 'test_systura_*.py'` completed:
257 tests in 259.509 s, final result `OK`. Output was captured in
`/tmp/task012-bounded-suite.log`; no interrupted suite is cited as passing.
Changed-document checks: `git diff --check` passed;
68 local links in the task design/plan/review scope, Munera plan and working state
resolved, as did the new steps review link. A first naive scan also matched historical
inline Markdown examples in steps.md; those are not broken navigation links.

All three requested review passes are complete. B1 was the only identified acceptance
blocker and is now resolved by the user-authorized documentation correction. That remedy changed no production code or tests. The later user-authorized
code-shaper cleanup above is also complete; no requirement was waived. Remaining
optional test/documentation changes are not prerequisites. The next decision is human acceptance, not another
general review.
Human acceptance remains pending. These passes do not prove complete correctness.
