# SYSKAOS records

This independent interpretation shares a subject and local suffix with SYSFCA,
not authority, identity, or lifecycle.

## model.md

```markdown
# SYSKAOS Goal-based viewer allocation

Revision: 1

## Purpose

Explore allocation of timely publication goals and the required delivery contract.

## Subject

The publication viewer.

## Scope

Publication coordination and an external delivery dependency; no runtime nodes.

## Membership criteria

Include responsibilities and contracts needed to explain the selected goal allocation.

## Origin

Illustrative KAOS-derived interpretation, not generated output or complete KAOS analysis.
```

## vocabulary.md

```markdown
# SYSKAOS Vocabulary

## Kind labels

## Decomposition keys
```

## Entities

```markdown
# SYSKAOS-publication Publication

## Definition

Coordinates timely publication and requests delivery under the selected goal allocation.

## Boundary

Includes delivery-request responsibility; excludes implementation of the external delivery service.

## Identity rationale

This responsibility needs independent reference for goal allocation.

## Relationships

### uses SYSKAOS-delivery

Relies on delivery when a representation is ready; this is not composition.
```

```markdown
# SYSKAOS-delivery Delivery contract

## Definition

Describes the capability to accept a prepared representation and make it available to the requesting viewer.

## Boundary

Covers the external interaction contract, not service internals or runtime requests.

## Identity rationale

The external contract needs independent reference as a required dependency.
```

SYSKAOS-delivery belongs to model scope but is not asserted Part of the viewer.
The source-owned Uses target is a full local ID. No goal or decision proposition
is made an entity-to-proposition target by the origin description.
