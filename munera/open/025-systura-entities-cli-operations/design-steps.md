# Design follow-ups

- [ ] Align the single-state read invariant with task decision T4. Require one
  explicit repository and state-isolated observations, while permitting the separate
  HEAD/index/working observations required by `current` and the identified comparison
  bases required by change/history validation. Preserve occurrence provenance for
  history and resolve. The present “one … selected state per read” wording conflicts
  with acceptance criterion 4 and the referenced `current` contract. Keep the existing
  operation scope and state-selector requirements unchanged.
