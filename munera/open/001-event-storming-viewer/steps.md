# Steps

- [x] Inspect skill notation and define viewer scope and implementation approach.
- [x] Implement data validation, sample model, and automated tests.
- [x] Implement browser board, controls, details, import/export, and accessibility.
- [x] Document usage/data format and link from the skill.
- [x] Run tests and available browser checks; record limitations and update state.
  Seven Node tests passed, including 27 invalid-model cases. Chrome/Playwright
  smoke checks passed on the actual file:// page, including keyboard selection,
  relationship navigation, filters, zoom, invalid/oversized imports, safe text,
  export round trip, empty boards, mobile width, and no network/script errors.
  JavaScript syntax checks and git diff --check passed. Other browsers and
  assistive technologies have not been verified.
