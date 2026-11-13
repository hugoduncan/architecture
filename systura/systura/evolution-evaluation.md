# Evaluation: identity, dependency currency, and maintenance

## Scope and evidence

Evaluated against [R6](requirements/R6-detect-outdated-information.md) and
[R7](requirements/R7-minimize-mechanical-maintenance.md), with
[R5](requirements/R5-preserve-independent-completeness.md) retained as a constraint.
This is a qualitative design evaluation, not an adopted decision or a completed
[Q2](qualities/Q2-maintenance-cost.md) benchmark. D6–D8 were operative at the baseline.
[D11](decisions/archived/D11-version-requirement-changes-and-unknown-resolution.md) subsequently
replaces D7 with mandatory versions for requirement changes and Unknown resolution;
this comparison remains evidence about the earlier baseline.

Baseline: Git `6885ab3dccd9a33b7333e3f79c23b0192ada2383`, with the working-tree R5–R7
additions. The relationship script is unchanged. A temporary, hypothetical fixture
used two decision records A and B, with B depending on A. Minimal records exercised
only the relationship checker, not full proposition-field conformance:

1. Build with A's choice Unknown: exit 0, one relationship.
2. Change Unknown to Use TSV without changing A's ID: check exits 0; edge-index
   bytes remain identical. No assessment basis or outstanding review is represented.
3. Change A's title and index title, leaving B's link label unchanged: check exits
   1, target-title mismatch.
4. Repair B's link label: check exits 0 without changing the edge index.

These observations demonstrate the current checker's currency blind spot and
mechanical title coupling, not an unexpected failure of its documented structural
scope. At this initial evaluation, no candidate implementation, operator timings, or
measured savings existed. The subsequent [prototype comparison](revision-prototype.md)
provides scripted implementation evidence, not an operator-time benchmark.

## Alternatives

The identity policy and the authoritative storage format are independent axes.
A graph of unversioned IDs alone does not satisfy R6.

| Alternative | R6: outdated-information detection | R7: mechanical maintenance | Assessment |
|---|---|---|---|
| Current D6–D8 | Replacement is visible; Unknown completion and dependency assessment bases are not tracked | Title/path/index edits remain manual | Does not meet the new requirements |
| A: new proposition ID for every substantive change, including Unknown completion | Makes changes visible, but still needs assessment records, source-state tracking, and lifecycle handling | Under current archive/link rules, increases reference and index work | Identity change alone is insufficient |
| B: stable logical IDs, identifiable revisions, assessment records; documents remain authoritative | Can meet R6 if revisions cover meaning, dependencies, supporting specifications, and lifecycle changes | Requires tooling for indexes and references; revisions alone do not remove coupling | Viable incremental candidate |
| C: revisioned data graph authoritative; documents/indexes generated | Can meet R6 with the same revision and assessment semantics as B | Removes duplicated metadata authorship by construction, but adds schema, migration, generator, and recovery costs | Strong candidate, not yet justified over B |

A can also use stable logical groupings, automated views, and assessment records;
at that point its immutable IDs function much like B/C's revision IDs. The useful
question is what references denote, not whether every identifier changes.

## Scenario walkthrough

- **Unknown completion or established-obligation change:** all candidates must
  distinguish the resulting information states and queue affected reviews. A does
  so by new IDs, B/C by revisions. None may silently carry assessments forward.
- **Title correction:** A need not replace an ID for a cosmetic change, but its
  existing links still need repair. B needs reference tooling; C regenerates labels.
  A conservative content-revision scheme may request extra reviews for cosmetic
  edits; selective invalidation needs an explicit, tested classification rule.
- **Retirement, replacement, restoration:** track lifecycle events, not just text
  hashes. Restoring identical content must not reuse an old assessment silently.
  Keep historical references pinned; selecting a replacement remains a judgment.
- **A → B → C dependency chain:** when A changes, report B's direct review need
  and C's affected path. After B is reassessed, derive remaining chain status from
  unresolved reviews; changing B itself invalidates assessments that relied on it.
  Traverse cycles with visited-state tracking; a cycle does not establish validity.
- **Dual representations:** neither generation nor a shared graph excuses missing
  content in either representation. Generated protocol and development views must
  each include their required content and be independently readable. A shared data
  source is a possible new choice, not permission to rewrite D9 silently.

## Recommendation

Prefer stable logical identity plus identifiable revisions and explicit dependency
assessment records. Prototype B first, alongside a small C representation using
identical fixtures. Do not replace the current protocol merely to force new IDs.

The minimum candidate model needs proposition identity, revision identity,
lifecycle state/events, dependency assertions, and assessments identifying source
revision, target revision, dependency, and outcome. Old bases remain retrievable;
missing or mismatched assessments remain visible. Do not hash assessment metadata
into proposition content and thereby create endless review-only revision cascades.

A repository-wide commit ID can locate history, but using every new commit as every
node's revision would falsely invalidate unrelated records. Use per-record change
tracking or equivalent fingerprints with explicit lifecycle and supporting-content
coverage. An immutable target revision identifies historical evidence; it must
also be compared with the intended current target to detect change.

Before adopting B or C, run R6's cases and Q2-style maintenance scenarios with equal
content, active/archived incoming references, tools, and correctness criteria. Q2's
current Unknown-retains-ID instruction is baseline-specific: variant ID rules must
be reported explicitly, not silently treated as the same procedure. Measure authored
and generated edits separately, including migration and ongoing tool burden.

Adopt C over B only if its measured reduction in coordinated edits and repair work
justifies that extra machinery without degrading selective retrieval. Until then,
this evaluation recommends revision-aware dependencies, not a graph database or
an unmeasured claim of minimal maintenance cost.
