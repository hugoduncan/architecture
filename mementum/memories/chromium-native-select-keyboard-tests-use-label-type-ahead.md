🔁 In CDP browser tests, activate a closed native `<select>` with type-ahead of the visible label, then Tab.

On macOS Chromium, these paths left the Systura viewer state selector unchanged or timed out: DevTools character input of the internal value letter (`h` for `head`), Space/Enter, raw arrows with native key codes, focus emulation with Home/End, headed Chromium, Alt+ArrowDown, and `Target.activateTarget` plus `Page.bringToFront`. None of these showed a product defect.

The working sequence focuses the select, sends `keyDown`/`keyUp` and a separate `char` event for the first letter of the displayed option label, then sends Tab. Example: `c` selects "Committed (HEAD)" with value `head`. Then assert the new value and wait for the reads that the change starts. Do not dispatch synthetic DOM `change` events.

See `viewer/tests/keyboard.mjs`, “native selector keyboard activation”.

Evidence: task 015 `implementation.md`, slice-8 native-select entries; commits `189105b`, `2878845`, `30891ba`, and `d34cf42`.
