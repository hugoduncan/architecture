💡 Keep Systura informational help under one exact-token gate; disable argparse's automatic help actions in every composed parser.

Task 024's early gate recognized exact `-h` and `--help`, but argparse still accepted `--hel` and clustered `-hh` later. These invalid calls printed text and exited 0 instead of returning the required JSON usage error. Empty Git traces alone did not detect this result-contract defect.

The shared `Parser` now sets `add_help=False` and retains help guidance in its epilog. Disabling long-option abbreviation alone does not prevent short-option clustering. Future parser composition must not restore an independent help action.

Use real public calls to check malformed help at every command depth and across capability groups. Require one `systura/2` usage error, exit 2, and no Git access. Retain exact-help success and literal help operands after `--` as separate controls.

Evidence: task 024 `steps.md`, implementation-review follow-up; `implementation.md`, review follow-up; commit `d7eeffb`. The new outside-Git regression reproduced 32 failures before the fix.
