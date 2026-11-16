🔁 Browser refresh tests must distinguish a new observation from an unchanged old display.

The Systura viewer's removed-selection test waited for `unknown-id` text that already existed before Refresh. Ignoring Refresh still passed. The corrected test uses a real graph-response barrier and a new fixture commit. It requires fresh graph provenance and a fresh selected-node error observation. Mutations that ignore Refresh or omit the node read both fail.

Ordering tests also silently ran the wrong assertions because a string replacement did not match its target. Use explicit, checked scenario slots instead of unchecked replacements in generated test pages. Release the held response and prove browser consumption before checking that newer state survives.

For future asynchronous viewer tests, require observable request progress or changed provenance, not only a final DOM state that could predate the action. Use targeted mutations to check that the test detects the missing behavior.

Evidence: task 014 `steps.md` and `implementation.md`, test-review follow-ups; commits `b627a0d` and `e9d8823`.
