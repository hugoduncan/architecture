# Requirements context and shared phenomena

Part of the [draft requirements](../requirements.md). IDs here are authoritative
within this analysis. Classifications are useful projections, not exhaustive
claims about domains. The local skill summarizes Jackson; his full text was not
consulted for this analysis. See its [source limits](../../../skills/problem-frames/sources.md).

## Machine and world domains

| ID | Domain | Properties; given/designed | Basis and limits |
| --- | --- | --- | --- |
| M1 | Viewer software | Machine under development; designed | Inspection plus approval confirmed in S5; no board editing |
| D1 | Author/reviewer | Biddable; given | Chooses files and review actions; may misunderstand, omit evidence, or decline saving. One person can occupy both roles. |
| D2 | Board record | Lexical; designed format, externally supplied contents | S2 semantics and S4 schema; assertions are not guaranteed true. Includes the bundled example as an alternative input. |
| D3 | Browser and local file/download environment | Causal; given | File reads, input events, rendering, and downloads follow platform behavior but can fail or be denied. Not assumed perfectly reliable. |
| D4 | Review presentation | Designed content on a given display/accessibility surface; causal and lexical projections | Visible/accessible state reflects browser rendering, not merely M1's output instructions. |
| D5 | Saved board artifact | Lexical; designed output | Exists only if the browser/user completes saving. Location and retention are outside M1 control. |
| D6 | Represented business world and stakeholder knowledge | Given; causal business-process and biddable human projections | S2; business truth, consensus, and missing perspectives are not directly observed by M1. |

D4 is separate from D3 to distinguish presentation instructions from the actual
world-facing result. D2 is a designed domain outside the machine, not an internal
data structure. D1 can report D6 through D2; this is evidence, not guaranteed
observation of business reality.

## Shared phenomena

| ID | Phenomenon and meaning | Controller | Participants / observers | Limits |
| --- | --- | --- | --- | --- |
| P1 | Select file/example, select note, filter, navigate, zoom, export | D1 | D3 conveys events to M1 | User intent and input delivery are distinct; M1 observes delivered events only |
| P2 | Encoded board values, identities, assertions, provenance, review text | D2 fixes values in a selected snapshot; D1 authored them | D3 supplies values to M1 | File validity does not imply accuracy or approval |
| P3 | Read results/errors, browser availability, download acceptance/completion, externally observable network effects | D3 | M1 observes read results, not necessarily completed saving; D1 observes prompts/results | Completion and network effects may be private to the environment from M1's perspective |
| P4 | Presentation update instructions, diagnostic text, focus requests | M1 | D3 receives them | Instructions alone do not establish P5 accessibility or legibility |
| P5 | Visible/accessibility-tree board, details, counts, diagnostic and focus state | D4, mediated by D3 | D1 observes; M1 can inspect some DOM state, not human comprehension | Clipping, screen size, assistive technology, or browser failure can alter the experience |
| P6 | Export payload and download request | M1 | D3 receives; D1 may authorize | Not an acknowledgment of saved output |
| P7 | Completed artifact's stored contents | D3 creates D5 subject to D1 permission | D1 and later file consumers | M1 normally cannot inspect the newly saved file without a later user selection |
| P8 | Actual business events, policy meaning, expert agreement, unresolved disagreement | D6 | D1 may know/report them; private to M1 | No direct sensor or authoritative business integration exists |

Context connections are M1–D3 via P1–P4/P6, D3–D4 via P4/P5, D3–D2
via P2, D3–D5 via P6/P7, and D1–D4 via P5. D1 supplies D2 with reports
about D6/P8. These are interface relationships, not PF requirement links.

## Domain facts and assumptions

| ID | Property | Status / evidence | Consequence |
| --- | --- | --- | --- |
| A1 | A compatible, responsive browser delivers selected file bytes and input events, and renders supported controls according to their semantics. | Assumption; S4 records limited Chrome checks, not universal assurance | Needed to derive D4 outcomes from P4; browser crashes are outside current recovery scope |
| A2 | D2 is a stable snapshot whose declared IDs and link meanings are the intended authored symbols. | Lexical modeling assumption; authors must confirm interpretation | Structural validation checks references, not business truth or coherent current/proposed content |
| A3 | M1 cannot directly observe D6/P8; author reports may be incomplete or wrong. | Supported boundary fact from S2/S4; no integration is present | Fidelity requirements refer to recorded assertions, not certified business facts |
| A4 | If a download is permitted and completes normally, D3 preserves the supplied bytes in D5. | Platform assumption, partially exercised by existing export tests | R5 is conditional; no requirement guarantees user consent, disk availability, or retention |
| A5 | Required viewer assets remain locally available and browser execution is permitted. | Operating assumption from S3/S4 | R7 excludes missing assets and disabled execution; startup diagnostics for these cases need separate agreement |

No response-time target, maximum acceptable graph density, or supported
browser/assistive-technology matrix has been approved. S4's 2 MiB, 300-note,
600-link, 30-column, and 12-lane bounds are current interface limits, not validated
workshop capacity requirements. Do not convert those choices into stakeholder
needs without review.

## Approval extension

[Approval analysis](approval.md) defines D7 (review record), P9–P11 (review
commands, record values, and reported identity/authority), and A6 (identity
assurance limits). S6 makes approval authoritative without identity checks.
D1 includes an approver role. M1 may change D7 through explicit
review commands but must not change D2. D3 still mediates saving; D4 distinguishes
authoritative approval from verified identity, domain truth, or completed storage.
