"""Known-conflict family (task 012 S4): real Git repositories, subprocess CLI, no mocks.

Covers the `--known-conflict FILE` schema (plan/authoring.md#material-conflict-input),
read blocking, invocation-local build inputs, and execution-time capture binding.
"""

import json
from pathlib import Path
from tests.systura_fixtures import scoped_args

import subprocess
import sys
import tempfile
import unittest

from scripts import systura_capture as capture
from scripts import systura_catalog as catalog
from scripts import systura_conflicts as conflicts
from tests.systura_fixtures import SCRIPTS, BuildRepository as Repository, Repo, chain


def document(*entries):
    return {"format": "systura-conflicts/1",
            "conflicts": [{"id": i, "revision": n, "note": "Unresolved meanings"} for i, n in entries]}


class Fixture(unittest.TestCase):
    def setUp(self):
        temporary = tempfile.TemporaryDirectory()
        self.addCleanup(temporary.cleanup)
        self.outside = Path(temporary.name)
        self.repo = Repo(self.outside / "repo")
        self.repo.commit("one", chain())
        self.repo.commit("advance A", chain(a=2))

    def conflict(self, name, content):
        path = self.outside / name
        path.write_text(content if isinstance(content, str) else json.dumps(content))
        return path

    def code(self, *args):
        payload = self.repo.cli(*args, code=2)
        self.assertEqual([], payload["pending"])
        return payload["error"]


class SchemaTests(Fixture):
    def test_valid_files_and_empty_array_are_accepted(self):
        empty = self.conflict("empty.json", {"format": "systura-conflicts/1", "conflicts": []})
        other = self.conflict("other.json", document(("Z9", 4)))
        result = self.repo.cli("--known-conflict", str(empty), "--known-conflict", str(other), "history", "A")
        self.assertEqual([1, 2], [o["revision"] for o in result["occurrences"]])

    def test_relative_paths_resolve_against_caller_cwd(self):
        self.conflict("rel.json", document(("A", 1)))
        self.assertEqual("known-conflict", self.code("--known-conflict", "rel.json", "resolve", "A@1")["code"])

    def test_malformed_inputs_are_invalid_conflict(self):
        entry = {"id": "A", "revision": 1, "note": "n"}
        cases = {
            "not-json": "{",
            "duplicate-key": '{"format":"systura-conflicts/1","format":"x","conflicts":[]}',
            "float": '{"format":"systura-conflicts/1","conflicts":[{"id":"A","revision":1.0,"note":"n"}]}',
            "wrong-format": {"format": "systura-conflicts/2", "conflicts": []},
            "extra-top": {"format": "systura-conflicts/1", "conflicts": [], "x": 1},
            "not-array": {"format": "systura-conflicts/1", "conflicts": {}},
            "extra-entry": {"format": "systura-conflicts/1", "conflicts": [entry | {"x": 1}]},
            "boolean": {"format": "systura-conflicts/1", "conflicts": [entry | {"revision": True}]},
            "zero": {"format": "systura-conflicts/1", "conflicts": [entry | {"revision": 0}]},
            "empty-note": {"format": "systura-conflicts/1", "conflicts": [entry | {"note": " "}]},
            "bad-id": {"format": "systura-conflicts/1", "conflicts": [entry | {"id": "A B"}]},
            "duplicate-pair": document(("A", 1), ("A", 1)),
        }
        for name, content in cases.items():
            with self.subTest(name):
                path = self.conflict(f"{name}.json", content)
                error = self.code("--known-conflict", str(path), "current", "B")
                self.assertEqual("invalid-conflict", error["code"])
                self.assertEqual(str(path), error["detail"]["location"])

    def test_duplicate_pair_across_files_and_missing_and_repeated_paths(self):
        one = self.conflict("one.json", document(("A", 1)))
        two = self.conflict("two.json", document(("A", 1)))
        self.assertEqual("invalid-conflict",
                         self.code("--known-conflict", str(one), "--known-conflict", str(two), "current", "B")["code"])
        self.assertEqual("invalid-conflict",
                         self.code("--known-conflict", str(self.outside / "absent.json"), "current", "B")["code"])
        self.assertEqual("usage",
                         self.code("--known-conflict", str(one), "--known-conflict", str(one), "current", "B")["code"])


class ReadBlockingTests(Fixture):
    def flags(self, *pairs):
        return ("--known-conflict", str(self.conflict("c.json", document(*pairs))))

    def test_resolve_blocks_exact_identity_including_exact_selection(self):
        commit = self.repo.git("rev-parse", "HEAD~1")
        error = self.code(*self.flags(("A", 1)), "resolve", "A@1", "--commit", commit)
        self.assertEqual(("known-conflict", "A", 1), (error["code"], error["detail"]["id"], error["detail"]["revision"]))
        self.assertEqual(2, self.repo.cli(*self.flags(("A", 1)), "resolve", "A@2")["revision"])

    def test_history_blocks_any_returned_revision_only(self):
        self.assertEqual("known-conflict", self.code(*self.flags(("A", 1)), "history", "A")["code"])
        self.assertEqual(2, len(self.repo.cli(*self.flags(("A", 7)), "history", "A")["occurrences"]))

    def test_current_blocks_selected_or_committed_identity(self):
        self.assertEqual("known-conflict", self.code(*self.flags(("A", 2)), "current", "A")["code"])
        self.repo.write(chain(a=3))
        self.assertEqual("known-conflict",
                         self.code(*self.flags(("A", 3)), "current", "A", "--state", "working")["code"])
        self.assertEqual("known-conflict",
                         self.code(*self.flags(("A", 2)), "current", "A", "--state", "working")["code"])
        self.assertEqual(2, self.repo.cli(*self.flags(("A", 1)), "current", "A")["committed_revision"])

    def test_status_reports_edge_identifying_error_before_pending(self):
        self.repo.write(chain(a=2, pin_b="A@2"))
        cases = {("A", 2): ("B", "A"), ("B", 1): ("B", "A"), ("C", 1): ("C", "B")}
        for pair, (source, target) in cases.items():
            with self.subTest(pair):
                error = self.code(*self.flags(pair), "status", "--all")
                self.assertEqual("known-conflict", error["code"])
                self.assertEqual((source, "depends-on", target),
                                 (error["detail"]["source"], error["detail"]["kind"], error["detail"]["target"]))
                self.assertEqual(pair, (error["detail"]["id"], error["detail"]["revision"]))
        result = self.repo.cli(*self.flags(("Q", 1)), "status", "--all")
        self.assertEqual(["pending", "pending"], [e["status"] for e in result["dependencies"]])

    def test_status_blocks_pin_identity_distinct_from_current_target(self):
        # HEAD: B pins A@1 while A is 2; working: B pins A@2.
        self.repo.write(chain(a=2, pin_b="A@2"))
        error = self.code(*self.flags(("A", 1)), "status", "--all", "--state", "head")
        self.assertEqual(("known-conflict", "B", "A", "A", 1),
                         (error["code"], error["detail"]["source"], error["detail"]["target"],
                          error["detail"]["id"], error["detail"]["revision"]))
        result = self.repo.cli(*self.flags(("A", 1)), "status", "--all", "--state", "working")
        self.assertEqual(["pending", "pending"], [e["status"] for e in result["dependencies"]])


class UnresolvedCommandTests(Fixture):
    """find/node/graph/validate and recovery validate conflict input but never resolve identities."""

    STRUCTURE = (("find", "A"), ("node", "A"), ("graph",), ("validate",))

    def maintain(self, *args):
        result = subprocess.run([sys.executable, str(SCRIPTS / "systura.py"), "--root", str(self.repo.root), *scoped_args(args, group="maintain")],
                                capture_output=True, text=True)
        self.assertEqual(2, result.returncode, result.stdout + result.stderr)
        return json.loads(result.stdout)["error"]

    def test_structure_commands_validate_but_do_not_block(self):
        malformed = ("--known-conflict", str(self.conflict("bad.json", "{")))
        matching = ("--known-conflict", str(self.conflict("a.json", document(("A", 2), ("B", 1)))))
        for command in self.STRUCTURE:
            with self.subTest(command=command[0]):
                self.assertEqual("invalid-conflict", self.code(*malformed, *command)["code"])
                self.repo.cli(*matching, *command)

    def test_recover_validates_conflict_input(self):
        malformed = self.conflict("bad.json", "{")
        valid = self.conflict("a.json", document(("A", 2)))
        self.assertEqual("invalid-conflict",
                         self.maintain("--known-conflict", str(malformed), "recover", "--apply")["code"])
        error = self.maintain("--known-conflict", str(valid), "recover", "--apply")
        self.assertEqual(("unsafe-recovery", "no-journal"), (error["code"], error["detail"]["reason"]))


class ReadCaptureBindingTests(Fixture):
    """snapshots.md step 5: conflict inputs use the same exact-byte before/after validation."""

    def test_conflict_edit_between_validation_and_capture_is_a_race(self):
        path = self.conflict("c.json", document(("Z9", 1)))
        root, head = catalog.repository(self.repo.root)
        known = conflicts.load([str(path)])
        self.conflict("c.json", document(("A", 2)))  # edited after validation, before capture
        before, *_ = capture.read_capture(root, head, known.entries)
        with self.assertRaises(catalog.CatalogError) as raised:
            capture.recheck(root, before)
        self.assertEqual("capture-race", raised.exception.code)


class BuildBindingTests(Repository):
    def conflict(self, content):
        path = self.outside / "c.json"
        path.write_text(json.dumps(content))
        return path

    def state(self):
        return (self.git("rev-parse", "HEAD"),
                (self.root / ".git/index").read_bytes(),
                {str(p.relative_to(self.root)): p.read_bytes()
                 for p in self.root.rglob("*")
                 if p.is_file() and ".git" not in p.relative_to(self.root).parts})

    def test_build_uses_current_conflict_file_after_optional_preview(self):
        path = self.conflict(document(("R1", 1)))
        flag = ("--known-conflict", str(path))
        before = self.state()
        result = self.run_cli("relationships", *flag, "build")
        self.assertEqual(before, self.state())
        self.assertEqual([str(path)], result["operation"]["conflicts"])
        self.assertNotIn("request", result)
        self.assertNotIn("token", result)
        self.conflict(document(("R1", 2)))
        applied = self.run_cli("relationships", *flag, "build", "--apply")
        self.assertTrue(applied["applied"])
        self.assertEqual([str(path)], applied["operation"]["conflicts"])
        self.assertEqual(before[:2], self.state()[:2])
        self.run_cli("relationships", "check")

    def test_build_does_not_inherit_conflict_paths_from_preview(self):
        path = self.conflict(document(("R1", 1)))
        self.run_cli("relationships", "--known-conflict", path, "build")
        path.unlink()
        before = self.state()
        error = self.run_cli("relationships", "--known-conflict", path,
                             "build", "--apply", code=2)["error"]
        self.assertEqual("invalid-conflict", error["code"])
        self.assertEqual(before, self.state())
        applied = self.run_cli("relationships", "build", "--apply")
        self.assertEqual([], applied["operation"]["conflicts"])
        self.assertTrue(applied["applied"])
        self.assertEqual(before[:2], self.state()[:2])

    def test_check_validates_conflict_input(self):
        path = self.conflict({"format": "nope", "conflicts": []})
        error = self.run_cli("relationships", "--known-conflict", path, "check", code=2)["error"]
        self.assertEqual("invalid-conflict", error["code"])


if __name__ == "__main__":
    unittest.main()
