🔁 In Systura CLI rejection tests, change one property of a valid input and assert the error from the intended validation rule.

Task 019's saved-request version test could fail on missing fields or a later token check instead of version validation. That transport is now removed. Task 022 repeated the problem: oversized pin-number cases omitted required semantic arguments, so a generic `usage` assertion could pass without numeric validation.

Start with valid arguments, including affirmation, classification, and paired revision inputs. Change only the tested property. Check the specific error code and diagnostic or reason. Where practical, temporarily remove the targeted guard to prove test sensitivity; restore it before committing.

For commands with preview and apply modes, test rejection in both. Capture working bytes, Git index, and HEAD before each invocation. Check them and journal absence immediately afterward. Do not take the first preservation baseline after preview or compare only the two error codes: preview mutation or a wrong apply reason can then pass.

Evidence: task 019 `implementation.md`, “Test-shaper follow-up”, commit `f6b0174`; task 022 `steps.md` and `implementation.md`, semantic, pin, and numeric rejection follow-ups; commits `ac87941`, `b8eba42`, `fd5768c`.
