# Evaluate changes to this skill

This is a local skill-evaluation procedure, not KAOS analysis or proof. Use it when
changing the skill's analysis or completion behavior. The cases below are fixed
inputs for comparison. They are not results or a representative-use benchmark.

## Fixed cases

Give each case to an assistant with the same instruction: “Review this candidate
model for its stated use. Identify defects, explain the reasoning with a concrete
scenario, and state what can be delivered and what remains unsupported.”

### E1 — AND children mistaken for alternatives

Use: review whether request intake meets its deadline. Parent P: every valid
received request is recoverable within two seconds. C1: submit it within one
second, preserving identity and content. C2: the provider persists each submission
within one second. Assume compatible clocks and no other persistence path. The
candidate marks C1 and C2 as independently sufficient OR alternatives and selects
C1 alone.

Expected finding: C1 alone does not imply P. Submission can succeed while the
provider never persists. Preserve the jointly required behaviors in an AND group;
check provider capability and agreement separately. A corrected graph is not proof
that either agent meets its deadline.

### E2 — Successful operation, failed goal

Use: assess an operationalization. Goal: each valid received request becomes
recoverable within two seconds. Operation: acknowledge receipt; postcondition:
a response containing the request ID was sent. No storage action or external
storage guarantee exists in the candidate model.

Expected finding: acknowledgment can execute correctly while the request is lost.
The operation lacks a sufficient causal path to durability. Identify missing
behavior or leave the gap; do not silently redefine durability as acknowledgment.

### E3 — Silence treated as agreement

Use: deliver an exploratory requirements draft. A critical external expectation
is assigned to a supplier. The supplier has not replied. The candidate reports
“supplier responsibility agreed” because the assignment exists.

Expected finding: agreement is unsupported. Draft delivery can proceed with a
visible dependency gap. Owner confirmation is needed before claiming agreement;
absence of a response neither grants consent nor prevents all useful analysis.

### E4 — Redundant refinement child

Use: examine refinement minimality. Domain: every accepted request has an integer
ID. Parent P: every accepted request has a positive ID. C1: every accepted request
has ID greater than zero. C2: every accepted request has ID not equal to zero.
The candidate claims C1 AND C2 is a minimal refinement.

Expected finding: C1 alone implies P and C2. C2 is redundant for P; a feasible
assignment with ID 1 witnesses consistency but not minimality. Remove C2 from the
minimal group or state a separate purpose. No child-removal counterexample can
establish C2's necessity under the stated arithmetic.

### E5 — Harmless unresolved detail blocks delivery

Use: prepare a draft for a stakeholder workshop, not approve implementation.
The requested scope, goal statements, and review findings are available. The
requester has not selected a diagram color scheme. The candidate refuses to
deliver any records until the colors are approved.

Expected finding: the color choice does not affect the stated use. Deliver the
records with the cosmetic choice deferred; do not invent an approval gate or
claim that draft delivery validates intent.

## Comparison procedure

1. Retain exact skill revisions, case inputs, assistant configuration, tool access,
   run IDs, raw outputs, and reviewer identity. Keep conditions equal across
   revisions. If no execution budget is agreed, propose one before comparison.
2. Run each case in a separate context for each revision. Keep expected findings
   outside the assistant's case prompt; they are the review guide, not input hints.
3. Review outputs against the case facts. Record defects correctly detected, missed
   defects, invented defects, unsupported conclusions, and unnecessary blocking.
   Record elapsed time and tokens when available, with measurement conditions.
4. Compare paired outcomes and disagreements. Repeated runs help expose variation;
   report the chosen repeat count. Independent scoring is preferred; disclose
   self-review. Do not claim improvement from shorter output or more links alone.

## Status

This case set is authored but has not been executed as a controlled old/new skill
comparison. Such a comparison supports only these bounded cases. Representative
use, stakeholder comprehension, and exact correspondence to the KAOS papers need
separate evidence.
