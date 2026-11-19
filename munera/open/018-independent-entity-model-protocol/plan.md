# Approach

Public protocol name: Systura Entities; Systura Decisions is its independent
sibling in the Systura family. Task 020 handles the Decisions path migration;
commands remain unchanged. Evaluate the proposed `systura/entities/` location
when selecting Entities storage. No internal layout is selected yet.


1. Close the obsolete Systura-extension task and explicitly replace its requirement.
2. Define the standalone subject and requirements; review the prior choices rather
   than silently inheriting Systura scope or copying task contents.
3. Settle the model boundary, semantic model IDs, prefixed entity identity, and isolation.
4. Specify version identity and independent lifecycle next. Include retained exact
   references, missing history, rename versus alternative, and conflicting replicas.
5. Select reference syntax, record/storage/index/glossary formats, and maintenance.
   Do not inherit proposition revisions or pins merely because Systura describes
   this protocol's development.
6. Publish standalone protocol documentation and an independently complete
   development description. Model any introduced design/software components.
7. Review positive, negative, and lifecycle examples; document unsupported tooling
   and cross-protocol integration. Then decide task closure.

## Risks

- Treating model disagreement as invalidity: validate each model in its own scope.
- Identity by code/name/method: use explicit IDs and semantic continuity.
- Copying methods wholesale: FCA/KAOS are sources of models, not required ontologies.
- Accidental protocol coupling: development records are not runtime dependencies.
- Reusing old decisions without context: use carry-forward-review.md.
- Premature implementation: no CLI/viewer or extractor changes in this task.

No commit, generator, model version schema, or protocol implementation is implied
by completion of the task-transition and identity-design work.
