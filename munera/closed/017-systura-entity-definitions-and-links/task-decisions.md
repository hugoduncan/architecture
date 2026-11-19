# Task decisions

These choices bound task 017; they do not prohibit separate future extensions.

## 1. Keep the first extension focused on entities and entity-to-entity links

- **Subject:** Scope of task 017.
- **Alternatives:** Include decision traceability and assertion evidence now; define
  entities and their links first.
- **Chosen alternative:** Define entities, relationship types, and entity-to-entity
  links. Exclude proposition links, assertion-status/evidence models, and realisation
  tracking. Leave CLI/viewer implementation and broad migration to later work.
- **Rationale:** The user explicitly deferred decision connections and separated
  intended/observed status from this model. A focused protocol task preserves that boundary.
- **Consequences:** This task will not provide a complete architecture traceability
  system or executable support. Recording protocol-development choices remains allowed.

## 2. Resolve the design before editing the protocol

- **Subject:** Task execution sequence.
- **Alternatives:** Treat the conversational sketch as approved; preserve it as
  candidate design and resolve its open questions first.
- **Chosen alternative:** Use the design gate in plan.md. Task creation does not
  authorise protocol implementation or approve the suggested fields and link names.
- **Rationale:** The user asked to track the work; several semantic and storage
  choices have not been discussed.
- **Consequences:** The task is open and needs design work before implementation.

## 3. Evaluate the design against three source-based examples

- **Subject:** Design evaluation for task 017.
- **Alternatives:** Evaluate only abstract examples; use one implementation;
  compare examples across applications and languages.
- **Chosen alternative:** Use the [Systura CLI](cli-entity-link-example.md),
  [Systura viewer](viewer-entity-link-example.md), and
  [Scry](scry-entity-link-example.md) examples when comparing entity records,
  relationship descriptions, and link representations.
- **Rationale:** The examples expose different concerns: code structure and
  type identity; interfaces and communication; and namespaces, structural types,
  and callback contracts across languages.
- **Consequences:** Review the selected design against all three examples.
  Preserve source scope and inspection limits. These examples are design checks,
  not authoritative entity records, complete architecture models, or proof that
  the protocol covers every language.

## 4. Use examples to test distinctions, not to prescribe a vocabulary

- **Subject:** How example relationships influence the first extension.
- **Alternatives:** Adopt every candidate relation; collapse them into generic
  links; select a small vocabulary with explicit semantic limits.
- **Chosen alternative:** Preserve the distinctions relevant to supported links.
  Explicitly defer unsupported relations rather than encode them with misleading
  labels. State the selected abstraction level. Example names do not become
  mandatory relationship types merely because they appear in an example.
- **Rationale:** The examples reveal semantic requirements without settling the
  representation. Adding every suggested type would expand the task into a full
  ontology before the core design is resolved.
- **Consequences:** Fields, qualifiers, and interface descriptions remain alternatives
  for design review within the language-independent extraction boundary.
  Acceptance does not require support for every example relation. No project-wide
  vocabulary or storage choice follows from this task-internal choice.

## 5. Keep examples within the selected extraction boundary

- **Subject:** Granularity of the task's worked examples.
- **Alternatives:** Retain detailed object and language-mechanism graphs; revise
  the examples to common concepts down to functions and abstractions defining data, operations, or both.
- **Chosen alternative:** Use the bounded examples. Remove parameter entities,
  object-instance graphs, Var/value decomposition, and binding-mechanism links.
  Explain relevant behavior in component, function, type, or interface descriptions.
- **Rationale:** The user selected a language-independent model and a lower
  extraction boundary of functions and abstractions defining data, operations, or both.
- **Consequences:** The examples test the common model, not complete language
  semantics. Types remain distinct from instances without extracting instances.
  Runtime inventories, automatic extraction, and language metamodels remain out
  of scope. Earlier runtime examples remain recoverable through version history.
