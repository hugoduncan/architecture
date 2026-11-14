# Frozen CLI inventory

## Shared invocation

`python3 scripts/<entry>.py [--root ROOT] [--known-conflict FILE]... COMMAND ARGS`

Global options precede COMMAND; command options follow it. ROOT defaults to cwd,
resolves to an absolute Git worktree root, and must equal `rev-parse --show-toplevel`;
subdirectories and bare repositories fail explicitly. Relative FILE paths resolve
against caller cwd, then are captured as absolute paths. No implicit repository search,
network, staging or commit. Git reads disable replacement interpretation and optional
index-refresh locks. Stable HEAD is required.

All successful operations exit 0, including outstanding freshness and incomplete-link
reports. All tool-produced usage, validation, capture, conflict and operational errors
exit 2 with the [JSON error envelope](results.md) on stdout, not parser prose/tracebacks.
No domain-error exit 1. `--help` is human-readable stdout, exit 0; no result JSON is
promised for process termination/signals. Other stdout contains exactly one JSON object.

## `systura_review.py`

| Command and arguments | State/effect |
|---|---|
| `current ID [--state head\|working]` | Read selected metadata plus committed reference/pending context; default head |
| `resolve ID@N [--commit FULL_SHA] [--content]` | Read all matching retained occurrences, or the one explicit commit |
| `history ID [--content]` | Read all retained numbered occurrences, exact pins/metadata included |
| `status (ID\|--all) [--state head\|working]` | Read direct outgoing reviewable edges; default working, never a governance verdict |
| `find QUERY [--id] [--state head\|working]` | Read literal casefolded title-substring matches; `--id` selects exact ID; default head |
| `node ID [--content] [--state head\|working]` | Read selected metadata and typed adjacency; default head |
| `graph [--state head\|working]` | Read complete graph; default head; no filters |
| `validate [--state head\|working]` | Read structural catalog/Refines validation and incomplete-pin diagnostics; default head |
| `preview-pin SRC KIND TARGET --revision N --affirm-reconciled --source-classification C [--prepared-revision N]` | Preview working source edit; C = non-material, prepared-material, or new |
| `apply-pin --preview FILE --token TOK` | Explicit write using saved preview response |
| `preview-revision ID (--material --reason REASON\|--non-material) [--prepared-revision N]` | Preview working marker; REASON = continuing-requirement or complete-unknown |
| `apply-revision --preview FILE --token TOK` | Explicit write using saved preview response |
| `preview-init-marker ID --path PATH` | Preview bounded new-definition initialization at revision 1 |
| `init-marker --preview FILE --token TOK` | Explicit write of initialization, no direct-apply shortcut |

KIND must be `depends-on` or `addresses` for pinning. N is positive decimal without
leading zeroes; FULL_SHA is the full object ID for the repository hash algorithm,
not an expression or abbreviation. `resolve` is numbered resolution, not the old
SHA resolver. `show` is not added: `resolve ID@N --commit FULL_SHA --content` supplies
exact selection without a second command/ambiguity rule.

Old `assess`, event `check`, `report`, argument-less event `history`, SHA-position
references and former flags are rejected, not silently reinterpreted.

## Other entry points

`systura_relationships.py`: `check [--state head|working]` (default working) reads
structural inputs and requires exact relationship-TSV equality. `build` previews
working relationship-index regeneration; `build --apply --preview FILE --token TOK`
applies that preview through the shared publisher. No `build-index` spelling.

`systura_maintain.py`: `change ID [--title TITLE] [--path PATH] --non-material`
(at least one new value), `retire ID`, `restore ID`, and `reindex --non-material`
preview by default. Each applies with `--apply --preview FILE --token TOK` after
its ordinary arguments, which must match the saved operation. Working state only.
Retire/restore explicitly select lifecycle allocation; repaired sources retain numbers.
Reindex accepts only the working preparation drift enumerated in
[reindex](reindex.md), never staged drift or corrupt numbered metadata. Its preview
pending describes captured pre-repair inputs; apply reports validated post-write state.
Recovery exists only here: `recover --apply`, using the existing journal,
not a preview token. No `repair` alias or second recovery authority.

## Cross-process examples (future interface)

```sh
python3 scripts/systura_review.py --root "$REPO" resolve R6@1 --content
python3 scripts/systura_review.py --root "$REPO" history R6
python3 scripts/systura_review.py --root "$REPO" status --all --state working
python3 scripts/systura_review.py --root "$REPO" preview-pin D5 depends-on D1 \
  --revision 1 --affirm-reconciled --source-classification non-material > /tmp/pin.json
TOK=$(python3 -c 'import json; print(json.load(open("/tmp/pin.json"))["token"])')
python3 scripts/systura_review.py --root "$REPO" apply-pin --preview /tmp/pin.json --token "$TOK"
python3 scripts/systura_review.py --root "$REPO" preview-init-marker R-new \
  --path systura/example/requirements/R-new-title.md > /tmp/init.json
python3 scripts/systura_maintain.py --root "$REPO" reindex --non-material
python3 scripts/systura_relationships.py --root "$REPO" check --state head
```

Examples with writes are fixture-only. Save preview responses outside captured scan
paths; caller redirection is not a tool-side preview write. Tests exercise these
spellings, missing classifications, missing tokens, invalid state/options and JSON
usage failures via subprocess, not internal API calls.
