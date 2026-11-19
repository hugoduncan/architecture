# Envelope and diagnostics

Every non-help response has `format: "systura/2"`, `repository` (absolute root),
`head` (captured full SHA), `state` (`head|working|retained|recovery`), `scope`,
`effect` (`read|preview|write|recovery`), `pending` (sorted ID array), and `diagnostics`.
Before root/HEAD/state are established their values may be null on errors only.
Error: add `error: {code, message, detail}`; `detail` is an object, possibly empty.
No success payload on error. Error effect defaults to `read`; it is not a claim
that a failed write left no journal. On successful apply, scope is the base operation (pin, revision, init-marker, build,
change, retire, restore or reindex); previews use the same base scope. Scope otherwise
is command name except `graph: complete`,
`status: relationship-freshness`, and `check: relationship-index`.

Diagnostic: `{code, severity, message, id, source, kind, target, location, line,
commit}`; non-applicable values null; severity = `incomplete|error`. Locations are
root-relative paths and line numbers are 1-based. Malformed/unavailable basis errors
identify the affected edge here and in `error.detail`; invalid edges are not ordinary
status entries. Stable error codes include `usage`, `invalid-catalog`, `index-drift`,
`unknown-id`, `revision-unavailable`, `history-unavailable`, `exact-mismatch`,
`known-conflict`, `invalid-conflict`, `capture-race`, `stale-preview`,
`writer-busy`, `recovery-required`, `unsafe-recovery`, `missing-model`,
`prepared-revision-required`, `invalid-pin`, `invalid-revision`, `invalid-init`, `invalid-maintenance` (authoring/maintenance precondition
failures; `detail.reason` names the rule). Details carry specific reasons.
Missing review pins yield `incomplete-pin`, not errors. No `clean`/approval field.

