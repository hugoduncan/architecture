# Viewer JSON format · version 1

A board is a UTF-8 JSON object with `version`, `session`, `columns`, `lanes`,
`notes`, and `links`. All fields below are required unless marked optional.
Unknown fields are retained on export but are not interpreted by the viewer.

## Minimal example

Save as `board.json` and choose **Open JSON**:

```json
{
  "version": 1,
  "session": {
    "title": "Order submission",
    "question": "What happens when a customer submits an order?",
    "scope": "Hypothetical example; acceptance path only.",
    "format": "Process Modelling",
    "behavior": "current",
    "participants": "None. AI draft; customer and order owner perspectives missing.",
    "review": "Draft, unvalidated. Rejection and cancellation not yet explored."
  },
  "columns": [
    {"id": "submit", "label": "01 · Submission"},
    {"id": "accepted", "label": "02 · Accepted"}
  ],
  "lanes": [{"id": "main", "label": "Acceptance path"}],
  "notes": [
    {
      "id": "C1", "type": "command", "title": "Submit order",
      "column": "submit", "lane": "main", "status": "inferred",
      "description": "A request; rejection is still to explore.",
      "owner": "Customer (hypothesis)",
      "evidence": "Illustrative only; no implementation or stakeholder evidence."
    },
    {
      "id": "E1", "type": "event", "title": "Order submitted",
      "column": "accepted", "lane": "main", "status": "inferred"
    }
  ],
  "links": [
    {
      "id": "L1", "from": "C1", "to": "E1",
      "label": "produces", "condition": "Submission accepted"
    }
  ]
}
```

## Session

`title`, `question`, `scope`, `participants`, and `review` are nonempty text.
Record actual participant coverage and review limits, not presumed approval.
`format` is `Big Picture`, `Process Modelling`, or `Software Design`.
`behavior` is `current` or `proposed`. Use separate boards for separate behaviors.
Hypothetical current behavior must be explicitly identified in the scope/review.

## Columns and lanes

Each has an `id` and nonempty `label`. Array order determines layout. Columns
represent coarse timeline positions; lanes represent named flows or perspectives.
Neither determines causal relationships or architectural boundaries.

## Notes

Each note has:

| Field | Meaning |
| --- | --- |
| `id` | Unique occurrence ID, e.g. `E1` |
| `type` | One of the types below |
| `title` | Nonempty business-language label |
| `column`, `lane` | References to existing column and lane IDs |
| `status` | `observed`, `reported`, `inferred`, `proposed`, or `unknown` |
| `description` | Optional details, rule, invariant, question, or next action |
| `owner` | Optional responsible party; distinguish proposed from agreed ownership |
| `evidence` | Optional source references and evidence limits; displayed as plain text |

Types: `event`, `command`, `actor`, `policy`, `information`, `external`,
`aggregate`, `hotspot`. Their labels and colors follow the skill's
[working legend](../method.md). Aggregate notes are explicitly candidates.

Use past-tense event names and imperative command names. State policy triggers,
conditions, and requested actions. Missing evidence is not implicit validation.
Repeated occurrences need distinct IDs; an optional custom `eventType` field can
record a shared event identity, but the viewer does not interpret that field.
Within a cell, note array order determines vertical placement only.

## Links

Each link has a unique `id`, existing note IDs `from` and `to`, a nonempty `label`,
and an optional textual `condition`. Examples: `precedes`, `requests`, `produces`,
`reacts to`, `reads`, `crosses boundary`, `questions`. Labels are not a fixed enum.

Keep temporal and causal statements distinct. `precedes` means ordering, not
causation. Record branch conditions and alternatives explicitly. Self-links are
rejected; represent repeated occurrences with separate notes and connect them.
The detail panel displays complete labels and conditions in both directions.

## Validation limits

- File size: at most 2 MiB.
- Columns: 1–30; lanes: 1–12; notes: 0–300; links: 0–600.
- IDs: 1–64 ASCII letters, digits, underscores, or hyphens, starting with a letter
  or digit; unique within each collection, case-sensitive.
- Defined text fields: at most 4,000 characters each; required text is nonempty.
- References and enumerations are checked before replacing the current model.

Imported strings are rendered as text, never executable HTML. Source references
are deliberately not auto-linked. Validation checks shape and references, not
business correctness, source accuracy, or completeness of the workshop model.
