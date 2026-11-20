# Invalid, incomplete, and unsupported cases

These examples describe expected judgments, not executed conformance tests.

| Input or event | Required treatment |
| --- | --- |
| SYSFCA link to SYSKAOS-publication | Reject cross-model target even if it exists |
| SYSFCA-missing with no local definition | Reject; prefix agreement is not membership |
| Two unrelated models claim SYSFCA | Identity collision; no path-order selection |
| Conflicting material meanings claim SYSFCA@2 | Allocation error; later revisions cannot erase conflict |
| Model ID sysfca or local ID render_view | Reject invalid token; no silent lowercase/normalization |
| Model directory archived | Reject reserved container name |
| Catalog path with dot-dot, backslash, or symlink parent | Reject rather than normalize |
| Entity revision marker | Reject independent entity revision |
| Missing required Boundary section | Structural defect |
| Unknown-only Definition | Inadequate substantive definition; no semantic success |
| Optional labels absent | Not an error when content is otherwise adequate |
| Uses row with only three TSV fields | Invalid; empty fourth field is still required |
| Part of key declared only under Kind labels | Invalid typed resolution |
| Repeated same-category vocabulary key | Duplicate; same spelling across categories is allowed |
| Unknown relationship corresponds-to | Error; no mapping to uses or uninterpreted indexing |
| Calls duplicated with different conditions | Duplicate identity; combine conditions in one assertion |
| Part of self-link/cycle within one key | Reject; distinct keys are not one combined decomposition |
| Recursive Calls | Not automatically invalid; no blanket DAG rule |
| Working definitions with committed indexes | Incoherent state; no valid discovery result |
| Stale index during read | Error; no automatic rebuild |
| Missing formerly indexed model during reindex | Report, do not silently drop |
| Missing formerly indexed entity | Require reviewed membership removal or located move |
| Unsupported affected navigation during move | Reject unsafe guessing; report scope/consumer limits |
| Interrupted partial move | Incomplete result, not successful maintenance |

A name/path correction can be non-material only after review. A wrong-target repair
or adding an omitted member changes assertions even when called a correction.
Resolving substantive Unknown content or narrowing an ambiguous contract is material.
A required but absent materiality judgment leaves change validation incomplete.

A structural-only check does not prove retention, semantic suitability, or approval.
Report checks performed/not performed and each category's outcome. A semantic reviewer
can reject the interpretation even when headings and endpoints are structurally valid.
Evidence for another occurrence does not establish review of the requested change.

Missing expressive power belongs in explicit prose outside Relationships, not an
invented edge or generic escape token. An optional unknown retention mechanism can
remain useful when identity is clear; an uninterpretable boundary cannot be hidden
by a complete-looking catalog.
