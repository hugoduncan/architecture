---
name: iso-42024-terminology
description: Explain and apply architecture terminology associated with ISO/IEC/IEEE DIS 42024, Architecture fundamentals. Use to define or compare terms, review architecture vocabulary, or build a project glossary. Covers 35 terms through working paraphrases, including architecture versus description, architecture versus solution design, viewpoint versus view, and life cycle phase versus stage. Not normative wording or a compliance assessment.
---

# Apply ISO 42024 terminology

## Purpose and authority

Use this skill for terminology associated with **ISO/IEC/IEEE DIS 42024,
Enterprise, systems and software — Architecture fundamentals**.

Read [glossary.md](glossary.md), then only the relevant term group. Consult
[distinctions.md](distinctions.md) for application guidance.

These are concise working paraphrases, not quotations from the standard or
independently verified normative definitions. The skill covers the DIS (draft),
not a verified final edition. Do not silently substitute another edition or
claim that this skill establishes the current draft status.

Keep four categories distinct: terminology paraphrase,
independently verified standard wording, project definition, and explanatory
example. Clause numbers are navigation aids, not independently verified normative
citations.

## Choose a mode

- **Explain:** give the working meaning and its nearest important distinction.
- **Compare:** show how the concepts differ in a concrete case.
- **Review:** identify ambiguous, overloaded, or inconsistent usage in supplied
  architecture documents without silently changing their meaning.
- **Build a glossary:** map project terms to candidate concepts, preserving
  local definitions and unresolved alternatives.
- **Verify:** consult the official preview, an authorized copy, or a supplied
  excerpt. Confirm its edition/revision and qualifying notes. If unavailable,
  state the gap rather than promoting these paraphrases to normative wording.

## Workflow

1. Identify the entity of interest, its boundary and context, relevant
   stakeholders, and the purpose of the terminology question. Do not assume
   that an entity is software or that an enterprise means an organisation.
2. Extract the terms actually used, preserving wording and document locations
   for a review. Do not produce all 35 entries for a one-term question.
3. Find candidate meanings in the indexed files. For absent terms, label any
   explanation as general usage or a project definition, not an ISO definition.
4. Check whether the text names an entity, activity, information content,
   work product, representation, convention, or lifecycle concept. Use the
   distinctions guide to expose conflation without inventing requirements.
5. Compare the local meaning with the candidate concept. Similar wording does
   not prove equivalence, and one local term can have multiple possible mappings.
6. Propose the smallest clarification that preserves intent. Separate a
   terminology correction from a changed architecture decision or obligation.
7. Report uncertainty and verification limitations. Edit project documents only when
   requested; do not overwrite domain meanings merely to match this glossary.

## Output

For a single term: working meaning, key distinction, optional example, and
any relevant uncertainty or verification limitation.

For a review or project glossary, use the relevant fields:

| Field | Content |
| --- | --- |
| Term / location | Original wording and where it appears |
| Local meaning | Project usage, including aliases |
| Candidate concept | Term and unverified clause number |
| Working meaning | Concise, explicitly qualified paraphrase |
| Interpretation | Working paraphrase, verified wording, project definition, or unresolved |
| Finding | Consistent, ambiguous, conflicting, or unresolved |
| Clarification | Proposed wording, not an unapproved decision |
| Open question | Missing evidence, scope, or edition information |

## Completion checks

- Architecture, its design, its description, and the realised entity remain distinct.
- Examples and practice advice are not presented as ISO requirements.
- No audit, certification, or conformance claim follows from a glossary review.
- Exact quotations and clause assertions require inspection of the stated revision.
- Draft status, dates, and publication estimates require current verification.
- Missing terms and uncertain mappings remain explicit.
- Each document stays below 1,000 words; split by subject if necessary.
