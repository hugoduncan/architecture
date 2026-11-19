# Task decisions

## Migration boundaries

- Keep CLI command names and `systura/2`; the result structure is unchanged.
- Preserve original retained paths/model values/content instead of mapping history
  to current names. Reject ambiguous catalogs rather than merge layouts.
- Do not create an Entities store or select its internal layout.
- Preserve closed-task evidence; update maintained navigation separately.
- Use the existing components. Do not add a separate migration product or legacy
  current-write compatibility mode.
- Leave the task open and changes uncommitted for user review.
