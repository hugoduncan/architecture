# Adopted replica reconciliation cases

These illustrate EM-D9; they are design checks, not implemented merge operations.

- Two identical copies of SYSFCA are replicas. Do not treat paths as separate model
  identities or discard required commit provenance when selecting a current copy.
- Two SYSFCA revision 3 occurrences differ only in reviewed spelling. Retain required
  occurrences and explicitly select or combine wording. A non-material result may
  keep revision 3; reads still distinguish exact commits.
- Copies declare revisions 3 and 4. Review continuity and changes before integration;
  do not select revision 4 merely because its number is larger or commit newer.
- One replica adds an entity at revision 4; another changes vocabulary at revision 5.
  If identity and allocation review finds no conflict and a combined result is
  material, allocate revision 6 when 5 is the highest retained allocation. Review
  all resulting membership, identities, links, vocabulary, and lifecycle.
- Two materially different definitions claim SYSFCA revision 3. Stop integration
  with an allocation error. Creating revision 4 cannot repair the conflicting
  revision 3 claim. Do not renumber citations or discard required occurrences.
- Independent collections use SYSFCA for unrelated subjects. Stop with an identity
  collision; no branch, timestamp, or path selects the owner. Require explicit
  identity/reference reconciliation before combining collections. No automatic repair
  operation is supplied by this initial protocol.
- A copy becomes an independently maintained alternative. Give it a new model ID;
  do not reinterpret references to SYSFCA as references to that alternative.
- One replica is active and another retired. Review lifecycle explicitly under EM-D7,
  without bypassing required revisions or separate lifecycle commits. A clean Git
  merge cannot settle the intended lifecycle state.
- SYSFCA and SYSKAOS disagree about one subject but have distinct identities. This
  is permitted model plurality, not itself a replica or allocation conflict.
