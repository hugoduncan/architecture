# Remaining acceptance

The application is implemented. Do not mark the two remaining acceptance items
complete from accessibility-tree or page-network results alone.

## Spoken screen-reader output

Use current desktop Chromium and a real screen reader. Record browser, Python,
OS, and assistive-tool versions, commands, observed speech, and any failures in
implementation.md.

1. Start `python3 scripts/systura_viewer.py --root "$PWD"` from the repository root
   and open the printed URL.
2. Use the keyboard to search for VIEW-R1, select it, traverse a relationship,
   go Back, clear search, and refresh. Confirm controls have useful spoken names
   and that focus remains usable.
3. Confirm search counts/no-match and graph/detail status changes are announced.
   Check loading and error/retry announcements, not just final successful content.
   Use browser network controls to interrupt reads; restore connectivity and
   confirm that recovery requires explicit Refresh.
4. Record actual speech and its association with the action. An accessibility-tree
   value alone is not evidence of an announcement.
5. Stop with Ctrl-C. Keep the parent checklist item open if any required scenario
   has no evidence.

This session cannot automate the macOS desktop through System Events: its read-only
permission probe returned Apple-event authorization error -1743. No permission or
screen-reader setting was changed. A human can perform this check directly; granting
automation access is not required if the results are supplied manually.

## Full offline operation

Perform this check in an approved environment with external networking disabled
while loopback remains available. Do not disconnect a remote session or change the
host network configuration without the operator's approval.

1. Record how external networking is disabled and the scope of network capture,
   including whether browser background traffic is visible.
2. From the repository root, run:
   `PYTHONDONTWRITEBYTECODE=1 PYTHONPATH=. python3 viewer/tests/repository_offline.py`.
3. Confirm selection, traversal, Back, and refresh pass and the script reports
   unchanged working-tree files, Git index, and HEAD.
4. Review captured activity for nonlocal requests. Record results and capture scope;
   do not substitute the script's page-level blocking for OS isolation.
5. Restore any operator-managed network configuration and record completion.

Existing evidence covers 13 local page requests and repository preservation in
both main and linked worktrees. It does not establish this full offline check.
