# Records and example

These Markdown records are practical conventions, not official QAW forms. Use
stable IDs and links. Omit empty tables, but retain material unknowns.

## Scope and drivers

- System-of-interest, boundary, exclusions, and life cycle stage:
- Analysis question and mode: facilitated QAW / AI preparation / architecture work
- Current behavior versus required behavior:
- Participants, roles, missing perspectives, and decision owners:
- Sources, constraints, assumptions, and evidence limits:
- Workshop adaptations and decision rules:

| ID | Business or mission driver | Source / owner | Status |
| --- | --- | --- | --- |
| D1 | Outcome, constraint, or quality concern | Document or participant | Proposed / confirmed / disputed |

## Scenario record

- ID and title:
- Driver IDs and quality concerns:
- Contributor or source; requirement decision owner:
- Source of stimulus:
- Stimulus:
- Environment (scenario conditions):
- Artifact (affected entity or work product):
- Response:
- Response measure, units, bounds, and measurement conditions:
- Business rationale:
- Assumptions and dependencies:
- Unresolved questions and owners:
- Requirement status: draft / accepted / disputed
- Requirements verification / validation: object, reference, evidence, reviewers, gaps
- System verification / intended-use validation: separate evidence and limits

## Consolidation and priorities

| Original IDs | Retained ID | Reason for merge | Contributor agreement |
| --- | --- | --- | --- |
| S1, S4 | S1 | Same conditions and required outcome | Actual agreement or proposed merge |

Record voting participants, rule, allocation, rounds, and tie handling. Do not
populate vote counts for AI-only preparation.

| Scenario | Votes / rank | Importance and rationale | Technical difficulty and rationale | Obligations / dissent |
| --- | --- | --- | --- | --- |
| S1 | Actual result or proposed rank | Stakeholder view | Engineering view or unknown | Mandatory constraints and unresolved views |

## Architecture and checks

| Decision ID / option | Scenario IDs | Tactic and causal mechanism | Assumptions | Other effects / costs | Status / owner |
| --- | --- | --- | --- | --- | --- |
| A1 / candidate | S1, S2 | How the response changes | Required conditions | Effects on other scenarios | Proposed, selected, or rejected; rationale |

| Risk ID | Scenario / decision | Risk, sensitivity, or trade-off | Evidence / uncertainty | Next check / owner |
| --- | --- | --- | --- | --- |
| R1 | S1 / A1 | Specific affected response and mechanism | Observed or hypothesized | Evidence needed |

| Check ID | Object / scenario version | Method and configuration | Reference / acceptance rule | Owner | Evidence / result / limits |
| --- | --- | --- | --- | --- | --- |
| V1 | S1 / A1 | Workload or change case, tools, environment | Metric, bound, aggregation | Responsible role | Planned or actual result |

## Example: order-status query latency

This example is invented. Its targets, priorities, and system properties are
illustrative proposals, not accepted requirements or measured results.

**Scope:** An order-status service and its backing store. The response is measured
at the service boundary; client network latency is excluded. **D1:** Customers
need prompt status information during peak order periods. **S1:** Peak-load query
response, proposed for review by the product and operations owners.

| Part | Concrete value |
| --- | --- |
| Source of stimulus | Authenticated customer clients |
| Stimulus | Submit read-only order-status queries at 200 requests per second |
| Environment | Steady normal operation; 1 million orders; two service instances, each with 2 vCPU and 4 GiB RAM; backing-store configuration and query mix must be fixed in the test protocol |
| Artifact | Order-status API, including its backing-store calls |
| Response | Return the correct status or a recorded error; do not silently drop requests |
| Response measure | In each of three 30-minute runs after a 5-minute warm-up, successful-response p95 latency is at most 250 ms from service ingress to response completion; at least 99.9% of all requests succeed; timeouts and dropped requests count as failures |

S1 remains a draft: query mix, backing-store limits, correctness oracle, and
timeout settings need agreement. The percentile excludes failed requests, so the
success-rate criterion is necessary. Report both; do not hide failures by reporting
only fast successful responses.

**Candidate A1:** Cache order status to reduce backing-store calls. Its benefit
depends on reuse and cache behavior; no benefit has been measured.

**Related S2, not yet refined:** Status readers should see committed changes within
2 seconds. This is a proposed freshness target. Refine it separately before
accepting A1. Cache lifetime is a candidate trade-off point between query performance
and freshness; cache-hit ratio is a candidate performance sensitivity point.

**R1:** A cache could pass S1 with stale responses but violate S2. Cache misses or
invalidation work could also remove the expected latency benefit.

**V1, planned:** Compare the current design and A1 with a fixed query mix, concurrent
status updates, and identical resources. Record latency distributions, success
rates, freshness, and resource use. Include cold-cache behavior as a separate
scenario rather than claiming that a warmed steady-state test covers it.

No votes, stakeholder review, or tests have occurred. The next decision is to
agree on workload and freshness requirements before selecting the cache design.
