# Prototype acceptance

The application is implemented. The remaining checklist action is to review existing
evidence against the bounded offline-operation criterion, not to suppress browser
background traffic. This document does not claim that the review has run.

## Offline-operation criterion

With external networking unavailable and loopback available, the viewer must support
selection, definition inspection, relationship traversal, Back, and refresh using
packaged assets and local CLI reads, with no required external services. Model files,
Git index, and HEAD must remain unchanged except for documented Git-metadata lock
creation. Record browser/Python versions, isolation method, and operation results.

Use the recorded process-isolation evidence below and implementation.md. Repeat a
check only for a specific evidence gap. If a run is needed, use an approved isolated
environment; do not change host networking or disconnect a remote session without
operator approval. Page-level request blocking alone is not OS isolation.

Browser-wide request silence, resolver-probe suppression, packet capture, Chromium
source investigation, and an alternative environment solely to suppress background
attempts are not required. Prior investigations are recorded in implementation.md
and Git history; their proposed next actions are no longer task obligations.
This scope decision does not claim those checks passed. Model text must still not
execute scripts or cause external requests.

## Accessibility scope

Spoken screen-reader testing is excluded. Existing keyboard, visible-focus,
narrow-layout, named-control, and accessibility-tree status checks provide bounded
evidence, not spoken-output verification or full VIEW-R11 satisfaction.

## Process-isolation evidence (2026-11-16)

The repository check now accepts `CHROMIUM` as a browser executable override.
`viewer/tests/offline-macos.sb` denies network operations except loopback and Unix
sockets. Launching the entire Python harness under this policy also confines its
Node, browser, and CLI children. IPv4 and IPv6 documentation-address TCP probes
both returned OS `EPERM`, not a timeout. Loopback reads succeeded.

Chromium's inner sandbox cannot initialize under this outer macOS sandbox. For
this isolated acceptance run only, a temporary executable wrapper launched Chrome
with `--no-sandbox`. This is not a recommended normal viewer launch option. The
outer OS policy remained active; no host network settings changed. Command:

```sh
PYTHONDONTWRITEBYTECODE=1 PYTHONPATH=. CHROMIUM=/path/to/temporary-wrapper \
  sandbox-exec -f viewer/tests/offline-macos.sb python3 viewer/tests/repository_offline.py
```

The check passed: 13 local page requests, selection of VIEW-R1, traversal to
VIEW-R10, Back, refresh, and unchanged working-tree bytes, Git index, and HEAD.
The normal browser invocation also passed after the isolated run. Background
browser requests are not included in the page capture. Background-traffic inspection is not required by the current acceptance criterion.


## Current Linux browser preparation (2026-11-16)

Prepared a disposable Debian bookworm image with Chromium 156.0.8078.79,
Python 3.11.2, Node 18.20.4, and Git 2.39.5. Native arm64 headless rendering
of a data URL passes under `--network none`; no host directories were mounted.
This is browser readiness only, not repository exploration or network acceptance.
Next: copy the repository into disposable storage and run the preservation harness
with full-startup NetLog under network-none. Keep offline acceptance unchecked.

Acquisition used this temporary Containerfile outside Git:

```dockerfile
FROM docker.io/library/debian:bookworm-slim
RUN apt-get update -qq && apt-get install -y --no-install-recommends chromium python3 git nodejs ca-certificates && rm -rf /var/lib/apt/lists/*
```

Pull and build explicitly with `--platform linux/arm64`. Local image:
`localhost/systura-offline-acceptance:chromium156-arm64`, image ID
`0b5b1c1b321bc664e60d4e45d1be634ad771fde93f8ee7fc2c467eab5bb97ac3`.
The apt inputs are mutable; record actual versions again on rebuild.

```sh
podman run --rm --network none --pull never --platform linux/arm64 \
  localhost/systura-offline-acceptance:chromium156-arm64 \
  chromium --headless --no-sandbox --disable-gpu --disable-background-networking \
  --dump-dom 'data:text/html,<title>offline-ready</title><p>local</p>'
```

Output contains the expected title and paragraph. Missing D-Bus diagnostics remain;
they did not prevent this smoke check. No repository or profile was mounted.
Acquisition was network-enabled and separate from this offline execution.
The initial amd64 build was interrupted (137); a retry built successfully, but
Chromium refused startup because emulation did not expose SSE3. Native arm64
resolves that environment mismatch, without changing host CPU or network settings.
Build and smoke logs remain in `/tmp/systura-linux-acceptance/` outside Git.
