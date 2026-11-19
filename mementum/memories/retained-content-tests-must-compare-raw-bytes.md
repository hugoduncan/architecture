🔁 Test Systura retained content against raw Git blob bytes, without text normalization.

Task 019's first preservation checks compared stripped text or used `Repo.git`, which converts newlines and strips output. Those checks could pass after a reader changed source whitespace. They did not prove exact preservation.

For retained-content tests, read Git blobs with binary subprocess output. Use a UTF-8 fixture with CRLF, significant trailing spaces, tabs, and no final newline. Disable Git newline conversion in that fixture and first check that the committed blob matches the source bytes. Compare the blob directly with returned JSON content encoded as UTF-8. Do not strip either side or reconstruct a final newline.

Cover `history`, `resolve`, and exact-commit selection. Different source states can share one material revision, so check each occurrence against its own commit's blob rather than using revision identity as an exact-state oracle.

Evidence: task 019 `steps.md`, test-review follow-up 2; `implementation.md`, “Test-review follow-ups”; commit `8cfe5bc`.
