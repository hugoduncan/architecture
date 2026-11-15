# VIEW-R13 Keep Local Repository Operations Safe

Revision: 2

## Subject

Safe local operation on the developer's working repository.

## Required outcome or constraint

Run with the developer's existing operating-system and repository permissions.
Do not add viewer-managed users, login, roles, or repository access grants. Remote
access and shared multi-user service operation are outside this product scope.

Treat model text, links, and imported data as untrusted content, not executable UI
instructions. Do not execute embedded code or arbitrary commands supplied by model
content. Enforce allowed operations, input validation, selected repository, and path
restrictions where writes execute, not only in visible controls. Display the
repository affected by each proposed write; do not let content select a different
write destination.

A snapshot-only view cannot update a repository. A local connection may expose the
supported write operations when the developer's existing permissions allow them;
report permission failures without claiming success. If a browser uses a local
write service, prevent unrelated websites from invoking its write operations.
This does not require a separate user or role system.

## Rationale/source

The user clarified that the viewer is a development tool used by a developer on
code they are working on. This refines VIEW-R1 through local execution safety,
not a separate authorization system. Capability presentation reflects actual
connection and filesystem limits rather than viewer-managed access policy.

## Satisfaction criterion

- A developer can inspect and update an eligible link in their local repository
  without viewer login, role assignment, or an access-grant step.
- Malicious text, script markup, and escaping paths cannot execute code or write
  outside the selected repository, including through direct write-service calls.
- Snapshot-only views cannot perform repository updates. A write prepared for one
  repository cannot be applied to another.
- Existing filesystem permission failures are reported without a success claim.
- If a local web service is used, a write request from an unrelated website is rejected.

These are proposed acceptance checks, not implementation or evaluation evidence.

## Relationships

- Refines: [VIEW-R1 — Explore and Review Systura Models](VIEW-R1-explore-and-review-systura-models.md)
