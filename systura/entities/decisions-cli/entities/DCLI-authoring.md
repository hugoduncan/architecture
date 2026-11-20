# DCLI-authoring Explicit authoring proposal service

## Definition

Prepares pin, revision-marker, and new-marker proposals from explicit caller
classifications. Each proposal captures current states, checks required retained
allocations and conflict assertions, parses proposed output, binds a publication
request, and supplies preview pending context and proposed-catalog diagnostics.

## Boundary

Does not write, stage, commit, author proposition meaning, or prove the caller's
materiality/reconciliation judgment. Revisions here belong to Decisions propositions,
not to this Entities model.

## Identity rationale

Groups the three authoring mechanisms by their shared explicit-judgment responsibility.

## Kind labels

- service

## Source locators

- scripts/systura_authoring.py — pin_proposal, revision_proposal, init_proposal

## Relationships

### part-of DCLI-cli responsibilities

Supplies this responsibility within DCLI-cli.

### uses DCLI-capture

Starts with manifest-bound current inputs; initialization permits bounded draft preparation.

### uses DCLI-retained-history

Checks known identities and retained revision allocations.

### uses DCLI-conflicts

Blocks relevant asserted conflicts before returning a usable proposal.

### uses DCLI-catalog-parser

Validates proposed definition/index content.

### uses DCLI-publisher

Binds exact input/proposal manifests and constructs named Proposal values.
