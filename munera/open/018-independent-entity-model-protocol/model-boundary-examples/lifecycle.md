# Adopted lifecycle cases

Assume SYSFCA revision 4 is active and 4 is its highest retained allocation.

- Retire SYSFCA: keep its model/entity IDs, allocate revision 5, and record the
  transition in Git. It remains discoverable. SYSKAOS and a Decisions record citing
  SYSFCA do not change lifecycle. Existing citations are not redirected.
- Restore the same model with unchanged descriptive text: allocate revision 6 and
  record restoration in a separate commit. The revision 5 retirement remains
  available. Restoration requires continuing model/entity meaning.
- Correct spelling in retired revision 5 before restoration: after non-materiality
  review, the edit may retain revision 5. Its new exact occurrence does not erase
  the earlier occurrence. A substantive retired-model edit requires a new revision.
- Copy retired SYSFCA for an independently maintained alternative: allocate a new
  model ID, not a restoration under SYSFCA. Do not redirect old citations.
- Remove SYSFCA-publication from an active model: advance the model revision and
  reserve its ID. Remove or explicitly revise links that would otherwise target
  the absent entity. Earlier occurrences remain retrievable, but cannot satisfy
  a link in the new occurrence.
- Historical content is unavailable: report that fact, not a current model or
  alternative. Retirement is not permission to discard required retained content.

These cases demonstrate selected design rules, not implemented lifecycle operations.
