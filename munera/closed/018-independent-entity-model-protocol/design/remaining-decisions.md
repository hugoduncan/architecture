# Remaining decisions and scope

The standalone specification and examples selected by EM-D22 are published. The
[acceptance matrix](../acceptance-coverage.md) maps EM-R1–EM-R3 and all task criteria.
[Closure review](../closure-review.md) records independent findings and their disposition.
Any governing gap found there must be resolved explicitly, not hidden by examples.

## Selected boundaries

EM-D11–EM-D16 select storage, indexes, fields, vocabulary, relationships, and tokens.
EM-D19–EM-D21 select discovery, maintenance, and validation contracts. These are no
longer pending design choices. SCLI and DCLI are authored model data under
`systura/entities/`; they are not an Entities tooling implementation. Development
requirements and choices remain in `systura/decisions/entity-model-protocol/`.

## Outside this task

Concrete cross-protocol citation embedding, Entities tooling, automatic extraction,
performance measurement, and future relationship extensions remain separate work.
EM-D17 leaves external-citation packaging to consumers; a mandatory repository-ID
encoding is not an unresolved protocol decision. No new choice is selected here.
