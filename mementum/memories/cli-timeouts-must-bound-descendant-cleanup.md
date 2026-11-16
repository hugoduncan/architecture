💡 Bound cleanup of CLI descendants and inherited pipes, not only the direct child.

The Systura CLI starts Git subprocesses. Killing only its Python child left descendants running. An unbounded `communicate()` then waited for inherited output pipes: a 0.1-second timeout returned only after a two-second descendant exited.

The viewer runner starts each CLI operation in a new POSIX session, kills the process group on timeout or shutdown, and uses bounded waits. Do not add an unbounded pipe-drain step after enforcing the execution deadline. Reap the direct child; orphan reaping belongs to the OS.

For future process-runner changes, use real descendants with both inherited pipes and redirected output. Check bounded return, stopped operations, and successful admission of the next read after timeout. Direct-child cleanup alone does not establish process-tree cleanup.

Evidence: task 014 `steps.md`, implementation-review follow-up 2; `implementation.md`, “Review follow-up 2”; commit `12b9cbf`.
