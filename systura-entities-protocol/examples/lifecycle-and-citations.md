# Lifecycle, exact content, and independent consumers

Use the [two models](model-alternatives.md). An independent decision document cites
SYSFCA and SYSKAOS; it owns neither model. The following is a hypothetical sequence,
not fabricated Git evidence. A/B/C/D/E denote distinct full retained reachable commit
object IDs; literal letters are not accepted exact commit selectors.

| Occurrence | SYSFCA revision/state | Change |
| --- | --- | --- |
| A | 1 active | Initial example records |
| B | 1 active | Reviewed spelling-only correction and directory rename |
| C | 2 active | Material clarification of rendering responsibility |
| D | 3 retired | Whole-directory retirement |
| E | 4 active | Restore with descriptive text unchanged from D |

Assume no higher retained allocations. Before each commit, changed working/staged
content is pending, even B's unchanged revision. A new uncommitted model has no
committed reference. Commit D and E separately; restoration advances revision despite
unchanged descriptive text. Retired-model editorial maintenance could instead retain
its revision after review; archive placement does not freeze content.

Neither C nor D changes SYSKAOS identity/revision, retires the independent decision,
or redirects its references. An exact citation to SYSFCA-publication@1 with commit A
keeps meaning and content after B's move and D's retirement. Locate it using A's
catalog paths and A's vocabulary/links. A revision-only request for SYSFCA@1 returns
A/B occurrences with provenance, not a guessed exact state.

If A is unavailable or relevant history is shallow/grafted, report failure, not HEAD,
B, or SYSKAOS content. A request for SYSFCA-publication@1 at C fails revision matching.
A target absent from a selected occurrence cannot be filled from another occurrence.
Reachability through only a reflog is not durable retention. Stable numbers cannot
recover discarded content.

External citations add explicit repository context and exact commit when needed.
A URL or bound checkout name does not establish trust or authorize cloning/access.
An unexplained origin or an unrelated repository containing SYSFCA is insufficient.

## Identity, removal, and replicas

Create a separately maintained alternative under a new model ID, not a second SYSFCA
path. Reusing local suffixes under a new prefix asserts no equivalence. Never redirect
old references automatically.

Remove an entity: advance the model revision, reserve its ID, and remove or explicitly
revise relationships that would otherwise target missing content. No entity archive
or independent entity revision is created. Earlier exact occurrences remain available.

Two replicas with reviewed spelling-only differences under revision 1 are not a
material allocation conflict. Explicitly choose/combine wording and retain required
provenance. Two materially different meanings under SYSFCA@2 are a conflict: stop.
A new revision 3 does not repair conflicting revision 2 allocations. A clean Git merge,
largest number, or newest timestamp cannot establish semantic continuity.
