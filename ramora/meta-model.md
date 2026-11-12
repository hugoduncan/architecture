# Architecture Assertion Metamodel

This metamodel derives from the project ontology:

```text
Purpose + Context -> Architecture -> Embodiment -> Observed qualities
```

It defines the kinds of things that may be asserted, the relations among them, and the minimal structure of an assertion.

## Core Form

An architectural assertion is:

```text
a = <subject, predicate, object, scope, basis, confidence>
```

where:

- `subject` is the architectural thing being described.
- `predicate` is a typed relation or property.
- `object` is the related thing, value, or judgement.
- `scope` identifies where the assertion applies.
- `basis` identifies the evidence or rationale.
- `confidence` records whether the assertion is observed, inferred, intended, assumed, or contested.

Assertions describe architecture when they connect at least two of:

- purpose
- context
- decision
- embodiment
- quality
- evolution

Pure implementation facts become architectural assertions only when they affect responsibilities, relations, constraints, qualities, or change.

## Entity Types

### Purpose Entities

- `Mission`
- `Outcome`
- `Capability`
- `ScopeItem`
- `Behaviour`
- `Value`
- `SuccessCriterion`
- `Priority`
- `LifecyclePurpose`
- `EvolutionExpectation`

### Context Entities

- `Stakeholder`
- `Role`
- `Activity`
- `Organization`
- `Expectation`
- `Risk`
- `ExternalSystem`
- `ExternalInterface`
- `ExternalDependency`
- `Constraint`
- `OperatingEnvironment`
- `FailureMode`

### Architecture Entities

- `Decision`
- `Principle`
- `Pattern`
- `Tradeoff`
- `Assumption`
- `Rationale`
- `Commitment`
- `GovernanceRule`

### Embodiment Entities

- `Element`
- `Component`
- `Interface`
- `State`
- `Connection`
- `Interaction`
- `Abstraction`
- `Boundary`
- `Invariant`
- `Allocation`
- `RuntimeTopology`
- `RuntimeBehaviour`
- `Artifact`
- `Owner`

### Quality Entities

- `Quality`
- `QualityAttribute`
- `QualityObservation`
- `FitnessCondition`
- `Metric`
- `Verification`
- `Test`
- `Evidence`

### Evolution Entities

- `Change`
- `Migration`
- `Version`
- `Deprecation`
- `CompatibilityRule`
- `ErosionRisk`

## Relation Types

### Purpose and Context Relations

- `serves(subject, outcome)`
- `supports(subject, capability)`
- `satisfies(subject, successCriterion)`
- `isInScope(subject, scopeItem)`
- `isOutOfScope(subject, scopeItem)`
- `operatesIn(subject, operatingEnvironment)`
- `constrainedBy(subject, constraint)`
- `exposedTo(subject, risk)`
- `interactsWith(subject, externalSystem)`

### Decision Relations

- `decides(decision, subject)`
- `chooses(decision, alternative)`
- `rejects(decision, alternative)`
- `basedOn(decision, rationale)`
- `assumes(decision, assumption)`
- `respondsTo(decision, contextEntity)`
- `intendedToImprove(decision, quality)`
- `mayDegrade(decision, quality)`
- `realizedBy(decision, embodimentEntity)`
- `supersedes(decision, decision)`

### Embodiment Relations

- `hasResponsibility(component, responsibility)`
- `owns(component, state)`
- `mayRead(component, state)`
- `mayMutate(component, state)`
- `provides(component, interface)`
- `requires(component, interface)`
- `dependsOn(element, element)`
- `calls(component, component)`
- `sends(component, messageOrEvent)`
- `subscribesTo(component, messageOrEvent)`
- `crosses(interaction, boundary)`
- `enforces(element, invariant)`
- `allocates(allocation, logicalEntity, physicalOrOrganizationalEntity)`
- `runsAs(component, runtimeEntity)`
- `stores(state, storageEntity)`

### Boundary and Abstraction Relations

- `separates(boundary, subject, subject)`
- `hides(boundary, detail)`
- `permits(boundary, interaction)`
- `forbids(boundary, interaction)`
- `represents(abstraction, concept)`
- `embodiedBy(abstraction, embodimentEntity)`
- `stabilizes(abstraction, relationOrInterface)`

### Quality Relations

- `exhibits(subject, qualityObservation)`
- `improves(subject, quality)`
- `degrades(subject, quality)`
- `tradesOff(quality, quality)`
- `measuredBy(quality, metric)`
- `verifiedBy(assertion, verification)`
- `violates(subject, fitnessCondition)`
- `conformsTo(subject, fitnessCondition)`

### Evolution Relations

- `changes(change, subject)`
- `preserves(change, invariantOrInterface)`
- `breaks(change, invariantOrInterface)`
- `migrates(change, fromEntity, toEntity)`
- `compatibleWith(entity, versionOrInterface)`
- `deprecatedBy(entity, decision)`
- `atRiskOf(subject, erosionRisk)`

## Assertion Status

Use one of:

- `observed` - directly present in an artifact or runtime fact.
- `intended` - stated by purpose, decision, design note, or policy.
- `inferred` - derived from other assertions.
- `assumed` - accepted without direct evidence.
- `contested` - disputed or contradicted by another assertion.
- `violated` - expected assertion is contradicted by evidence.

## Derivation Rules

These rules convert the ontology into useful architectural assertions.

### Architecture From Decision and Embodiment

If:

```text
realizedBy(decision, embodimentEntity)
```

then infer:

```text
embodimentEntity is architecturally significant
```

when the decision affects responsibility, boundary, dependency, state, interface, allocation, runtime behaviour, quality, or evolution.

### Quality From Embodiment and Context

If:

```text
exhibits(embodimentEntity, qualityObservation)
operatesIn(embodimentEntity, context)
```

then infer:

```text
qualityObservation applies only within that context
```

unless a broader scope is asserted.

### Fitness From Purpose and Quality

If:

```text
serves(architectureEntity, outcome)
satisfies(qualityObservation, successCriterion)
```

then infer:

```text
architectureEntity contributes to purpose fitness
```

within the asserted scope.

### Constraint Violation

If:

```text
constrainedBy(subject, constraint)
forbids(constraint, relation)
observed relation
```

then infer:

```text
violates(subject, constraint)
```

### Boundary Violation

If:

```text
crosses(interaction, boundary)
forbids(boundary, interaction)
```

then infer:

```text
violates(interaction, boundary)
```

### Ownership Conflict

If:

```text
owns(componentA, state)
owns(componentB, state)
componentA != componentB
```

then infer an ownership conflict unless a shared-ownership rule exists.

### Dependency Direction Violation

If:

```text
dependsOn(elementA, elementB)
forbids(rule, dependsOn(elementA, elementB))
```

then infer:

```text
violates(elementA, rule)
```

### Traceability Gap

If an architecturally significant embodiment entity has no relation to any decision, purpose entity, context entity, quality, or constraint, infer:

```text
traceability gap
```

## Consistency Conditions

A valid assertion set should satisfy:

- Every `Component` has at least one responsibility.
- Every mutable `State` has an owner or explicit shared-ownership rule.
- Every `Interface` has a provider.
- Every required interface has a provider or external dependency.
- Every `Boundary` defines permitted or forbidden crossings.
- Every `Invariant` has an enforcement point or an explicit unenforced status.
- Every `Decision` has a subject, rationale, scope, and commitment level.
- Every quality judgement names its scope and evidence.
- Every constraint can be linked to the context or purpose that requires it.
- Every architectural violation identifies the violated rule and evidence.

## Minimal Assertion Record

Use this shape for machine-readable or structured prose assertions:

```text
id:
status:
subject:
predicate:
object:
scope:
basis:
confidence:
```

Optional fields:

```text
source:
decision:
quality:
constraint:
evidence:
verified-by:
valid-from:
valid-until:
```

## Example Assertions

```text
id: A-001
status: intended
subject: billing-service
predicate: owns
object: invoice-state
scope: production architecture
basis: ownership decision D-014
confidence: high
```

```text
id: A-002
status: observed
subject: web-ui
predicate: dependsOn
object: billing-database
scope: source dependency graph
basis: import and connection configuration
confidence: high
```

```text
id: A-003
status: violated
subject: web-ui -> billing-database
predicate: violates
object: persistence-boundary
scope: source and runtime configuration
basis: A-002 and boundary rule B-003
confidence: high
```

## Use

Use this metamodel to:

- state architectural facts explicitly
- derive consequences from project artifacts
- relate implementation facts to purpose and context
- identify missing traceability
- check dependency, boundary, state, and interface assertions
- evaluate qualities with scoped evidence
- distinguish observed architecture from intended architecture
