# Implementation notes

## 2026-11-18 — Task creation

Created task 017 at the user's request. No protocol, model, CLI, or viewer changes
were made. Record fields, relationship vocabulary, and storage remain proposals.

The user excluded connections to decisions and clarified that entities need not
be realised. Intended versus observed is orthogonal to entity and link definitions.
These constraints supersede the earlier suggestion to include decision traceability
and intended/observed status in this extension.

Existing unrelated changes were present in viewer/render.mjs, viewer/tests/render.html,
and the untracked skills/systura/ directory. They were left unchanged.

## 2026-11-18 — CLI example incorporated into design

Updated design.md at the user's request. Added cli-entity-link-example.md with
source references, candidate entities and relations, and a synthetic qualified-link
case. Added acceptance checks for component/module boundaries, import/call limits,
type/instance identity, and parameter roles. Recorded the user's type/instance
clarification in project-decisions.md. No relationship vocabulary was approved.
Entity-to-proposition links and realisation tracking remain excluded. No protocol
or tooling edits were made.

## 2026-11-18 — Viewer example incorporated into design

Added viewer-entity-link-example.md and linked it from the design. Updated the plan,
steps, open questions, and acceptance checks for interfaces distinct from their
participants, inheritance versus instantiation, roles versus default classes,
references versus lifecycle ownership, communication mechanisms, and state
containment. Externality is relative to an application boundary, not physical
remoteness. Source references support the example; illustrative object identities
are not claims about inspected runtime objects.

The candidate relations are design probes, not a selected vocabulary or new project
choices. Existing scope exclusions remain. No protocol, code, or model records changed.

## 2026-11-18 — Scry example incorporated into design

Added scry-entity-link-example.md with the external checkout locator, inspected
revision, file scope, and self-contained semantic cases. Updated design, plan,
and steps for non-class data definitions; names, namespaces, Vars, and values;
macro use versus calls; binding mechanisms and execution scope; callback direction;
and conditional resolution. Condensed example-specific acceptance checks so the
main design remains below 1,000 words.

The optional Kaocha implementation was not inspected. Runtime identities in the
example are illustrative. These lessons are design checks, not selected relation
types or new project decisions. No source, protocol, or authoritative model changes
were made in either repository.

## 2026-11-18 — Examples bounded to language-independent entities

Revised all three examples at the user's request. Removed instance graphs,
parameter identity cases, Var/value decomposition, and binding/mechanism relations.
Retained components, modules, functions, types, interfaces, and relationships at
that level. Native source forms are descriptive information. Updated design,
plan, steps, and decision files to remove conflicting lower-level acceptance
checks and record the user's granularity constraint. Vocabulary remains open.
No source or protocol changes were made.

## 2026-11-18 — Record the language and granularity requirement

Added Systura requirement R29 at revision 1 and its requirements-index entry,
with user-requested language independence and a functions/types/interfaces lower
code boundary. Linked the design to R29. Validated the proposed complete catalog
before writing; no relationship-index change or reviewed pin was needed. Protocol
implementation remains pending; recording the requirement does not establish
satisfaction.

## 2026-11-18 — Add the entity selection rule

Added the user-requested rule to design.md and project-decisions.md: introduce an
entity for independent identification and relationships, not merely for a distinct
implementation detail. Keep other detail in descriptions. The rule operates within
the selected extraction boundary and requires neither existing code nor an already
authored link. No protocol or source changes were made.

## 2026-11-18 — Make cohesive abstractions explicit

Updated R29 with the obligation to model cohesive abstractions that can combine
data, operations, and contracts across declarations. Classified the added governing
obligation and acceptance criteria as a material change to a continuing requirement:
advanced R29 from pending revision 1 to revision 2. R29 has no retained committed
history or incoming links; no pins or index metadata required changes. Validated
its proposed complete catalog before writing. No historical revision-1 occurrence
is claimed.

Updated design, plan, steps, and decision notes. The CLI example uses Catalog/Record
classes with operations; Scry uses its map/functions sink plus a clearly synthetic
record/protocol case; the viewer adds a synthetic shared-contract case with a reason
for independent identity. Exact vocabulary stays open. Lower-level extraction and
runtime modeling remain excluded. Protocol and implementation code are unchanged.

## 2026-11-18 — Rebuild examples around the current abstraction rule

Rewrote the three examples rather than retaining source inventories with appended
qualifications. Each selected entity now states its cohesive meaning and reason
for independent identity. Data, operations, and contracts appear together in the
main definitions. Functions and modules are selected where useful; other source
names remain locators. Contract separation has explicit participant-based rationale.
The viewer fixture transport and Scry record-backed publisher remain clearly
hypothetical, not new implementation claims or selected components to build.

Candidate links have explicit limits. No vocabulary, schema, or source changes
were introduced. Checks cover local links, document size, whitespace, and that
all named candidate-link endpoints have descriptions in the same example.

## 2026-11-18 — Classify decision status and compare record/kind options

Separated settled principles, supported proposals, and unresolved mechanics in the
design. Added entity-record-and-kind-options.md with alternatives, trade-offs, and
checks against the examples. It recommends common content and optional overlapping
navigation labels, without selecting them. Endpoint validation and label governance
remain explicit open questions. Updated the plan, checklist, and task ordering to
make record/kind selection the next user decision. No protocol, R29, or project
choice was changed by these proposals.

## 2026-11-18 — Accept common content and overlapping labels

Recorded the user's acceptance of one common entity record and optional overlapping
kind labels. Updated the design, comparison, project decisions, plan, checklist,
and task ordering. Required content is ID, name, and substantive definition;
locators and labels are optional. Labels provide navigation, not semantic authority.
Remaining mechanics are not approved by implication. No protocol or code changed.

## 2026-11-18 — Adopt label, definition, and validation policies

Recorded accepted choices 8–11 in the linked project-decisions detail file. Updated
design, comparison, plan, steps, and task ordering. Next is initial relationship
vocabulary; storage and validation mechanisms remain open. No protocol/code changes.

## Vocabulary acceptance

Recorded choices 12–14; aligned examples and next steps. Protocol unchanged.
