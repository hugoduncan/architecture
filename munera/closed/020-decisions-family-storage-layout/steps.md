# Implementation steps

- [x] Inspect and record the baseline and governing path choices.
- [x] Implement canonical Decisions layout and retained legacy reads with focused tests.
  Both review follow-ups are fixed; 48 focused tests pass, including 15 layout cases.
- [x] Move protocol/storage/model paths and rebuild coherent indexes/navigation.
- [x] Record the path choice and any required decision lifecycle changes.
- [x] Update maintained docs, skill packaging, instructions, and the Entities proposal.
- [x] Complete full regression. The completed rerun passed 438 Python tests,
  including browser tests, 124 Node tests, and five repository migration checks.
  See [verification](verification.md) for timings and the apparent-hang diagnosis.
- [x] Review changes; record evidence and limits; update current orientation.
  Model and documentation reviews pass. Runtime review findings were fixed;
  full regression passes. Implementation committed in `bfc1fd1`; task closed at
  the user’s request. See [closure](verification.md#closure--2026-11-19).
