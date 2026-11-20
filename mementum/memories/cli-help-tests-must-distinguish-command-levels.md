🔁 Systura hierarchical-help tests must distinguish the exact command level and verify useful guidance, not only a usage prefix.

Task 024's parent-help assertions used `startswith` on the command path. A descendant's usage began with the same prefix, so wrong-level help passed. The tests also omitted protocol-support notices, group and operation lists, and argument guidance.

Check the boundary after the expected command path so a further command word cannot match. Normalize whitespace to avoid dependence on line wrapping. Check supported and unsupported protocols, capability groups, operation names, and representative option and positional arguments against expectations independent of parser registration. Include parent fallback after an invalid path.

Retain exit-code, stderr, and Git-access assertions; they establish different parts of the contract. Test assertion sensitivity with wrong-level output and removed guidance. Task 024's read-only experiment rejected 121 such mutations of real process output.

Evidence: task 024 `steps.md`, test-review follow-up; `implementation.md`, test-review follow-up; commit `33cbafc`.
