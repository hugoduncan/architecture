# Contract and operation records

All targets below are members of [PUB](language-abstractions.md). These are common
entity records, not language-specific parameter or runtime schemas.

```markdown
# PUB-publish-contract Publication contract

## Definition

Describes accepting a document for publication and producing a receipt when publication completes.

## Boundary

Covers caller-visible publication capability, not transport details or unconditional success.

## Identity rationale

Several adapters supply this capability; independent references justify a shared local contract.
```

```markdown
# PUB-publish Publish

## Definition

Coordinates document encoding and publication, with a completion receipt where successful.

## Boundary

Includes the publication operation; excludes adapter configuration fields and individual execution instances.

## Identity rationale

Independent invocation and input/output relations justify an operation identity.

## Relationships

### calls PUB-encode

May directly invoke encoding when the input needs conversion.

### accepts PUB-document

Accepts documents meeting the selected adapter constraints.

### returns PUB-receipt

Can return a receipt after successful publication; failure is not modeled as guaranteed return.
```

```markdown
# PUB-encode Encode

## Definition

Converts an accepted document into its publication representation.

## Boundary

Describes conversion behavior, not expression nodes, buffers, or particular calls.

## Identity rationale

The independently invoked behavior needs a target identity.

## Relationships

### accepts PUB-document

Reads a supported document; not every possible document must be supported.
```

```markdown
# PUB-document Document

## Definition

Describes publication input content and the contract for its interpretation.

## Boundary

Covers the value abstraction; excludes specific document objects and individual parameter identities.

## Identity rationale

Independent input-contract references justify this abstraction.
```

```markdown
# PUB-receipt Receipt

## Definition

Describes a completion result identifying a successfully published document.

## Boundary

Covers result meaning, not a particular returned object or guaranteed success.

## Identity rationale

The output contract needs an independent reference.
```

Calls does not generate Uses automatically. No extra generic assertion repeats the
Calls/Accepts/Returns claims. No parameter or individual runtime value is a target.
