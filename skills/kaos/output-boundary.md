# Independent analysis and later model reconciliation

This is a local output and workflow policy, not a KAOS methodological rule.

## Analysis pass

Produce a self-contained KAOS description with its own local IDs, statements,
refinement groups, domain model, agents, operations, obstacles, conflicts, evidence,
and open questions. The reader must not need an external authoritative model to
supply missing goal meanings, acceptance conditions, or analysis arguments.

An existing authoritative model can be a source. Record its inspected state and
restate the relevant meaning inside the description. Independence does not mean
ignoring sources or denying the authority of the governing model. It means the
analysis is a complete, separately reviewable work product, not a partial rendering
or a collection of supplements to that model.

Use ordinary KAOS records, not a storage protocol's proposition types as the output
schema. External IDs can appear in source citations or later comparison records;
they must not replace local definitions. Preserve disagreements and new findings
instead of editing the authoritative model to make the analysis agree with it.

When used as an architectural description view, state its stakeholders, concerns,
boundary, and conventions. A goal-oriented view addresses purpose, responsibility,
behavior, and risks; it is not automatically a complete architecture description
or an ISO-conforming view merely because it contains tables.

Deliver findings with local IDs, supporting arguments, uncertainties, and candidate
changes. Stop the analysis pass there. Do not automatically create, revise, retire,
or approve authoritative propositions. A request to analyze is not a request to
synchronize the governing model or alter implementation.

## Reconciliation pass

Only in a separately requested pass:

1. Identify the exact analysis state and current authoritative model state.
2. Compare meanings, not just names or IDs. Classify each finding as agreement,
   gap, conflict, proposed change, or no action. Do not assume one-to-one mapping.
3. Record candidate targets, evidence, alternatives, and a proposed disposition.
   Keep rejected and deferred findings visible with their reasons.
4. Obtain the applicable decision or authorization. Apply only selected changes
   using the governing model's version, replacement, and review rules.
5. Record the outcome and trace to the analysis. Do not rewrite the analysis to
   imply that it originally expressed the accepted model or that every proposal
   was adopted.

Keep cross-model comparison records outside the independent description so that
neither requires the other to supply missing meaning. Reading a description, passing
its structural checks, or committing its files does not adopt its recommendations.

## This repository

Systura remains the authoritative development model. Store independent KAOS views
under the appropriate Ramora subject, separate from Systura definitions and their
indexes. A later reconciliation may evaluate and inform Systura updates. Systura
need not represent every KAOS construct; the description is not an extension of
its schema or a source of silently inherited obligations.

## Independence check

Read the delivered description with the authoritative model unavailable. Can the
reader understand each claim, trace the analysis, identify evidence limits, and
review its conclusions? Source citations can refer outward; required definitions
and arguments must not. Verify that the analysis pass changed no authoritative
propositions and made no claim that recommendations were adopted.
