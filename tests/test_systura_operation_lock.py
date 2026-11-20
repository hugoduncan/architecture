"""Shared CLI operation boundary: real Git, flock, pipes and subprocesses; no mocks."""


import json
import os
from pathlib import Path
import select
import subprocess
import sys

from scripts import systura_publish as publish
from tests.systura_fixtures import (RepoFixture, SCRIPTS,
                                    tree_state)


class OperationLockTests(RepoFixture):
    def setUp(self):
        super().setUp()
        self.repo.commit("model", {"R1": {"title": "Need"}})

    def call(self, group, *args, code=0):
        result = subprocess.run([sys.executable, str(SCRIPTS / "systura.py"), "--root", str(self.repo.root),
                                 "decisions", group, *args],
                                capture_output=True, text=True, timeout=10)
        self.assertEqual(code, result.returncode, result.stdout + result.stderr)
        return json.loads(result.stdout)

    def test_all_operation_families_refuse_the_same_lock(self):
        before = tree_state(self.repo.root)
        operations = (("review", ("graph",)), ("review", ("history", "R1")),
                      ("review", ("revision", "R1", "--non-material")),
                      ("review", ("revision", "R1", "--non-material", "--apply")),
                      ("relationships", ("check",)), ("relationships", ("build",)),
                      ("relationships", ("build", "--apply")),
                      ("maintain", ("reindex", "--non-material")),
                      ("maintain", ("reindex", "--non-material", "--apply")),
                      ("maintain", ("recover", "--apply")))
        with publish.operation_lock(self.repo.root):
            for group, args in operations:
                with self.subTest(group=group, args=args):
                    result = self.call(group, *args, code=2)
                    self.assertEqual("writer-busy", result["error"]["code"])
        self.assertEqual(before, tree_state(self.repo.root))
        self.assertEqual("complete", self.call("review", "graph")["scope"])

    def test_read_holds_lock_and_process_exit_releases_without_removing_file(self):
        # Exercise the actual shared dispatcher with a read body held at a pipe
        # barrier. No sleeps or replacement collaborators: this is a real CLI
        # read operation with deterministic control of its duration.
        program = '''
import os, sys
from scripts import systura_cli as cli, systura

def pause(frame, event, arg):
    if event == "call" and frame.f_code is cli.envelope.__code__:
        os.write(int(sys.argv[2]), b"ready")
        sys.stdin.buffer.read(1)
    return pause

sys.settrace(pause)
sys.exit(systura.main(["--root", sys.argv[1], "decisions", "review", "graph"]))
'''
        read_fd, write_fd = os.pipe()
        process = subprocess.Popen([sys.executable, "-c", program, str(self.repo.root), str(write_fd)],
                                   cwd=Path(__file__).resolve().parents[1], pass_fds=(write_fd,),
                                   stdin=subprocess.PIPE, stdout=subprocess.PIPE, stderr=subprocess.PIPE)
        os.close(write_fd)
        try:
            self.assertTrue(select.select([read_fd], [], [], 10)[0], "reader did not reach barrier")
            self.assertEqual(b"ready", os.read(read_fd, 5))
            lock = publish.journal_path(self.repo.root).with_suffix(".lock")
            identity = (lock.stat().st_dev, lock.stat().st_ino)
            self.assertEqual("writer-busy", self.call("review", "graph", code=2)["error"]["code"])
            self.assertEqual("writer-busy", self.call("maintain", "reindex", "--non-material",
                                                      code=2)["error"]["code"])
            process.kill()  # OS release even without normal Python cleanup.
            process.communicate(timeout=10)
            self.call("review", "graph")
            self.assertEqual(identity, (lock.stat().st_dev, lock.stat().st_ino))
        finally:
            os.close(read_fd)
            if process.poll() is None:
                process.kill()
            process.communicate(timeout=10)

    def test_reads_refuse_interrupted_publication_until_recovery(self):
        # Even an empty journal is unfinished; do not silently treat it as success.
        journal = publish.journal_path(self.repo.root)
        journal.write_text("{}")
        for group, args in (("review", ("graph",)), ("review", ("history", "R1")),
                             ("relationships", ("check",)),
                             ("maintain", ("reindex", "--non-material")),
                             ("maintain", ("reindex", "--non-material", "--apply")),
                             ("review", ("revision", "R1", "--non-material", "--apply"))):
            with self.subTest(args=args):
                self.assertEqual("recovery-required", self.call(group, *args, code=2)["error"]["code"])
        self.assertEqual([], self.call("maintain", "recover", "--apply")["recovered"])
        self.assertFalse(journal.exists())
        self.call("review", "graph")

    def test_help_and_argument_errors_do_not_need_the_lock(self):
        before = tree_state(self.repo.root)
        with publish.operation_lock(self.repo.root):
            help_result = subprocess.run([sys.executable, str(SCRIPTS / "systura.py"), "--help"],
                                         capture_output=True, text=True, timeout=10)
            self.assertEqual(0, help_result.returncode)
            invalid = (("review", ("unknown-command",)), ("review", ("resolve", "R1@0")),
                       ("review", ("resolve", "R1@1", "--commit", "HEAD")), ("review", ("preview-revision", "R1", "--non-material")),
                       ("review", ("apply-pin", "--preview", "unused", "--token", "unused")),
                       ("relationships", ("build", "--token", "unused")),
                       ("maintain", ("reindex",)), ("maintain", ("recover",)),
                       ("maintain", ("change", "R1", "--non-material")),
                       ("maintain", ("reindex", "--non-material", "--preview", "unused")))
            for group, args in invalid:
                with self.subTest(group=group, args=args):
                    self.assertEqual("usage", self.call(group, *args, code=2)["error"]["code"])

        self.assertEqual(before, tree_state(self.repo.root))

    def test_error_releases_lock_and_different_worktree_has_independent_lock(self):
        self.call("review", "node", "missing", code=2)
        self.call("review", "graph")
        other = self.repo.root.parent / "other"
        self.repo.git("worktree", "add", "--detach", str(other))
        with publish.operation_lock(other):
            self.call("review", "graph")


class AtomicReplacementTests(RepoFixture):
    def test_open_reader_keeps_old_bytes_while_new_path_has_complete_replacement(self):
        path = self.repo.root / "record.md"
        path.write_bytes(b"old\n")
        path.chmod(0o640)
        with path.open("rb") as reader:
            publish.atomic_write(path, b"new complete content\n")
            self.assertEqual(b"old\n", reader.read())
        self.assertEqual(b"new complete content\n", path.read_bytes())
        self.assertEqual(0o640, path.stat().st_mode & 0o777)
        self.assertEqual([path], [p for p in self.repo.root.iterdir() if p.is_file()])
