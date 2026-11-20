# VIEW-D3 Use a Request Token and Localhost by Default

Revision: 1

## Historical CLI applicability notice

The CLI preview/apply token comparison below refers to the former CLI interface.
Task 022 removed that transport under
[CLI-D2](../../systura-cli/decisions/CLI-D2-use-optional-preview-and-direct-guarded-apply.md);
see the [current contract](../../systura-cli/result-contract.md) and
[viewer integration boundary](../INDEX/integration-boundary.md).
The viewer's separate secret write-request token and localhost-only default remain
selected. Neither direct apply nor a viewer request token binds reviewed revisions
or pins to publication. Human confirmation and VIEW-D2's expected-value binding
obligations remain unchanged. Viewer writes and token delivery/lifetime remain
deferred. This external-basis clarification retains revision 1 and all relationships;
it does not claim implementation, acceptance, or semantic approval.

## Subject

Request protection and default network binding for the viewer's local service.

## Alternatives

- Use a secret request token, with the service listening only on localhost by default.
- Use browser-origin checks as the primary request protection mechanism.
- Rely on localhost binding alone. This does not prevent unrelated websites from
  sending requests through a browser on the same machine.

## Chosen alternative

Use a secret request token to protect the local service's repository-write operations.
The service must check the token before executing a write and reject missing or
invalid tokens. The token must not be available to unrelated websites. Additional
request checks may support this mechanism; localhost binding alone is not protection
against browser-originated writes.

Listen only on localhost (loopback addresses) by default, not on wildcard or external
network interfaces. This choice does not authorize remote access or require a
non-local binding option; remote and shared multi-user operation remain outside scope.

## Rationale

The user selected a token and localhost-only listening by default. These controls
address different risks: the token protects write requests from unrelated websites,
and loopback binding limits direct network access. Neither introduces viewer-managed
users, login, roles, or repository access grants.

## Consequences

- The browser UI must obtain and send the token through a mechanism that does not
  disclose it to unrelated websites. The service enforces the check, not only the UI.
- Token generation, delivery, lifetime, renewal, and request encoding remain Unknown.
  Whether read operations also require the token remains Unknown. Resolve these
  details before implementation acceptance.
- Service checks for allowed operations, inputs, paths, and the selected repository
  remain required. A valid token does not replace the user's explicit link confirmation
  or the CLI's publication checks.
- The request token is distinct from the CLI's preview/apply token. It does not bind
  reviewed revisions or pins to publication.
- Acceptance must check rejection of missing and invalid write tokens, rejection of
  unrelated-site write attempts, and loopback-only listening under default settings.
- This choice does not protect against arbitrary code already running with the
  developer's local permissions. No implementation or measured protection is claimed.

The Addresses link below is unassessed. This decision makes a partial contribution
and does not establish satisfaction of all local execution safety requirements.

## Relationships

- Addresses: [VIEW-R13 — Keep Local Repository Operations Safe](../requirements/VIEW-R13-keep-local-repository-operations-safe.md)
- Related to: [VIEW-D1 — Use Browser-based Local Delivery](VIEW-D1-use-browser-based-local-delivery.md)
