# Source declarations and retained reads

## Optional grouping declarations

The directory is authoritative. A definition need not declare its grouping in its
body. Subject is not a grouping declaration. Apply the following recognition rule
to current, archived, and retained definitions; do not infer declarations from prose.
This specifies the optional field convention, not a new required field or a general
Markdown-field validator.

Recognized labels are exactly `Entity` (legacy) and `Model` (preferred), with these
forms outside fenced code, indented code, and block quotes:

- An unindented ATX heading `## Entity` or `## Model` (levels 2–6 also accepted).
  The heading contains only the label, with optional trailing spaces. Its value
  is the single nonblank line before the next heading of any level or end of file.
  Blank lines are allowed around the value; additional nonblank lines make this
  declaration malformed, not ordinary prose.
- An unindented labelled line `Entity: value` or `Model: value`. Also accept
  `**Entity:** value`, `**Model:** value`, `**Entity**: value`, and `**Model**: value`.
  These labelled lines may have a single `- ` list prefix. The entire remainder
  of the line is the value; there is no continuation or trailing-comment syntax.

Trim surrounding spaces/tabs from the value; allow one pair of backticks around
it. Then compare the complete value, case-sensitively, with the directory component.
Do not case-fold, slugify, resolve links, expand prefixes, or interpret a path as
an alias. Empty, `Unknown`, multi-value, or malformed recognized declarations fail
with `invalid-catalog` and definition/line context. Unsupported Markdown variants
are not alternative grouping syntax; current guidance must use the forms above.

Check every recognized declaration. Repeated matching declarations are valid.
Both labels may occur in source documents, but each must match the path: neither
wins. A mismatch fails even if another declaration matches. The index's second
column must independently match that same path under existing catalog rules.

Ordinary prose containing entity/model, Subject text, headings such as `## Entity
behavior`, inline mentions, fenced examples, indented examples, and block quotations
are not declarations. A standalone recognized field is an explicit grouping claim;
put discussion of an actual entity under Subject or another descriptive heading.
Do not search all occurrences of “entity” as a substitute for field recognition.

## Required source cases

Use a compact table-driven fixture for both labels and each recognized form:
absent field; matching path; repeated matching fields; both labels matching;
one mismatching label; both labels equal to each other but not the path; empty or
multiline heading value; case mismatch; index/path mismatch independent of content.
Include backtick values, Subject prose, longer headings, fenced/indented examples,
and quotes that must not be treated as declarations. Reuse representative cases
in current, archived, retained, and reindex/init preparation paths so no loader
silently bypasses the source rule.

## Historical projection and limits

Read the original retained definition and four-column index at each commit.
Return original UTF-8 content without label substitution or newline normalization.
Structured occurrence metadata uses `model` under `systura/2`; its value, location,
title, type, and lifecycle are historical, not copied from today's record.
Preserve revisions, outgoing edges/pins, `exact_available`, and every commit of
provenance. Group occurrences only when exact bytes, indexed metadata, and outgoing
edges match. A committed Entity-to-Model wording edit can therefore produce two
exact occurrences of the same material revision. `ID@N` must not pick one arbitrarily.

Verify a legacy-labelled retained source, a current Model-labelled source, an
archived record, and multiple exact states at one revision. Compare content with
Git blobs and provenance with the selected commits. Exercise history and resolve,
with and without content, and CLI exact-commit selection. The viewer still offers
its existing six reads; do not add an exact-commit service route.

Preserve `systura_history.py` and `systura_capture.py` support boundaries:

- Retained roots are HEAD and refs except replacement refs, with all reachable
  parents. Ignore replacement interpretation; do not use reflogs or unreachable
  objects as fallback. Reject shallow/grafted or unavailable relevant history.
- Absent/empty/unnumbered/numbered catalog classification and catalog-level adoption
  lineage stay unchanged. Only numbered states contribute numbered occurrences;
  valid pre-numbering commits are reported separately. Do not assign old revisions
  or parse unnumbered relationship prose as today's pinned grammar.
- Malformed/partial catalogs and post-adoption disappearance or loss of numbering
  remain errors. Declaration validation does not excuse other catalog defects.
- Resolve/history still validate HEAD, index, and working pending context and
  recheck captured inputs. Valid old content does not bypass malformed current
  input. Attribute current failures to that state and retained failures to the
  retained commit. No partial occurrence payload or invented empty success.
- Preserve distinct unknown-ID, unavailable-revision/history, exact-mismatch,
  known-conflict, and capture-race failures. Exact selection requires a retained
  full commit ID containing the requested ID/revision. Never substitute HEAD,
  old CLI JSON, assessment events, or another occurrence.

These are preservation checks, not a new historical import mechanism. Existing
history/adoption/capture tests supply regression coverage; add only the label and
projection cases needed by this migration.
