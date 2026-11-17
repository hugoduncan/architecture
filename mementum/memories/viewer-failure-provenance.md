💡 Keep service failures separate from CLI observations in the Systura viewer.

A service error such as an unavailable CLI supplies no repository observation. Passing its `{error: {code, message}}` body to the observation renderer invented a load time and produced undefined provenance fields. `ReadError.cliResult` now carries only CLI envelopes.

A failed CLI read can supply useful diagnostics and nullable provenance. Display that evidence, but do not assign it to a retained successful graph result. Keep the old graph provenance with its stale label. Null scope makes no coverage claim. Node diagnostics cover the selected source, not the complete neighborhood, even when incoming relationships are present.

When adding error paths, test both service-only failures with no observation panel and CLI failures with their supplied evidence. Test initial failure as well as failure after a successful read.

Evidence: task 014 `implementation.md`, “Review follow-up 1” and “Code-shaper follow-up 1”; commits `5fc7329` and `39b5680`. Task artifacts are under `munera/closed/014-systura-viewer-skeleton/` at extraction.
