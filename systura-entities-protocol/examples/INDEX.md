# Protocol examples

These are self-contained illustrative descriptions, not extracted code, generator
output, runtime evidence, or an implemented Entities store. Each fenced record is
model content in the described example, not a definition owned by this documentation.
The [protocol](../../systura-entities-protocol.md) supplies governing rules.

- [Model alternatives](model-alternatives.md): one subject, two purposes and namespaces.
  [FCA records](fca-records.md) and [KAOS records](kaos-records.md) supply headers,
  vocabulary, full entity records, and local outgoing links.
- [Language-independent abstractions](language-abstractions.md): one model containing
  Python, JavaScript, and Clojure abstractions. [Implementations](language-implementations.md)
  and [contracts/operations](language-contracts.md) give complete common entity records,
  including an unrealised entity and an independently shared contract.
- [Lifecycle and citations](lifecycle-and-citations.md): retained occurrences, pending
  changes, rename, retirement/restoration, replicas, and independent consumers.
- [Invalid and incomplete cases](invalid-and-incomplete.md): structural errors,
  semantic limits, and unavailable history remain distinct.

The record examples omit optional sections when unused. They describe intended
meanings, not full on-disk fixtures with generated catalogs. No validator or tool
conformance result follows from reading them.
