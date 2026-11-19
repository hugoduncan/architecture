🔁 In Systura viewer browser tests, assert rendered outcomes, not implementation proxies.

In task 016, reviewers rejected these checks in more than 15 test-review rounds: inline `style.cssText`, `gridTemplateColumns`, `.hidden` or `display`, `outlineStyle !== 'none'`, `dataset.*` control identities, and private fields or exports such as `rank`, `bundleEligible`, and `state.expanded`.

Use the accepted forms:
- Geometry: `getBoundingClientRect` positions relative to the container.
- Visibility: the shared `shown` rule in `viewer/tests/rendered-visibility.mjs`, which uses `checkVisibility()` and a non-empty box.
- Focus: `viewer/tests/focus-indicator.mjs`. It requires `:focus-visible` and a change in outline, box shadow, or border from the unfocused state.
- Lookup: visible row text or accessible names.
- Pure logic: test through the functions that the application calls.

Prove each new check with a targeted CSS or code mutation that makes it fail. A script can scroll an `overflow: hidden` container. Thus a scroll-offset check alone does not prove scrollability; also check the ancestor `overflow` values.

Evidence: task 016 `implementation.md`, test reviews 3–26; commits `b31ac60`, `465688f`, `dc86712`, `b9fb220`, `8989476`.
