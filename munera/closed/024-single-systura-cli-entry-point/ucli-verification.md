# UCLI revision 1 verification

## Scope and basis

Checked the working UCLI model against pre-authoring HEAD `224c197` and implemented
source `f83d8a04e6636849c244dccc638dd9ae5514d6b4`. No Entities collection changes
occurred after the recorded uniqueness scan at `2b855ed`; `git log 2b855ed..HEAD --
systura/entities/` was empty. Revision 1 is the first allocation of this new model.
The existing scan's reachable-local-history limits still apply.

## Structure — passed

A one-off Python check read the actual authored files and derived catalogs. It
checked 9 entity definitions and 19 relationships: ID grammar, filename/prefix
agreement, unique required sections, no entity revisions, local kind-label uses,
local endpoints, supported relation tokens, duplicate link identities, and exact
sorted TSV derivation. All links are calls, uses, accepts, or returns; no Part of
keys or cycles need validation. The vocabulary's decomposition category is empty.

The check also verified model header/revision, model field headings, vocabulary
header/categories, regular non-symlink paths and parents, path characters, collection
catalog ordering/ID uniqueness, and model catalog/header agreement. Exit 0.
Manual inspection confirmed substantive required fields and local vocabulary meanings.
`git diff --check` passed. No reusable Entities validator or runtime tool was added.

## Source and semantic review — bounded

The entry, admission, routing, invocation, three capability responsibilities, handler
input contract, and result contract each need independent references to explain the
selected route. Parameters and individual operations are not model members. Source
locators identify the functions supporting each responsibility and its outgoing links.
The five cited Python modules are byte-identical to the committed source baseline;
the one-off check compared each with `git show`, exit 0. Source inspection confirms
callback delegation, selector fields, recovery admission, and handler result flow.

The model distinguishes operation result construction under the lock from serialization
after lock release and error construction after exceptions. It does not assert that
all result construction is guarded. Uses links describe callback/parser reliance;
Calls links describe direct callable delegation, not unconditional execution.

This is author review of scope and source meaning, not independent semantic approval,
automated runtime conformance, or a full operation inventory. Prior task tests remain
the runtime evidence; no runtime code changed and no new runtime tests were needed.

## Preservation and limits

`git diff --quiet 224c197 -- systura/entities/decisions-cli
systura/entities/cli-boundary` returned exit 0. DCLI/SCLI content is unchanged.
Collection-level identity was checked, not unrelated model semantics. Staged and
committed UCLI occurrences do not exist yet at this verification point; the authorized
slice commit will record the first occurrence. No external or unreachable allocations
were checked. CLI-D5/CLI-D6 Addresses links remain unassessed without pins.
