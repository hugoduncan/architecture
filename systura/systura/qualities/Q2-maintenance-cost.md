# Q2 Maintenance Cost

Revision: 1

## Subject

Maintaining Systura definitions, indexes, and repository references as recorded
propositions evolve.

## Characteristic

Effort and error burden of completing a proposition change while preserving
identity, reference integrity, and agreement between authored and derived records.
This is distinct from retrieval token usage and runtime generation performance.

## Assessment method

Freeze the starting repository revision, change instructions, expected final
state, operator (human or agent), and available tools before each assessment.
Record repository size, active/archived counts, and each target's incoming-link
count. For comparisons, use equivalent starting content, change workloads, and
operator/tool conditions; record any differences.

Exercise these scenarios separately from the frozen baseline:

- Correct a title without changing meaning, updating its index and incoming links.
- Resolve an Unknown value, retaining the logical ID and recording a new version.
- Retire a proposition without replacement, preserving references to its ID.
- Replace a material choice, explicitly reviewing which incoming references remain
  historical and which change to the new proposition.
- Restore a retired proposition, reviewing any active replacement or conflict.
- Amend a Systura rule in both the protocol and its independent development
  description, checking each for completeness and their agreement.

Include a target referenced from both active and archived definitions. Treat
fixtures as hypothetical, not as actual development history.

For each scenario record:

- Elapsed minutes from initial inspection through final verification; report
  interruptions and tool wait time separately.
- Distinct authored files edited, index rows edited, incoming references changed,
  and generated files changed, separating manual edits from generated output.
- Validation failures and repair iterations (each correction followed by a new
  verification attempt), plus remaining defects found in final review.

Verify the expected final content and status, unique IDs and index entries,
resolving repository references, intended relationship targets, and regenerated
index agreement. Structural checks alone do not establish semantic correctness:
review replacement applicability and the meaning of redirected references.
Report incomplete or incorrect runs as failures, not low-cost successes. Compare
cost only for equally correct outcomes; report each measure separately rather
than collapsing time, edits, and errors into an uncalibrated score.

## Preferred direction

Less effort, fewer coordinated edits, and fewer errors for equally correct changes.
Maintenance improvements must not silently sacrifice retrieval or historical meaning.

## Assessment evidence

Unknown: no maintenance assessment has been run. Select and record a revision,
fixtures, operator/tool conditions, and verification evidence for the first run.
No numeric target or achieved improvement is claimed.
