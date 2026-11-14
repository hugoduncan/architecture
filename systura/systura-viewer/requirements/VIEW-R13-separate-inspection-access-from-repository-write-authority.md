# VIEW-R13 Separate Inspection Access from Repository Write Authority

Revision: 1

## Subject

The boundary between model content, viewer controls, and write capabilities.

## Required outcome or constraint

Treat model text, links, and imported data as untrusted content, not executable UI
instructions. Do not execute embedded code or allow content links to bypass repository
and path restrictions. Display the repository affected by every proposed write.

Expose inspection and write capabilities separately. A snapshot-only or unauthorized
session may inspect available data but cannot imply or perform repository updates.
The write service must enforce authorization, allowed operations, selected repository,
and input validation independently of visible or disabled controls. Do not execute
arbitrary commands supplied by model content. No remote access or multi-user authority
is implied until an explicit deployment and authorization design is selected.

## Rationale/source

A viewer that can write needs an explicit capability boundary. This refines VIEW-R1 and applies the semantic-UI permission context without treating presentation as authorization.

## Satisfaction criterion

- Malicious text, script markup, and escaping paths cannot execute code or write
  outside the authorized repository.
- Snapshot-only and unauthorized clients cannot update pins, including by bypassing
  disabled controls and calling the write service directly.
- A preview for one repository cannot be applied to another.

These are proposed acceptance checks, not implementation or evaluation evidence.

## Relationships

- Refines: [VIEW-R1 — Explore and Review Systura Models](VIEW-R1-explore-and-review-systura-models.md)
