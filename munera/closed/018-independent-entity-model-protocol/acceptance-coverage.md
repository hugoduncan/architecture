# Specification acceptance coverage

Scope: standalone specification and illustrative examples in the working repository,
compared with the committed publication at ea906f1. Requirements: EM-R1 revision 1,
EM-R2 revision 2, EM-R3 revision 1. Row IDs below are evidence labels, not new requirements.

All rows have specification/example evidence on author inspection. Independent review
passed; its evidence-link finding is resolved in [closure review](closure-review.md). Coverage
is not implementation conformance, automatic approval, or an Addresses assessment.

## Evidence key

Paths below are relative to the repository root. The [protocol entry](../../../systura-entities-protocol.md)
links all subject pages; the [example index](../../../systura-entities-protocol/examples/INDEX.md)
links all example records. In the tables, S means systura-entities-protocol/ and E means
systura-entities-protocol/examples/. References identify sections or named records.

## EM-R1: language-independent bounded abstractions

| Clause | Governing evidence | Example evidence and judgment |
| --- | --- | --- |
| R1.1 Common concepts across Python, JavaScript, Clojure | S/entity-semantics.md, Abstraction limits; S/record-fields.md, Entity definition | E/language-implementations.md: PUB-python-publisher, PUB-js-publisher, PUB-clojure-publisher use the same record format. |
| R1.2 Class/method, record/protocol, map/functions without forced split | S/entity-semantics.md, Abstraction limits | The three adapters combine configuration/data and behavior; source constructs explain boundaries rather than select schemas. |
| R1.3 Unrealised entity and justified shared contract | S/entity-semantics.md, Partial and unrealised definitions | PUB-offline-publisher has an interpretable deferred-delivery boundary; PUB-publish-contract has independent identity because multiple adapters provide it. Unknown retention details do not define identity. |
| R1.4 Calls and input/output without lower-level nodes | S/relationships.md, Calls/Accepts/Returns; S/entity-semantics.md | E/language-contracts.md: PUB-publish calls PUB-encode, accepts PUB-document, returns PUB-receipt. No parameter, field, call-site, closure, or runtime node. |
| R1.5 No Decisions runtime or automatic extraction dependency | Entry, Authority and scope; Compatibility and implementation limits | All language and model examples define their records directly. No generated artifact or Decisions tool is needed to interpret them. |
| R1.6 Types, instances, representations and labels remain distinct | S/entity-semantics.md; S/vocabulary.md | Value contracts describe document/receipt meaning, not runtime objects. Provides does not prove conformance; labels neither choose schemas nor imply instantiation. |

## EM-R2: independently bounded models

| Clause | Governing evidence | Example evidence and judgment |
| --- | --- | --- |
| R2.1 One subject, different boundaries and repeated suffixes | S/model-boundary.md; S/record-fields.md | E/model-alternatives.md compares SYSFCA-publication and SYSKAOS-publication side by side. E/fca-records.md and E/kaos-records.md provide distinct headers, full IDs, and full local link targets. |
| R2.2 Two composition views, not two models | S/relationships.md, Identity and composition; S/vocabulary.md | SYSFCA-rendering has two Part of links to SYSFCA-publication with logical-structure and code-organization keys, both declared in SYSFCA vocabulary. |
| R2.3 Local target resolution and conflicting replicas | S/model-boundary.md, Identity; S/revisions-and-lifecycle.md, Replicas and collisions | E/invalid-and-incomplete.md rejects cross-model and absent local targets. E/lifecycle-and-citations.md rejects materially conflicting replicas rather than choosing a path/branch. |
| R2.4 Membership separate from composition and method | S/model-boundary.md opening rules | SYSKAOS-delivery is a model member and external dependency, not a system constituent. FCA/KAOS origins are illustrative; no method completeness or identity from method is claimed. |
| R2.5 Collection collision checks and no redirection | S/model-boundary.md, Identity; S/identifiers-and-references.md | E/model-alternatives.md and E/invalid-and-incomplete.md reject unrelated same-prefix models and suffix-only substitution; worldwide uniqueness is not claimed. |
| R2.6 Local meaning and independent evolution | S/vocabulary.md, Typed resolution and Meaning and revision | SYSFCA and SYSKAOS retain separate local definitions. Equal names/locators imply no equivalence; external mutable glossaries cannot silently supply changed meaning. |

## EM-R3: independent lifecycle and references

| Clause | Governing evidence | Example evidence and judgment |
| --- | --- | --- |
| R3.1 Change/retire one of two cited models independently | Entry, Authority and scope; S/revisions-and-lifecycle.md | E/lifecycle-and-citations.md: C changes SYSFCA, D retires it; neither changes SYSKAOS nor retires the independent decision document. |
| R3.2 Rename retains exact reference or explicit failure | S/retrieval-and-discovery.md, Read operations and Validation and failure; S/identifiers-and-references.md | Hypothetical A/B occurrences retain SYSFCA-publication@1 at A despite B's rename. Missing A, shallow/grafted history, revision mismatch, and missing entity cause failure, not substitution. |
| R3.3 Independent revision/lifecycle mechanics | S/revisions-and-lifecycle.md; S/storage-and-indexes.md | A–E show non-material same-revision occurrence, material advance, separately committed retire/restore, and pending edits. No Decisions pin or review ledger is required. |
| R3.4 Identity is not exact bytes; retention is explicit | S/model-boundary.md; S/retrieval-and-discovery.md, Retention | Revision-only lookup returns A/B occurrences. Exact lookup uses full commit context; reflogs and numbers alone cannot recover lost content. A–E are hypothetical, not fabricated execution evidence. |

## Task acceptance: all seven bullets

| Criterion | Evidence | Disposition on author inspection |
| --- | --- | --- |
| A1 Standalone specification | Entry and all eleven subject pages | Direct governing rules; no normative dependency on task files or Decisions implementation. |
| A2 FCA/KAOS alternatives and full IDs | R2.1, R2.4 | Covered by comparison plus complete common records and local targets. |
| A3 Two decomposition keys in one model | R2.2 | Covered by typed local vocabulary and two distinct link identities. |
| A4 Rename/alternative, duplicate copies, target isolation, no inferred equivalence | R2.3–R2.6; R3.2 | Covered by rules and positive/negative cases. |
| A5 Cross-language common records and bounded behavior | R1.1–R1.4, R1.6 | Covered; no lower-level or runtime entity introduced. |
| A6 Independent lifecycle, retained citations, unavailable history | R3.1–R3.4 | Covered as specification scenarios, not executed history-tool tests. |
| A7 Checks, catalogs, glossary, maintenance, revisions and compatibility | S/validation.md; storage-and-indexes.md; vocabulary.md; maintenance.md; revisions-and-lifecycle.md; entry limits | All required subjects specified. Structural/change-history/semantic results remain separate. |

## Evidence limits

The SCLI/DCLI trials add practical model-authoring evidence, not proof of every
protocol operation. DCLI source-review corrections are recorded separately. No
Entities parser, validator product, retrieval engine, generator, or viewer is required
or claimed. Concrete citation embedding in Decisions and performance/usability
measurement remain outside this task. No affirmative Addresses pin is published here.
