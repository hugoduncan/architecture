# Task decisions

## Limit delivery to the protocol boundary and its maintained description

- Subject: task delivery scope.
- Alternatives: change protocol and all tool gates together; change the protocol
  boundary and documentation while preserving local behavior.
- Choice: preserve CLI, viewer, and workflow gates. Change protocol obligations and
  reconcile maintained descriptions of their authority only.
- Rationale: removing a protocol mandate does not require removing a useful tool
  policy. Behavior changes would need separate requirements and verification.
- Consequences: no new automatic-commit capability or approval UI is delivered.

## Use semantic scenarios and relevant structural checks

- Subject: verification scope.
- Alternatives: broad product regression; focused rule audit, scenario review, and
  relevant documentation/catalog checks.
- Choice: focused verification for a protocol/documentation change.
- Rationale: the risk is loss of semantic safeguards or an unclear policy boundary,
  not a changed runtime implementation.
- Consequences: document both allowed workflows and rejected shortcuts. Do not claim
  runtime behavior changes or measured complexity savings.
