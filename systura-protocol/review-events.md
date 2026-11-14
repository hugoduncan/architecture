# Review event format and integrity

## Storage and fields

Store immutable UTF-8 JSON objects as regular files at
`systura/assessments/<event-id>.json`, outside proposition indexes and definitions.
Reject symlinks. Event IDs are unique within the assessment store, not proposition
IDs. Writers generate fresh UUIDs encoded as 32 lowercase hexadecimal characters;
readers require the event's string ID to match its filename stem.

New events use integer `schema: 2` with exactly these fields:

| Field | Value |
|---|---|
| `schema` | Integer 2 |
| `id` | Event ID string, matching filename stem |
| `relation` | `depends-on` or `addresses` |
| `source`, `target` | Objects with exactly string fields `ref` and `commit` |
| `outcome` | `valid`/`invalid` for depends-on; `appropriate`/`not-appropriate` for addresses |
| `note` | Nonblank explanation string |
| `created` | Informational timestamp string; writers use an ISO-8601 UTC timestamp |
| `supersedes` | Array of distinct predecessor event-ID strings; empty for an initial review |

`ref` is a compact proposition reference; `commit` is its resolved full Git commit
identity. Resolve each reference under the [version rules](versioning.md) and require
an exact match with its stored full commit. Do not use the full commit to bypass an
ambiguous or unavailable reference. Verify that the historical source definition
declared the event's relation to the target logical ID.

Schema 1 has exactly the same fields except `relation`, which is absent. Interpret
it as `depends-on`, accepting only valid/invalid outcomes. Preserve its bytes and
original object shape when reading. Do not migrate or rewrite it. Reject unsupported
schemas, extra/missing fields, wrong types, and relation/outcome mismatches.

## Streams and supersession

A stream is `(source logical ID, relation, target logical ID)`. Different versions
of those endpoints belong to the same stream. A predecessor must exist and belong
to exactly that stream. Reject duplicate predecessor IDs and cycles, including
self-supersession. Schema-2 dependency reviews may supersede schema-1 events in the
same stream; Addresses events cannot supersede dependency events.

A tip is an event not named in any event's `supersedes` list in that stream. Zero
tips means no assessment; one tip supplies the latest recorded judgment; multiple
tips are conflicting assessments. Timestamps never select a winner. A new explicit
review supersedes every observed tip in its own stream and retains all predecessors.
It does not clear other streams or infer judgments for removed relationships.

## Immutable retention

Inspect every ancestor of HEAD, including all merge parents. For each JSON event
path ever present there, require the same raw Git blob bytes at every occurrence,
at HEAD, and in the working store. Reject rewrites, deletions, merge-dropped events,
non-regular event files, and working-byte changes. Do not normalize newlines before
checking byte identity. Load and validate untracked events too, including ignored ones.

Retain earlier events even after supersession, endpoint retirement, relationship
removal, or replacement. Correct mistakes by appending events through
[assess](revision-tooling.md), not by modifying retained evidence.

An event is durable only when present in HEAD's retained evidence. New staged,
untracked, or ignored events remain pending. An event matching current endpoint
versions may be a working-tree review but must not be represented as durable support
until committed. Changes anywhere in the assessment store affect its durability flag.

This check covers retained HEAD ancestry and available referenced commits. It cannot
recover discarded ancestry or authenticate the author of a judgment.
