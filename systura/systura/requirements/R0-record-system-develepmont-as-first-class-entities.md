# R0 Record System Develepmont as First Class Entities

## Subject

Systura's representation of system development requirements, qualities, and decisions.

## Required outcome or constraint

Record requirements, qualities, and decisions as individually identified
propositions with definitions and index entries.

## Rationale/source

Reify the system development process to support consistent architecture and
design across LLM sessions. Persistence supports this goal but does not itself
prove cross-session consistency.

## Satisfaction criterion

- Given a recorded requirement, quality, or decision, its definition identifies
  its ID, entity of interest, and title and contains the mandatory fields for
  its type. Unresolved values explicitly identify the open question.
- Given a fresh session with access to the repository but no previous conversation,
  the reader can retrieve the recorded proposition through its index and read
  its recorded content without relying on the previous conversation.

These cases check explicit, retrievable records, not whether every development
concern has been captured or whether later decisions are consistent with them.
