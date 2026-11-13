# Frames, specifications, and concerns

Part of the [draft requirements](../requirements.md); domain and phenomenon IDs
come from [context](context.md). Specifications below describe M1 interfaces,
not classes or deployment units. Each argument is conditional and informal:
**domain properties + specification ⇒ world requirement** remains an obligation.

## Subproblems and candidate specifications

### SP1 · Faithful inspection — Information Display

**Requirements:** R1, R2, R8. **Roles:** D2 is the information domain, D4 the display,
D3 the rendering intermediary, M1 the information-display machine. P2 supplies
records; P4 requests presentation; P5 is the world result. D6 is not the sensed
information domain: this machine displays assertions about it.

**S-SP1:** For accepted P2, issue P4 preserving occurrence identity, full labels,
explicit type, ordering, and link direction/meaning/condition. Make session and
record evidence fields available; mark absent evidence/ownership as unrecorded.
Expose hypothetical-example and nonpersistence notices. Never synthesize approval,
causation, or service boundaries from layout.

**Argument:** A1/A2 allow faithful P4 to establish correspondence between D2 and
D4. A3 limits correspondence to authored records, not business truth.
**Counterexample C1:** an author marks a false policy “observed”; faithful display
meets S-SP1 but a reviewer believes it is verified fact. R2's provenance requirement
can hold while the broader learning goal fails. A facilitator must decide whether
source qualification or additional warnings are needed; interview domain reviewers.

### SP2 · Reviewer-directed navigation — Commanded Behaviour

**Requirement:** R3. **Roles:** D1 is operator, D4 the controlled presentation,
D3 the input/rendering environment, M1 the controller; P1/P4/P5 form the interface.
This is a presentation-control projection, not control of the business process.

**S-SP2:** For delivered selection, query/type-filter, zoom, and reset commands,
issue corresponding presentation changes. Identify selection and match counts;
keep nonmatches distinguishable; provide keyboard-operable controls, textual types,
and access to full details. Do not alter P2 assertions.

**Argument:** A1 plus accessible controls should produce the requested P5 without
changing D2. **C2:** correct detail instructions coexist with clipped text, hidden
focus, or unusable assistive-technology navigation. S-SP2's output alone does not
establish R3. Product/accessibility reviewers must agree browser/device coverage
and conduct keyboard, screen-reader, small-screen, and dense-board trials.

**Mismatch:** Simple Workpieces does not fit board navigation: P1 changes a view,
not D2. It does fit the separate approval record in [SP5](approval.md), without
permitting board editing.

### SP3 · Complete handoff — Transformation

**Requirement:** R5. **Roles:** D2 is lexical input, D5 lexical output, M1 the
transformation machine; D1 authorizes through P1 and D3 realizes P6/P7.

**S-SP3:** On export, issue P6 containing all accepted P2 values, including custom
fields, independent of filters. Preserve parsed JSON values; formatting is irrelevant.

**Argument:** A2/A4 plus S-SP3 establish the D2–D5 equality relation on successful
completion. **C3:** a blocked download leaves no D5 although M1 issued correct P6.
This satisfies S-SP3 but not an unconditional “file saved” promise. Keep R5
conditional; the product owner must decide whether observable completion or
re-import verification is needed. Test cancelled/denied downloads and round trips.

### SP4 · Admission and containment — Required Behaviour candidate

**Requirements:** R4, R6, R7; R8 supplies lifecycle notices. **Roles:** D4/D3 are
controlled presentation/environment projections, D2 untrusted input, M1 admission
and containment machine. P1–P4 and P6 are relevant. Fit is partial: M1 controls its
own outputs, not all browser/network behavior. Privacy is a cross-cutting obligation,
not forced into a complete basic-frame match.

**S-SP4:** Check file size, parseability, version, schema, IDs, and references before
issuing replacement P4. On rejection/read error, issue diagnostics without replacing
the accepted presentation. Ignore superseded read results. Emit imported strings as
text, not executable markup or resource requests; initiate no board transmission.
Use locally available resources for normal operation.

**Argument:** A1/A5 and constrained outputs support R4/R6/R7 within M1's influence.
**C4:** a valid record triggers rendering failure after admission, or the browser
crashes; validation alone does not preserve the old presentation. Product and
maintainer must agree recovery scope; propose renderer-failure injection.
Compromised extensions can transmit data despite S-SP4 and are explicitly outside R6.

## Composition obligations

| ID | Shared domains / subproblems | Required coordination and evidence gap |
| --- | --- | --- |
| CO1 | D2/D4, SP1/SP2/SP4 | Selected IDs, details, links, counts, and diagnostics must refer to one accepted snapshot. Test valid→invalid import and overlapping reads, including example selection; latest-request ordering must govern acceptance. |
| CO2 | D2/D5, SP2/SP3 | Filtering must not affect export completeness. Test export during filtering and pending import: payload is the accepted snapshot when the export command is handled. |
| CO3 | D3/D4, all | Startup distinguishes example from imported evidence; replacement resets stale selections. Closure ends the view without promising persistence. Download completion remains separate from request issuance. |
| CO4 | D4, SP1/SP2 | Filtered relationships may disappear visually, but full recorded relationships/conditions remain inspectable. Test alternative, parallel, repeated, delayed, and rejected-event stories without inferred causality. |

## Checks and open decisions

AI review checked source/domain traceability, controller distinctions, frame fit,
and normal/failure traces; this is requirements/model review, not formal proof or
stakeholder validation. [Recorded checks](../../../munera/open/001-event-storming-viewer/implementation.md)
support selected current behaviors only. No tests were run for this analysis;
C1–C4 and CO1–CO4 are not discharged by that record.

Proposed owners: facilitator/domain expert for C1/CO4; product/accessibility
reviewer for C2; product owner and maintainer for C3/C4/CO1–CO3. No owner has accepted
these assignments. Capacity and response targets also need representative workshop
measurements rather than invented thresholds.

**Scope decision:** S5 confirms inspection plus approval, excluding board editing.
[SP5 and CO5–CO7](approval.md) add approval-record mutation and composition
obligations. S6 confirms authoritative approval without authentication or identity
verification. Remaining decisions concern scope/meaning, withdrawal, and conflicts;
identity checks are not prerequisites for authoritative effect.
