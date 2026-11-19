# Project decisions

## Store Decisions below the Systura family directory

- Subject: protocol document locations and Decisions catalog/model locations.
- Alternatives: retain generic paths; top-level `systura-decisions/`; family-scoped
  `systura/decisions/` with a separate proposed Entities branch.
- Choice: family-scoped Decisions storage; explicit Decisions protocol document names;
  protocol model named `systura-decisions-protocol`; family index remains at
  `systura/INDEX.md`.
- Rationale: user selected the family grouping instead of a separate top-level store.
- Consequences: coordinated tool and content migration; retained layouts remain
  readable. Entities placement is proposed only. Protocol authority and lifecycle
  remain independent. Model recording and conflict review are implementation steps.

## Model recording and materiality

- D38 records the coordinated family-path choice and its independent protocol scope.
- D36 replaces D1's index-location choice while retaining its TSV schema. D37 replaces
  D2's definition-location choice while retaining one file per proposition. D1/D2
  retire at revision 2; successors begin at revision 1.
- D9/R5/R17 location references and D15's example path receive nonmaterial repairs.
  D34 and D35 retain their prior naming/terminology migration scopes unchanged.
- Incoming targets and pins remain unchanged. New Addresses links are unassessed;
  pending edits and structural checks do not establish relationship approval.
