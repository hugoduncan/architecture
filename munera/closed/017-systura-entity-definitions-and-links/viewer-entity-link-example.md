# Viewer entity and link design example

This example applies [design.md](design.md) to viewer source inspected on
2026-11-18. It is a selective candidate model, not a complete inventory or an
approved schema. Names are example references, not allocated IDs. Relationships
follow [choices 12–14](project-decisions/relationship-vocabulary.md).

## Selected entities

| Entity | Description and boundary | Reason for independent identity |
| --- | --- | --- |
| Systura viewer | Application for local browser inspection of a model | Establishes the application boundary |
| Browser application | Component combining interaction state, read scheduling, and presentation | Consumes service reads and presents their results |
| Local HTTP service | Component serving packaged assets and fixed read routes | Supplies the browser-facing boundary |
| CLI read adapter | Abstraction combining repository configuration, fixed read translation, process execution access, and result checks | Connects the service to the public CLI boundary |
| Read orchestration | Abstraction combining a read queue, regional state, scheduling, and change notification | Coordinates independent reads through a supplied transport |
| Network transport | Abstraction combining Fetch configuration, request construction, read operations, and response checks | Supplies a transport contract to orchestration |
| Viewer read API | Contract defining six GET operations, request parameters, and JSON responses | Shared reference for browser and service independently of either implementation |
| CLI read interface | Contract defining public arguments, stdout JSON, and exit status | Shared reference across the viewer/CLI application boundary |
| Transport contract | Contract for asynchronous readRequest requests, results, and failures | Separates orchestration from the particular transport provider |
| Systura CLI | Application executing model reads outside the viewer boundary | Identifies the external application used by the adapter |

CLI read adapter corresponds to the responsibilities expressed by `ReadAdapter`
in `systura_viewer_process`. Read orchestration spans `ReadDriver` and the queue,
change-planning, and region helpers. Network transport spans `ReadTransport` and
request-path construction in `reads.mjs`. These locators do not establish a
one-class/one-entity rule. Data and operations remain together in each description.

Contract descriptions may include data shapes and behavior. They are not a
mutually exclusive category from types. They have separate identity here because
multiple participants need independent references to the same contract, not
because interaction must be separated from data.

## Candidate links

All Part of links explicitly use `logical-structure`: composition by responsibility
within the named application/library. Each row is an outgoing assertion owned by
its source record, not a separate authoritative edge record. This notation is
illustrative; selected identity and scope rules are in
[choices 15–17](project-decisions/link-structure-and-identity.md).


```text
Browser application — Part of {decomposition: logical-structure} → Systura viewer
Local HTTP service — Part of {decomposition: logical-structure} → Systura viewer
CLI read adapter — Part of {decomposition: logical-structure} → Systura viewer
Read orchestration — Part of {decomposition: logical-structure} → Browser application
Network transport — Part of {decomposition: logical-structure} → Browser application
Local HTTP service — Provides → Viewer read API
Browser application — Uses → Viewer read API
Systura CLI — Provides → CLI read interface
CLI read adapter — Uses → CLI read interface
Read orchestration — Uses → Transport contract
Network transport — Provides → Transport contract
Network transport — Uses → Viewer read API
```

`Part of` describes this logical decomposition, not filesystem containment or
shared lifecycle. `Uses` identifies the contract needed by the source. `Provides`
identifies the contract supplied by the source, not proof of complete conformance.
No inverse or transitive assertions are added. Relation meanings are selected;
entity selection and link serialization remain illustrative.

## Shared contract without requiring realisation

Add **Local fixture transport**, a hypothetical abstraction that combines a fixture
collection with request matching and the same result/failure contract. This is a
design example with no claimed code or realised counterpart, not an inspected
viewer implementation or a request to build one.

```text
Local fixture transport — Provides → Transport contract
```

Orchestration and the two providers can refer to Transport contract independently.
This justifies its separate identity. The contract includes data and behavior;
each provider also combines data and behavior. Do not split either provider into
state and operation entities or infer universal use of the default provider class.

## Details deliberately kept inside descriptions

The Viewer read API description specifies same-origin HTTP GET and JSON. The CLI
read interface specifies subprocess invocation and result/exit behavior. No
request, process, transport-object, or call-site instances are needed.

Read orchestration describes regional state and serialization. Separate reads
need not share a snapshot. Queue entries, region values, object fields, and
individual helper functions are not independently modeled without a separate need.
The inspected source has Python and JavaScript classes and modules, but those
constructs do not force additional entity records.

Systura CLI is external relative to the viewer application, not remote; both are
in the same checkout. Component use does not imply ownership or execution order.
No decision links, realisation tracking, or assertion-status model is introduced.

Sources: [HTTP service](../../../scripts/systura_viewer_http.py),
[adapter](../../../scripts/systura_viewer_process.py),
[driver](../../../viewer/driver.mjs), [transport](../../../viewer/reads.mjs),
[queue](../../../viewer/queue.mjs), [changes](../../../viewer/changes.mjs), and
[regions](../../../viewer/regions.mjs).
