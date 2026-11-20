💡 Validate the bytes to be published against their captured digests, not only a recomputed request.

Systura's frozen `Proposal` contains mutable `before` and `after` dictionaries. Task 022 review found that changing `after` to invalid definition bytes left the request unchanged. Request recomputation passed, but publication wrote the altered bytes and removed the journal. This was an internal invariant defect, not a demonstrated public CLI input path.

`apply_proposal` now checks the byte maps against `request["proposal"]` before journal creation. The later invocation-input recheck remains necessary: byte-map consistency and current repository state are separate checks. A frozen dataclass alone does not make nested values immutable.

For future publisher changes, retain real-repository tests that alter each byte map for both write and no-op proposals. Require refusal, unchanged working bytes, index and HEAD, and no journal. Keep normal publication and recovery checks as well.

Evidence: task 022 `steps.md`, “Code-shaper review follow-up”; `implementation.md`, “Proposal invariant review follow-up”; commit `143f906`. The regression failed before the fix.
