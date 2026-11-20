# Acceptance criteria

1. Every operation in the mapping is available through its selected group. No old
   public invocation remains supported. Raw process tests cover every group and
   distinguish removed scripts from retained internal modules.
2. Help at each level works outside Git. Verify every help-contract example, both
   help flags, separated and equals-form global values, repeated globals, missing
   values, invalid-path parent fallback without scanning ahead, and the first `--`
   boundary. Assert help depth, stdout text, and exit 0. Invalid non-help invocations
   fail before repository admission. Retain direct Git-access observation with
   valid-call positive controls, lock/journal barriers, global-option tests, and
   literal operands after `--`.
3. Public dispatch owns one lock through publication and result construction, releases
   it on completion/failure, and admits explicit recovery without bypassing other safety
   rules. Test competing real processes rather than a lock acquired by a test helper.
4. Existing result contracts and operation semantics pass relevant regressions. Show
   recovery of an existing-format journal and preservation of unrelated bytes, Git
   index, HEAD, history, pins, and revisions within existing operation guarantees.
5. The viewer's graph, node, validate, status, history, and resolve reads use the new
   entry and `review` group through real processes. Viewer launch syntax and read results
   remain unchanged.
6. Maintained callers and guidance agree on the new grammar. Searches classify old
   names as internal implementation or historical evidence, not supported public usage.
7. Decisions operations preserve Entities isolation. No Entities or analysis runtime
   support is claimed.
8. Record the interface/component decisions and replace CLI-D4 explicitly. Author
   UCLI with the selected identity, purpose, membership rule, exclusions, and local
   vocabulary/relationships. Check collection-wide ID uniqueness, source-baseline
   evidence for its routing responsibilities and interactions, and unchanged historical
   DCLI/SCLI records. Record bounded verification and unresolved review pins without
   claiming semantic approval, runtime conformance from model presence, production
   readiness, or future feature delivery.
