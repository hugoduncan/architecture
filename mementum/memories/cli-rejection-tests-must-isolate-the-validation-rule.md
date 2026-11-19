🔁 In Systura CLI rejection tests, change one property of a valid input and assert the error from the intended validation rule.

Task 019 tested an unsupported saved-preview request version with `{'version': 2}`. Missing required fields could reject that input even if version validation was removed. A general exception assertion could also pass because a later token check rejected the changed request.

The corrected test copies a valid preview request, changes only its version, and requires the `usage` error. Removing the version check then produces `stale-preview`, which fails the assertion. This establishes that the test detects the missing version check, not merely some rejection.

Use this method for future request, token, and schema boundary tests: start with valid data, isolate the invalid property, check the specific rejection, and temporarily remove the targeted guard to prove test sensitivity. Restore the guard before committing. Keep result-envelope admission separate from embedded request validation; their versions need not change together.

Evidence: task 019 `steps.md`, test-shaper follow-up; `implementation.md`, “Test-shaper follow-up”; commit `f6b0174`.
