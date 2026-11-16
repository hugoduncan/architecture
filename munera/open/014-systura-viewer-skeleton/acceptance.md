# Remaining acceptance

The application is implemented. Full offline inspection remains open.

## Accessibility scope

The user removed spoken screen-reader testing from task acceptance. Do not request
operator speech results or desktop automation permission for this task. Existing
keyboard, visible-focus, narrow-layout, named-control, and accessibility-tree status
checks provide the required bounded evidence. They do not prove spoken announcements
or full VIEW-R11 satisfaction. This is a scope change, not a passed speech test.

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
