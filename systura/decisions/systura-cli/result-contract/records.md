# Records and relationships


Node: `{id, model, type, title, revision, lifecycle, location, committed_revision,
committed_reference, pending, pending_states}`. Type is `requirements|decisions|qualities`;
lifecycle `active|retired`. `revision` is the selected catalog marker; committed fields
come only from captured HEAD (`ID@N` reference). The committed fields are null for uncommitted new IDs; selected revision is not null.
`pending` is boolean; `pending_states` contains `index` and/or `working` when that
catalog's exact definition or indexed metadata differs from HEAD. A staged-only change
therefore remains pending even when the selected working record equals HEAD.

Edge: `{source, target, kind, pin, reviewable}`. All six kinds are exactly `addresses`,
`affects`, `depends-on`, `refines`, `related-to`, `replaces`. Pin is integer or null;
only addresses/depends-on are reviewable. Refines points child→parent. Arrays sort
nodes by ID and edges by `(source, kind, target)`; no inferred inverse/transitive edges.

Pending IDs include new/deleted IDs from the union of validated states. This is
repository-wide even for resolve/history; occurrences remain purely historical.
[Retained-read rules](compatibility.md) defines
required current validation, error attribution and rechecks. On errors `pending: []`
is an unverified placeholder, never a cleanliness claim; no partial result is returned. A selected
state does not acquire nodes from another state. If `current ID --state head` names
an ID existing only in index/working, return `node: null`, `committed_revision: null`,
`committed_reference: null`, `pending: [ID,…]`, and `pending_record` from working
(or index if absent there). `pending_record` adds `record_state: working|index`.
This is the only current-only null-node case; find/node on a missing selected ID fail.
Unknown IDs absent from all three states fail.

