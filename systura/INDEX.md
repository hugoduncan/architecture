# Systura development description

This directory describes Systura's own development: its requirements, decisions,
qualities, and their relationships. Start with the [requirements index](requirements-index.tsv),
[decisions index](decisions-index.tsv), or [qualities index](qualities-index.tsv),
then read selected definitions. Each index row contains ID, entity, title, and
repository-root-relative path, separated by tabs with no header.

The description is complete without consulting the separately maintained protocol
in `systura.md` and `systura-protocol/`. Conversely, the protocol needs no development
records to specify its rules. Neither representation takes precedence over the
other or incorporates missing content from it. Changes should be reviewed in both;
disagreement requires explicit reconciliation, not silent inheritance.

[D9](systura/decisions/D9-keep-protocol-and-development-description-independent.md)
records this independence choice and its trade-offs.

The [relationship specification](relationships.md) is part of this description;
its protocol counterpart is maintained separately. The
[relationship index](relationships-index.tsv) contains source ID, relation, and
target ID. [D1](systura/decisions/D1-use-TSV-for-index-files.md) and
[D2](systura/decisions/D2-use-separate-file-for-each-item.md) describe storage,
[D7](systura/decisions/D7-retain-retired-propositions-and-replace-material-changes.md)
describes lifecycle and identity-preserving completion, and
[D8](systura/decisions/D8-require-minimum-proposition-fields.md) records all required
fields. See the [glossary](systura/glossary.md) for core terms.

This describes recorded development information, not guaranteed capture of every
concern, semantic relevance, or consistent decisions across sessions. Assessment
methods are defined; benefits remain unmeasured unless evidence states otherwise.
