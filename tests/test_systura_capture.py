"""Read capture-race family (task 012 S6/T2): real Git, in-process boundary; no hooks or mocks.

Every read command (review reads, `relationships check`) captures through
`capture.read_capture` and finishes with `capture.recheck` (plan/snapshots.md
step 5). These tests mutate real repository state between the two calls and
require `capture-race`; the capture is state-independent (HEAD, index and
working inputs are all fingerprinted), so one race covers every `--state`.
"""

import subprocess
import unittest

from scripts import systura_capture as capture
from scripts import systura_catalog as catalog
from scripts import systura_conflicts as conflicts
from scripts import systura_history as history
from tests.systura_fixtures import tree_state
from tests.systura_fixtures import RepoFixture, numbered


EMPTY_CONFLICTS = '{"format": "systura-conflicts/1", "conflicts": []}'

# snapshot_races_both_states (S6) and retained_capture_races (S2).
# R7 is gitignored and unindexed: physical canonical scanning must still notice it.
RACES = {
    "head-moves": "git commit -q --allow-empty -m moved",
    "staged-index-only": "echo x > notes.txt && git add notes.txt",
    "ignored-unindexed-addition": "echo '# R7 New' > systura/decisions/ex/requirements/R7-record.md",
    "deletion": "rm systura/decisions/ex/requirements/R9-record.md",
    "inode-replacement": ("cp systura/decisions/ex/requirements/R9-record.md r9.tmp && "
                          "mv r9.tmp systura/decisions/ex/requirements/R9-record.md"),
    "same-size-restored-mtime": (
        "python3 -c \"import os; p='systura/decisions/ex/requirements/R9-record.md'; s=os.stat(p); "
        "b=open(p,'rb').read(); open(p,'wb').write(b.replace(b'Text.', b'Txet.')); "
        "os.utime(p, ns=(s.st_atime_ns, s.st_mtime_ns))\""),
    "working-byte-edit": "echo more >> systura/decisions/ex/requirements/R1-record.md",
    "retained-ref-created": "git branch side",
    "symbolic-head-target": "git branch other && git symbolic-ref HEAD refs/heads/other",
    "grafts-configured": "git rev-parse HEAD > .git/info/grafts",
    "conflict-bytes": "printf ' ' >> ../conflicts.json",
}


class CaptureRaceTests(RepoFixture):
    def setUp(self):
        super().setUp()
        self.repo.put(".gitignore", "R7-record.md\n")
        self.repo.commit("model", numbered(R1=1, R9=1))
        self.conflicts = self.repo.root.parent / "conflicts.json"
        self.conflicts.write_text(EMPTY_CONFLICTS)

    def capture(self):
        root, head = catalog.repository(self.repo.root)
        known = conflicts.load([str(self.conflicts)]).entries
        before, *_ = capture.read_capture(root, head, known)
        return root, before

    def test_every_race_between_capture_and_recheck_fails(self):
        for name, script in RACES.items():
            with self.subTest(race=name):
                self.setUp()
                root, before = self.capture()
                subprocess.run(["sh", "-ec", script], cwd=root, check=True, capture_output=True)
                with self.assertRaises(catalog.CatalogError) as raised:
                    capture.recheck(root, before)
                self.assertEqual("capture-race", raised.exception.code)

    def test_raw_ref_changes_fail_recheck(self):
        for kind in ("annotated-tag", "blob", "tree"):
            with self.subTest(kind=kind):
                self.setUp()
                repo = self.repo
                if kind == "annotated-tag":
                    repo.git("tag", "-a", "kept", "-m", "first")
                else:
                    first = repo.git("rev-parse", "HEAD:" + (
                        "systura/decisions/ex/requirements/R1-record.md" if kind == "blob" else "systura"))
                    repo.git("update-ref", "refs/tags/kept", first)
                root, before = self.capture()
                state = tree_state(root)
                if kind == "annotated-tag":
                    repo.git("tag", "-f", "-a", "kept", "-m", "second")
                else:
                    second = repo.git("rev-parse", "HEAD:" + (
                        "systura/decisions/ex/requirements/R9-record.md" if kind == "blob" else "systura/decisions/ex"))
                    repo.git("update-ref", "refs/tags/kept", second)
                with self.assertRaises(catalog.CatalogError) as raised:
                    capture.recheck(root, before)
                self.assertEqual("capture-race", raised.exception.code)
                self.assertEqual(state, tree_state(root))

    def test_history_uses_captured_refs_after_branch_moves(self):
        self.repo.git("checkout", "-qb", "side")
        self.repo.commit("side allocation", numbered(R1=2, R9=1))
        self.repo.git("checkout", "main")
        root, before = self.capture()
        self.repo.git("branch", "-D", "side")
        retained = history.load(root, before["head"]["oid"], before["refs"])
        self.assertEqual(frozenset({1, 2}), retained.revisions("R1"))
        with self.assertRaises(catalog.CatalogError) as raised:
            capture.recheck(root, before)
        self.assertEqual("capture-race", raised.exception.code)

    def test_unchanged_repository_rechecks_cleanly(self):
        root, before = self.capture()
        capture.recheck(root, before)


if __name__ == "__main__":
    unittest.main()
