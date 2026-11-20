# Implementation abstraction records

These are all members of [PUB](language-abstractions.md). The source-language
forms below explain boundaries; they do not select schemas or imply source files exist.

```markdown
# PUB-python-publisher Python publisher

## Definition

A Python class with methods coordinating publication and retaining adapter configuration.

## Boundary

Combines configuration and operations in one abstraction; excludes individual fields and object instances.

## Identity rationale

Clients need an independent reference to the cohesive publication adapter.

## Relationships

### provides PUB-publish-contract

The class supplies the publication capability; conformance requires separate evidence.
```

```markdown
# PUB-clojure-publisher Clojure publisher

## Definition

A Clojure record and its protocol implementations form one publication abstraction.

## Boundary

Includes data and protocol operations needed for publication; excludes record field nodes and runtime record values.

## Identity rationale

The combined record/protocol behavior has one cohesive responsibility.

## Relationships

### provides PUB-publish-contract

Protocol methods expose the described publication capability.
```

```markdown
# PUB-js-publisher JavaScript publisher

## Definition

A JavaScript configuration map and functions operating on it jointly provide publication behavior.

## Boundary

Includes data and functions as one abstraction; excludes individual properties, bindings, and closure instances.

## Identity rationale

The shared responsibility needs one reference despite several source declarations.

## Relationships

### provides PUB-publish-contract

The functions and map together supply the publication capability.
```

```markdown
# PUB-offline-publisher Offline publisher

## Definition

A proposed adapter retains a prepared publication until a delivery channel becomes available.

## Boundary

Includes deferred publication coordination; excludes a specified persistence implementation. Unknown: which retention mechanism meets the intended boundary?

## Identity rationale

The planned responsibility must be discussed independently before code exists.

## Relationships

### provides PUB-publish-contract

Intends to supply the capability after deferred delivery; this is not implementation evidence.
```

The unresolved retention mechanism does not make the planned adapter's identity
uninterpretable. If uncertainty prevented interpretation of its contract, semantic
review would remain incomplete rather than treating this example as approval.
