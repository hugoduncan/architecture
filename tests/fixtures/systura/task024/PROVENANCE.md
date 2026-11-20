# Pre-consolidation recovery fixture

Captured from source `e43ddcbb9dd0494bdf52302450dea797e79170e5` before runtime edits.
`DirectRecoveryTests.interrupted_change` created a real maintenance change proposal
for R1's title, serialized the existing journal, and replaced its first changed file.
`unfinished-journal.json` contains those exact journal bytes, without reserialization.
`recovery-state.json` records base64 initial/interrupted files, expected restored
bytes, replaced path, and source commit. There are no absolute repository paths.

Capture used `PinRepository` in a temporary Git repository. The legacy public
`decisions recover --apply` restored exact original files and index. The retained
fixture tests independently load these fixed bytes; they do not regenerate proposals.
They verify rollback, HEAD/index and unrelated-file preservation, and refusal after
an external edit. Slice 3 must migrate their public command to the unified entry;
do not regenerate this fixture from the new publisher.
