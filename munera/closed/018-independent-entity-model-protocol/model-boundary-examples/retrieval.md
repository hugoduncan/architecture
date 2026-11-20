# Adopted retrieval cases

These are design cases for EM-D8, not executable tool tests. Commit A and commit B
stand for full retained, reachable Git commit object IDs, not accepted branch names.

- SYSFCA revision 3 occurs at A and B with a reviewed spelling-only difference.
  Revision resolve returns both occurrences with provenance; it does not guess one.
- Exact resolve for SYSFCA revision 3 at A returns A's model state when content is
  requested. Entity selection uses its full ID and A's links and vocabulary.
- SYSFCA moves after A. Retrieval locates A's content through A's own catalogs,
  not the current directory or a replacement model.
- An entity is absent from the selected occurrence: return an error even if another
  occurrence contains that ID. Do not fill the missing content from elsewhere.
- A commit exists but declares SYSFCA revision 4: an exact request for revision 3
  fails. A branch expression is not an accepted exact commit selector.
- Required history is unavailable, shallow, or grafted: fail explicitly. Do not
  return partial success or conclude that a revision never existed. Ignore Git
  replacement objects when reading the retained history.
- Two occurrences are identical: grouping is permitted only if both commit
  provenances remain available. Different text alone is not a material conflict;
  a known materially conflicting allocation is an error, not a merge instruction.
- Working or staged content differs from HEAD but retains revision 3: current
  reports pending. A new uncommitted model has no committed reference. A malformed
  catalog cannot be reported as a clean model.
- A required occurrence becomes reachable only through a reflog: it no longer meets
  durable retention rules. A stable revision number cannot recover missing content.
- Reading a retired occurrence neither restores the model nor changes any citation.
  The same failures and exact-selection rules apply to active and retired models.
