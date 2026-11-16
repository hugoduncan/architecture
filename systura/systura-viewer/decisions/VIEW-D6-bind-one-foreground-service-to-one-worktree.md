# VIEW-D6 Bind One Foreground Service to One Worktree

Revision: 1

## Subject

Repository selection and lifetime of the Systura viewer's local service.

## Alternatives

- One selected worktree per foreground service process.
- Worktree selection through the browser.
- A background service for multiple repositories.

## Chosen alternative

Select one canonical Git worktree root at startup. Keep that root fixed for the
process lifetime; changing repositories requires a restart. Browser content cannot
select an execution root. Print the service URL, allow an optional port, and stop
active child operations when the user stops the service with Ctrl-C.

Bind only to 127.0.0.1 and provide no remote-binding option. This makes VIEW-D3's
loopback boundary concrete without replacing its separate write-token choice.
It selects the service lifecycle left open by VIEW-D1, not a different delivery form.

## Rationale

A fixed worktree makes the operation destination explicit. A foreground process
makes startup and shutdown visible to the developer. Task 014 implements this
choice in the launcher and read adapter.

## Consequences

Multiple worktrees require separate processes and ports. Invalid roots and port
conflicts need explicit startup errors. Shutdown must terminate and reap active
children and close the listener. Simpler destination control is an expected
benefit, not a measured usability result.

A fixed root does not reserve the repository or prevent editor and Git changes.
Refresh and write-time checks remain separate obligations. Loopback binding does
not authenticate browser requests or satisfy write protection.

The Addresses links record intended contributions to repository selection safety
and worktree identity. They remain unassessed and unpinned. Read-only lifecycle
tests do not establish full requirement satisfaction or acceptance of writes.

## Relationships

- Addresses: [VIEW-R13 — Keep Local Repository Operations Safe](../requirements/VIEW-R13-keep-local-repository-operations-safe.md)
- Addresses: [VIEW-R18 — Coexist with Editors and Git Operations](../requirements/VIEW-R18-coexist-with-editors-and-git-operations.md)
- Related to: [VIEW-D1 — Use Browser-based Local Delivery](VIEW-D1-use-browser-based-local-delivery.md)
- Related to: [VIEW-D3 — Use a Request Token and Localhost by Default](VIEW-D3-use-a-request-token-and-localhost-by-default.md)
