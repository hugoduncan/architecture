# Information Hiding

Place each design decision behind the component most likely to change with it.

This is stronger than merely hiding fields or methods: it hides volatile knowledge.

## Typical effects

- Improves modifiability.
- Limits the effect of changing assumptions.
- Reduces dependency on implementation details.
