# Prototype acceptance

The application is implemented. The bounded offline-operation review passed on
2026-11-16. This is prototype acceptance evidence, not full product conformance.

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


## Bounded evidence review result (2026-11-16)

Reviewed the recorded isolation result, sandbox policy, and real-process browser
harness against design.md. Selection, traversal, Back, refresh, and preservation
were covered. The harness lacked an explicit definition-text assertion. Added
checks for the VIEW-R1 heading and body, then repeated the existing isolated run.
No alternative environment or browser-background suppression was needed.

- Environment: macOS 27.0.1, Python 3.14.6, Google Chrome 157.0.8103.51,
  Node v26.12.0. The acceptance-only wrapper adds `--no-sandbox`; the outer
  `offline-macos.sb` policy confines the harness and its children.
- Result: selected VIEW-R1 and inspected its literal definition, traversed to
  VIEW-R10, used Back, and refreshed successfully through the real service/CLI.
- All 13 page requests used the local origin: packaged assets, favicon, two graph
  reads, and four node reads. No external service was required.
- Working-tree bytes, Git index bytes/entries, and HEAD were unchanged. The
  documented Git-metadata lock remains outside the working-tree snapshot.
- Separate IPv4/IPv6 TCP negative controls under the same policy returned EPERM
  for 192.0.2.1:443 and [2001:db8::1]:443. Host networking was not changed.

This closes the bounded offline checklist item. Page capture is not browser-wide
traffic capture; no claim of zero external browser attempts or spoken accessibility
verification follows. The earlier Linux preparation is not required acceptance
work and supplies no repository-exploration evidence. Its history remains in Git.
