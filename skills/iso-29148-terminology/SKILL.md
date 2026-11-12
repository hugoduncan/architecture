---
name: iso-29148-terminology
description: Explain and apply requirements-engineering terminology associated with ISO/IEC/IEEE 29148:2018. Use to define or compare terms, build a project glossary, review terminology in requirements and architecture documents, or distinguish requirements, constraints, stakeholders, verification, and validation. Includes 37 terminology paraphrases and 16 abbreviations; not a compliance assessment.
---

# Apply ISO 29148 terminology

## Purpose and authority

Use **ISO/IEC/IEEE 29148:2018, Systems and software engineering — Life cycle
processes — Requirements engineering** as the requested terminology reference.
Keep standard meanings, project meanings, and explanatory examples distinct.

Read [glossary.md](glossary.md) for the terminology index and
[distinctions.md](distinctions.md) for application checks and examples.

The glossary contains concise paraphrases, not exact normative wording or all
qualifying notes. Application guidance and examples are labeled separately.

## Choose the requested mode

- **Explain:** define a term in plain language and distinguish its nearest
  confusable concept.
- **Compare:** explain the semantic difference and its effect on a concrete case.
- **Review:** find ambiguous, inconsistent, or overloaded usage in supplied text.
- **Build a glossary:** map project vocabulary to candidate standard concepts,
  retaining differences and unresolved mappings.
- **Verify against the standard:** consult an authorized copy or supplied excerpt;
  confirm the edition. If unavailable, report the gap
  rather than treating a paraphrase as exact normative wording.

Ask about the edition or system boundary only when the answer depends on it.
Default to the 2018 edition, not a silently substituted earlier or later
edition. Do not assume that “system” means only software.

## Workflow

1. Identify the question, source documents, system of interest, and relevant
   lifecycle context. For reviews, preserve original wording and locations.
2. Extract the terms actually in use. Include acronyms and local synonyms. Do not
   generate a large glossary when the user asks about one distinction.
3. Look up candidate meanings in the indexed term files. For a missing term, use
   an authorized source if available; otherwise label any explanation as general
   engineering usage, not as an ISO definition.
4. Distinguish terminology paraphrases, general engineering usage, project
   definitions, and unresolved mappings. Do not present a paraphrase as an exact
   quotation or imply a fresh standards inspection when using this skill.
5. Compare usage with the intended meaning. Check object, scope, actor,
   obligation, lifecycle level, and evidence. Similar words do not establish
   equivalence. One project term may map to several concepts.
6. Suggest the smallest clarification that preserves intent. Separate a wording
   correction from a changed obligation. Do not invent thresholds, acceptance
   conditions, stakeholder approval, or design constraints.
7. Report findings and unresolved terminology questions. Edit project documents only
   when requested. A glossary review does not establish standards conformance.

## Output

For a single question, return the working meaning, the important distinction,
a short example if useful, and any uncertainty.

For a glossary or review, use this record structure, omitting empty fields when
unnecessary:

| Field | Content |
| --- | --- |
| Term and aliases | Original project wording; expansion of acronyms |
| Working meaning | Concise paraphrase, with its scope |
| Candidate standard concept | Mapping or unresolved alternatives |
| Interpretation | Terminology paraphrase, general usage, project definition, or unresolved |
| Project usage | Document location and local meaning |
| Finding | Consistent, ambiguous, conflicting, or unresolved |
| Proposed clarification | Wording proposal, not an unapproved decision |
| Example / contrast | Concrete use and nearest confusable concept |
| Open question / owner | Missing evidence or required decision |

Keep project-specific definitions explicitly labeled even when useful. Never
silently overwrite a domain meaning with a standards meaning.

## Completion checks

- Paraphrases and project definitions are distinct; no invented quotations.
- Exact wording and conformance claims require source inspection, not paraphrases alone.
- Examples and practice guidance are not represented as standard definitions.
- Needs, requirements, constraints, and design choices are not conflated.
- Verification and validation name the object and reference being checked.
- Unverified mappings and missing terms remain explicit.
- Documents stay below 1,000 words; split by subject when needed.
