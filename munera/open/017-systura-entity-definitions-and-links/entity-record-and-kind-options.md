# Entity record and kind options

This comparison supports [design.md](design.md). The user accepted the common record and optional
overlapping kind labels. Storage and remaining mechanics are not selected. It applies the settled abstraction,
selection, and extraction rules to the three worked examples.

## Record alternatives

| Alternative | Fit to examples | Cost or limit |
| --- | --- | --- |
| Separate formats for components, types, interfaces, and functions | Can describe each example separately | Overlapping aspects require duplicate fields, multiple formats, or an arbitrary primary category |
| Common record with kind-specific required fields | Shares identity and basic description | Needs rules for overlapping kinds, conflicts, and changing classifications |
| Common record with a substantive definition and optional descriptive sections | Describes Catalog, transport, Capture context, Result sink, and functions without forced partitions | Meaning needs review; fewer category-specific mechanical checks |

**Selected:** Use the common record without kind-dependent required fields
initially. The examples demonstrate no need for separate schemas. This does not
select storage, serialization, or revision metadata.

## Selected common content

| Content | Selected treatment | Purpose |
| --- | --- | --- |
| ID | Required and known | Stable logical reference independent of source name or location |
| Name | Required and known | Human-readable navigation |
| Definition | Required substantive content | Cohesive meaning, responsibility/contract, and boundary; explains independent identity |
| Kind labels | Optional and overlapping | Search and grouping, not a substitute for meaning |
| Source locators | Optional, potentially multiple | Locate supporting declarations without requiring code or one declaration per entity |

Data shape, operations, and contract may be described together inside the definition.
Separate headings are permitted for readability; they do not create separate entities.
No field requires an existing relationship. Details that are not useful remain absent.
Partial definitions must distinguish the entity and explain its modeling purpose;
substantive gaps are explicit questions. `Unknown` alone is insufficient. Revision, lifecycle, and authoritative links await their own design choices.

## Kind alternatives

| Alternative | Benefit | Cost or limit |
| --- | --- | --- |
| Required exclusive kind | Simple grouping and endpoint checks | Conflicts with overlapping type/interface/component aspects |
| Required multiple kinds from a controlled vocabulary | Grouping and mechanically known labels | Requires vocabulary governance and classifications even when the definition suffices |
| Optional multiple descriptive labels | Allows overlap and selective classification | Labels alone cannot enforce semantic endpoint constraints |
| No kind field | Smallest record; meaning stays in the definition | Less direct filtering and grouping |

**Selected:** Optional multiple descriptive labels, with no schema or
relationship permissions selected by a label. Their purpose is navigation. The
labels remain language-independent. The user selected project-defined labels
with short shared-glossary meanings and reuse of existing fitting labels. Glossary
storage and maintenance remain open.

If validation later needs semantic categories, define that need explicitly rather
than silently turning descriptive labels into a type system.

## Check against the examples

- **Catalog:** One definition combines records, relationships, diagnostics, and
  projection behavior. A class locator is optional metadata. No separate behavior
  entity is required. Type or abstraction labels can overlap without changing meaning.
- **Read orchestration:** One definition spans scheduling and regional-state
  responsibilities across several source locations. A component label does not
  require one enclosing declaration.
- **Transport contract:** Separate identity is justified by orchestration and
  alternative providers. Its definition covers requests, results, and behavior;
  an interface label does not prohibit a data description.
- **Result sink:** One definition combines map state and operating functions.
  It uses the same record as Catalog despite the different language representation.
- **Run tests:** A function definition states its public operation and contract.
  It requires neither parameter records nor a different entity schema.
- **Local fixture transport:** A hypothetical entity has a useful definition
  without code or source locators. Its record does not require realisation status.

These checks support the choices; they do not prove all future use cases fit.

## Remaining decisions

The user accepted one common content model with required ID, name, and substantive
definition; optional source locators; no kind-dependent required fields; and
optional overlapping kind labels used for navigation, not semantic authority.

The user also selected [choices 8–11](project-decisions/labels-definitions-and-validation.md):
shared label meanings, useful partial definitions, semantic endpoint roles independent
of labels, and structural checking separate from semantic review. These resolve the
policy questions, not their implementation. [Choices 12–14](project-decisions/relationship-vocabulary.md)
select the initial relationship vocabulary. [Choices 15–17](project-decisions/link-structure-and-identity.md) select logical link
structure and identity. Next resolve entity IDs, file syntax, and storage.
Glossary storage, link serialization, validation mechanisms, revision, and lifecycle
remain open. Protocol implementation remains gated on the remaining design.
