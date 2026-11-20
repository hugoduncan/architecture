# Selected lifecycle

EM-D7 selects retirement and restoration at whole-model scope. Each transition
preserves continuing IDs, advances the model revision, and is recorded in Git.
Record retirement and restoration in separate commits, even if restored text is
unchanged. Active means only not retired, not approved, correct, or preferred.

Keep retired models discoverable and editable under the same materiality rules.
Retained Git occurrences preserve exact earlier content. Restore the same IDs only
when their meaning continues. An independent alternative needs a new model ID;
creating it does not automatically retire the original or redirect citations.
Model transitions do not change other models or Decisions records that cite them.

Entities have no separate retirement lifecycle initially. Removing an entity is a
material membership change; reserve its ID and retain earlier occurrences. Links
in the resulting model must resolve there, not fall back to historical targets.
EM-D11 selects storage paths and location-based lifecycle state. EM-D13–EM-D16 select record and token grammar.

## Verification

2026-11-19: The user adopted the lifecycle rules. Added EM-D7 at revision 1 and
updated task design, examples, decisions, steps, and orientation. Navigation-only
updates to EM-D4–EM-D6 retain revision 1; their selected choices and pins do not
change. Split long task documents for selective reading.

Catalog validation and the regenerated relationship-index check pass: 166 records,
419 edges, and 131 incomplete pins. EM-D7 adds one unassessed Addresses link to
EM-R3. No reviewed pin is invented. Lifecycle examples cover independent consumers,
separate retirement/restoration occurrences, retired-model edits, alternative IDs,
entity removal, and unavailable history. These are design checks, not implemented
operations or complete requirement satisfaction. Changes remain uncommitted.
