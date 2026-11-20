"""Retained-history family (task 012 S2): real Git repositories, subprocess CLI; no mocks."""

import json
from pathlib import Path
import shutil
import subprocess
import sys
import unittest

from tests.systura_fixtures import SCRIPTS, RepoFixture, numbered, tree_state


SCRIPT = SCRIPTS / "systura.py"


class Fixture(RepoFixture):
    def error(self, *args):
        payload = self.repo.cli(*args, code=2)
        self.assertNotIn("occurrences", payload)
        self.assertEqual([], payload["pending"])
        return payload["error"]


class NumberedResolutionTests(Fixture):
    def pinned(self, pin, note="Text."):
        return {"R1": {"title": "Target"}, "R2": {"title": "Other"},
                "D1": {"kind": "decisions", "body": note, "links": [("Addresses", pin, "R1")]}}

    def test_same_number_states_all_returned_with_exact_selection(self):
        first = self.repo.commit("one", self.pinned("R1"))
        second = self.repo.commit("pin", self.pinned("R1@1"))
        third = self.repo.commit("unrelated", {**self.pinned("R1@1"), "R2": {"title": "Other", "body": "Edit."}})
        result = self.repo.cli("resolve", "D1@1")
        self.assertEqual(("retained", "resolve", "read", None), (result["state"], result["scope"],
                                                                result["effect"], result["selector_commit"]))
        occurrences = result["occurrences"]
        by_pin = {o["outgoing"][0]["pin"]: o for o in occurrences}
        self.assertEqual({None: [first], 1: sorted([second, third])},
                         {pin: o["commits"] for pin, o in by_pin.items()})
        self.assertEqual(sorted(o["commits"][0] for o in occurrences), [o["commits"][0] for o in occurrences])
        self.assertNotIn("content", occurrences[0])
        self.assertEqual({"model": "ex", "type": "decisions", "title": "D1", "lifecycle": "active",
                          "location": "systura/decisions/ex/decisions/D1-record.md"}, by_pin[None]["metadata"])
        exact = self.repo.cli("resolve", "D1@1", "--commit", second, "--content")["occurrences"]
        self.assertEqual([[second]], [o["commits"] for o in exact])
        self.assertIn("Addresses: [R1@1", exact[0]["content"])

    def test_grouping_declarations_retain_bytes_and_attribute_failures(self):
        path = "systura/decisions/ex/requirements/R1-record.md"
        self.repo.git("config", "core.autocrlf", "false")
        blobs = {}
        for label in ("Entity", "Model"):
            self.repo.write({"R1": {"body": f"{label}: ex"}})
            source = (f"# R1 R1\r\n\r\nRevision: 1\r\n\r\n{label}: ex\r\n"
                      "\r\n## Subject\r\n\r\nCafé with hard break.  \r\n"
                      "Trailing tab.\t\r\n\r\n  \t").encode("utf-8")
            (self.repo.root / path).write_bytes(source)
            commit = self.repo.commit(label)
            blob = subprocess.run(
                ["git", "-C", str(self.repo.root), "show", f"{commit}:{path}"],
                capture_output=True, check=True).stdout
            self.assertEqual(source, blob)
            blobs[commit] = blob
        for args in (("history", "R1"), ("resolve", "R1@1")):
            occurrences = self.repo.cli(*args, "--content")["occurrences"]
            self.assertEqual(2, len(occurrences))
            self.assertEqual(set(blobs), {o["commits"][0] for o in occurrences})
            for occurrence in occurrences:
                commit = occurrence["commits"][0]
                self.assertEqual(blobs[commit], occurrence["content"].encode("utf-8"))
                self.assertEqual("ex", occurrence["metadata"]["model"])
                exact = self.repo.cli("resolve", "R1@1", "--commit", commit,
                                      "--content")["occurrences"]
                self.assertEqual([occurrence], exact)
        self.repo.write({"R1": {"body": "Model: wrong"}})
        error = self.error("history", "R1")
        self.assertEqual(("invalid-catalog", "working"),
                         (error["code"], error["detail"]["input_state"]))
        self.repo.git("add", "--all")
        error = self.error("history", "R1")
        self.assertEqual("index", error["detail"]["input_state"])
        self.repo.commit("invalid", {"R1": {"body": "Model: wrong"}})
        invalid = self.repo.git("rev-parse", "HEAD")
        self.repo.commit("valid again", {"R1": {"body": "Model: ex"}})
        error = self.error("history", "R1")
        self.assertEqual(("invalid-catalog", "retained", invalid),
                         (error["code"], error["detail"]["input_state"],
                          error["detail"]["commit"]))

    def test_error_codes_remain_distinct(self):
        first = self.repo.commit("one", self.pinned("R1"))
        self.repo.commit("revise", {**self.pinned("R1"), "R1": {"title": "Target", "revision": 2}})
        self.assertEqual("unknown-id", self.error("resolve", "R9@1")["code"])
        self.assertEqual("revision-unavailable", self.error("resolve", "R1@3")["code"])
        self.assertEqual("exact-mismatch", self.error("resolve", "R1@2", "--commit", first)["code"])
        unretained = self.repo.git("commit-tree", self.repo.git("rev-parse", "HEAD^{tree}"), "-m", "loose")
        self.assertEqual("history-unavailable", self.error("resolve", "R1@2", "--commit", unretained)["code"])
        for bad in (first[:12], "HEAD", first.upper()):
            self.assertEqual("usage", self.error("resolve", "R1@1", "--commit", bad)["code"])
        # A SHA-like suffix with a hex letter: an all-digit abbreviation is a valid N.
        for bad in ("R1@01", "R1@0", "R1@1a2b3c4", "R1"):
            self.assertEqual("usage", self.error("resolve", bad)["code"])
        self.assertEqual("usage", self.error("history")["code"])
        self.assertEqual(2, [o["revision"] for o in self.repo.cli("history", "R1")["occurrences"]][-1])

    def test_squash_retains_only_reachable_states(self):
        self.repo.commit("base", self.pinned("R1"))
        self.repo.git("checkout", "-q", "-b", "work")
        intermediate = self.repo.commit("intermediate", self.pinned("R1@1", note="Draft."))
        self.repo.commit("final", self.pinned("R1@1", note="Final."))
        self.repo.git("checkout", "-q", "main")
        self.repo.git("merge", "-q", "--squash", "work")
        squashed = self.repo.commit("squash")
        bodies = lambda: [o["commits"] for o in self.repo.cli("resolve", "D1@1")["occurrences"]]
        self.assertIn([intermediate], bodies())
        self.repo.git("branch", "-q", "-D", "work")
        self.assertNotIn([intermediate], bodies())
        self.assertIn(squashed, sum(bodies(), []))
        # The deleted branch held the only state of the draft: exact selection fails.
        lost = self.error("resolve", "D1@1", "--commit", intermediate)
        self.assertEqual(("history-unavailable", "not-retained"), (lost["code"], lost["detail"]["reason"]))
        # A revision committed only on a deleted branch is unavailable.
        self.repo.git("checkout", "-q", "-b", "abandoned")
        self.repo.commit("revise", {**self.pinned("R1@1", note="Final."),
                                    "R2": {"title": "Other", "revision": 2}})
        self.repo.git("checkout", "-q", "main")
        self.assertEqual(2, self.repo.cli("resolve", "R2@2")["occurrences"][0]["revision"])
        self.repo.git("branch", "-q", "-D", "abandoned")
        self.assertEqual("revision-unavailable", self.error("resolve", "R2@2")["code"])

    def test_cherry_pick_retains_number_in_same_group(self):
        self.repo.commit("base", self.pinned("R1"))
        self.repo.git("checkout", "-q", "-b", "side")
        picked = self.repo.commit("pin", self.pinned("R1@1"))
        self.repo.git("checkout", "-q", "main")
        self.repo.put("README.md", "advance\n")
        self.repo.commit("advance main")
        self.repo.git("cherry-pick", picked)
        copy = self.repo.git("rev-parse", "HEAD")
        groups = self.repo.cli("resolve", "D1@1")["occurrences"]
        self.assertIn(sorted([picked, copy]), [g["commits"] for g in groups])

    def test_rebase_and_merge_keep_unchanged_revision_identity(self):
        self.repo.commit("base", self.pinned("R1"))
        self.repo.git("checkout", "-q", "-b", "side")
        original = self.repo.commit("pin", self.pinned("R1@1"))
        self.repo.git("checkout", "-q", "main")
        self.repo.put("README.md", "advance\n")
        self.repo.commit("advance main")
        self.repo.git("checkout", "-q", "side")
        self.repo.git("rebase", "-q", "main")
        rebased = self.repo.git("rev-parse", "HEAD")
        self.repo.git("checkout", "-q", "main")
        self.repo.git("merge", "-q", "--no-ff", "-m", "merge side", "side")
        merged = self.repo.git("rev-parse", "HEAD")
        self.assertEqual("D1@1", self.repo.cli("current", "D1")["committed_reference"])
        groups = [g["commits"] for g in self.repo.cli("resolve", "D1@1")["occurrences"]]
        pinned = [g for g in groups if rebased in g]
        self.assertEqual(1, len(pinned))
        self.assertIn(merged, pinned[0])
        self.assertNotIn(original, sum(groups, []))


class AdoptionTests(Fixture):
    def unnumbered(self, body="Text."):
        return {"R1": {"revision": None, "body": body}, "R2": {"revision": None}}

    def test_unnumbered_sibling_stays_prehistory_and_mixed_merge_fails(self):
        base = self.repo.commit("pre", self.unnumbered())
        self.repo.git("checkout", "-q", "-b", "sibling")
        sibling = self.repo.commit("sibling edit", self.unnumbered("Later."))
        self.repo.git("checkout", "-q", "main")
        adopted = self.repo.commit("adopt", numbered(R1=1, R2=1))
        history = self.repo.cli("history", "R1")
        self.assertEqual(sorted([base, sibling]), history["pre_numbering_commits"])
        self.assertEqual([[adopted]], [o["commits"] for o in history["occurrences"]])
        self.repo.git("merge", "-q", "--no-commit", "-s", "ours", "sibling")
        self.repo.write({"R1": {"revision": 1}, "R2": {"revision": None}})
        mixed = self.repo.commit("mixed merge")
        self.repo.commit("repair", numbered(R1=1, R2=1))
        error = self.error("history", "R1")
        self.assertEqual(mixed, error["detail"]["commit"])
        self.assertEqual(("invalid-catalog", "retained"), (error["code"], error["detail"]["input_state"]))
        self.repo.git("reset", "-q", "--hard", "HEAD~2")
        self.repo.git("merge", "-q", "--no-commit", "-s", "ours", "sibling")
        merged = self.repo.commit("numbered merge", numbered(R1=1, R2=1))
        self.assertIn(merged, self.repo.cli("resolve", "R1@1")["occurrences"][0]["commits"])

    def test_independent_roots_and_their_numbered_merge(self):
        one = self.repo.commit("root one", numbered(R1=1))
        self.repo.git("checkout", "-q", "--orphan", "other")
        two = self.repo.commit("root two", {"R1": {"revision": 1, "body": "Other."}})
        self.repo.git("checkout", "-q", "main")
        self.repo.git("merge", "-q", "--no-commit", "--allow-unrelated-histories", "-s", "ours", "other")
        merged = self.repo.commit("merge", numbered(R1=1))
        groups = [o["commits"] for o in self.repo.cli("resolve", "R1@1")["occurrences"]]
        self.assertEqual(sorted([sorted([one, merged]), [two]]), sorted(groups))

    def test_catalog_corruption_is_invalid_retained_catalog(self):
        cases = {
            "initial malformed marker": [{"R1": {"revision": "Revision: 01"}}],
            "partial adoption": [{"R1": {"revision": 1}, "R2": {"revision": None}}],
            "removed marker": [numbered(R1=1), {"R1": {"revision": None}}],
            "model disappearance": [numbered(R1=1), "delete"],
        }
        for name, states in cases.items():
            with self.subTest(name):
                self.setUp()
                for state in states:
                    if state == "delete":
                        shutil.rmtree(self.repo.root / "systura")
                        self.repo.put("README.md", "x\n")
                        last = self.repo.commit(name)
                    else:
                        last = self.repo.commit(name, state)
                self.repo.commit("repair", numbered(R1=1))
                error = self.error("history", "R1")
                self.assertEqual(("invalid-catalog", "retained", last),
                                 (error["code"], error["detail"]["input_state"], error["detail"]["commit"]))

    def test_incomplete_index_is_not_prehistory(self):
        self.repo.commit("pre", self.unnumbered())
        (self.repo.root / "systura/decisions/ex/requirements/R2-record.md").unlink()
        broken = self.repo.commit("missing definition")
        self.repo.commit("adopt", numbered(R1=1, R2=1))
        self.assertEqual(broken, self.error("history", "R1")["detail"]["commit"])

    def test_prehistory_and_empty_model_are_distinct_from_corruption(self):
        self.repo.put("README.md", "pre-model\n")
        pre_model = self.repo.commit("pre-model")
        self.repo.commit("empty model", {})
        pre = self.repo.commit("unnumbered", self.unnumbered())
        self.repo.commit("adopt", numbered(R1=1, R2=1))
        self.repo.commit("empty numbered model", {})
        self.repo.commit("readopt", numbered(R1=2, R2=1))
        history = self.repo.cli("history", "R1")
        self.assertEqual([pre], history["pre_numbering_commits"])
        self.assertNotIn(pre_model, history["pre_numbering_commits"])
        self.assertEqual([1, 2], [o["revision"] for o in history["occurrences"]])

    def test_unnumbered_only_id_has_empty_numbered_history(self):
        self.repo.git("checkout", "-q", "-b", "old")
        pre = self.repo.commit("pre", {"R3": {"revision": None}})
        self.repo.git("checkout", "-q", "--orphan", "main2")
        self.repo.commit("numbered", numbered(R1=1))
        history = self.repo.cli("history", "R3")
        self.assertEqual(([], [pre]), (history["occurrences"], history["pre_numbering_commits"]))
        self.assertEqual("revision-unavailable", self.error("resolve", "R3@1")["code"])

    def test_exact_commit_selection_returns_each_state_path_after_move(self):
        before = self.repo.commit("one", {"R1": {"revision": 1, "body": "Before move."}})
        after = self.repo.commit("move", {"R1": {"revision": 1, "model": "moved", "body": "After move."}})
        for commit, location, body in (
                (before, "systura/decisions/ex/requirements/R1-record.md", "Before move."),
                (after, "systura/decisions/moved/requirements/R1-record.md", "After move.")):
            occurrences = self.repo.cli("resolve", "R1@1", "--commit", commit, "--content")["occurrences"]
            self.assertEqual([[commit]], [o["commits"] for o in occurrences])
            self.assertEqual(location, occurrences[0]["metadata"]["location"])
            self.assertEqual(f"# R1 R1\n\nRevision: 1\n\n{body}\n", occurrences[0]["content"])
            self.assertEqual(self.repo.git("show", f"{commit}:{location}") + "\n", occurrences[0]["content"])

    def test_historical_move_and_archive_keep_lineage(self):
        active = self.repo.commit("active", numbered(R1=1))
        retired = self.repo.commit("retire", {"R1": {"revision": 2, "archived": True}})
        occurrences = self.repo.cli("history", "R1", "--content")["occurrences"]
        self.assertEqual([("active", "systura/decisions/ex/requirements/R1-record.md", [active]),
                          ("retired", "systura/decisions/ex/requirements/archived/R1-record.md", [retired])],
                         [(o["metadata"]["lifecycle"], o["metadata"]["location"], o["commits"])
                          for o in occurrences])
        self.assertTrue(occurrences[1]["content"].startswith("# R1 R1\n\nRevision: 2\n"))


class AllocationTests(Fixture):
    def test_current_from_definition_despite_higher_side_branch_allocation(self):
        first = self.repo.commit("one", numbered(R1=1, R2=1))
        self.repo.git("checkout", "-q", "-b", "side")
        side = self.repo.commit("side revision", numbered(R1=3, R2=1))
        self.repo.git("checkout", "-q", "main")
        current = self.repo.cli("current", "R1")
        self.assertEqual((1, "R1@1"), (current["committed_revision"], current["committed_reference"]))
        retained = self.repo.cli("history", "R1")["occurrences"]
        self.assertEqual([(1, [first]), (3, [side])],
                         [(o["revision"], o["commits"]) for o in retained])


class ProvenanceTests(Fixture):
    def test_replace_objects_are_ignored(self):
        original = self.repo.commit("one", numbered(R1=1))
        self.repo.git("checkout", "-q", "--orphan", "fake")
        fake = self.repo.commit("fake", {"R1": {"revision": 1, "body": "Forged."}})
        self.repo.git("checkout", "-q", "main")
        self.repo.git("branch", "-q", "-D", "fake")
        self.repo.git("replace", original, fake)
        result = self.repo.cli("resolve", "R1@1", "--content")["occurrences"]
        self.assertEqual([[original]], [o["commits"] for o in result])
        self.assertIn("Text.", result[0]["content"])
        self.assertEqual("history-unavailable", self.error("resolve", "R1@1", "--commit", fake)["code"])

    def test_shallow_and_grafted_history_are_unavailable(self):
        self.repo.commit("one", numbered(R1=1))
        self.repo.commit("two", numbered(R1=2))
        shallow = self.repo.root.parent / "shallow"
        subprocess.run(["git", "clone", "-q", "--depth", "1", f"file://{self.repo.root}", str(shallow)], check=True)
        result = subprocess.run([sys.executable, str(SCRIPT), "--root", str(shallow), "decisions", "review", "history", "R1"],
                                capture_output=True, text=True)
        self.assertEqual(2, result.returncode, result.stdout + result.stderr)
        error = json.loads(result.stdout)["error"]
        self.assertEqual(("history-unavailable", "shallow"), (error["code"], error["detail"]["reason"]))
        grafts = self.repo.root / ".git/info/grafts"
        grafts.parent.mkdir(exist_ok=True)
        grafts.write_text(self.repo.git("rev-parse", "HEAD") + "\n")
        error = self.error("history", "R1")
        self.assertEqual(("history-unavailable", "grafts"), (error["code"], error["detail"]["reason"]))

    def test_missing_retained_object_is_history_unavailable(self):
        self.repo.commit("one", {"R1": {"revision": 1, "body": "Unique old body."}})
        self.repo.commit("two", numbered(R1=2))
        blob = self.repo.git("rev-parse", "HEAD~1:systura/decisions/ex/requirements/R1-record.md")
        (self.repo.root / ".git/objects" / blob[:2] / blob[2:]).unlink()
        self.assertEqual("history-unavailable", self.error("history", "R1")["code"])


class CurrentContextTests(Fixture):
    def setUp(self):
        super().setUp()
        self.first = self.repo.commit("one", numbered(R1=1, R2=1))

    def test_clean_context_has_empty_pending(self):
        result = self.repo.cli("history", "R1")
        self.assertEqual([], result["pending"])
        self.assertEqual("R1@1", self.repo.cli("current", "R1")["committed_reference"])

    def test_staged_only_unrelated_edit_is_pending_without_changing_occurrence(self):
        self.repo.write({"R1": {"revision": 1}, "R2": {"revision": 1, "body": "Staged."}})
        self.repo.git("add", "--all")
        self.repo.write(numbered(R1=1, R2=1))
        result = self.repo.cli("resolve", "R1@1")
        self.assertEqual((["R2"], [[self.first]]), (result["pending"], [o["commits"] for o in result["occurrences"]]))
        node = self.repo.cli("current", "R2", "--state", "working")["node"]
        self.assertEqual((True, ["index"]), (node["pending"], node["pending_states"]))

    def test_pending_union_includes_new_and_deleted_ids(self):
        self.repo.write({"R1": {"revision": 1}, "R3": {"revision": 1}})
        self.repo.git("add", "--all")
        self.repo.write({"R1": {"revision": 1, "body": "Working."}, "R3": {"revision": 1},
                         "R4": {"revision": 1}})
        self.assertEqual(["R1", "R2", "R3", "R4"], self.repo.cli("history", "R1")["pending"])

    def test_current_head_selection_of_uncommitted_id(self):
        self.repo.write({**numbered(R1=1, R2=1), "R5": {"revision": 1}})
        result = self.repo.cli("current", "R5")
        self.assertEqual((None, None, None), (result["node"], result["committed_revision"],
                                              result["committed_reference"]))
        self.assertEqual(("working", 1, None), (result["pending_record"]["record_state"],
                                                result["pending_record"]["revision"],
                                                result["pending_record"]["committed_reference"]))
        working = self.repo.cli("current", "R5", "--state", "working")["node"]
        self.assertEqual(["working"], working["pending_states"])
        self.assertEqual("unknown-id", self.error("current", "R9")["code"])

    def test_invalid_current_context_fails_retained_reads(self):
        self.repo.put("systura/decisions/ex/requirements/R2-record.md", "# R2 R2\n\nRevision: 01\n")
        for args in (("history", "R1"), ("resolve", "R1@1"), ("resolve", "R1@1", "--commit", self.first)):
            error = self.error(*args)
            self.assertEqual(("invalid-catalog", "working"), (error["code"], error["detail"]["input_state"]))
        self.repo.git("add", "--all")
        self.repo.write(numbered(R1=1, R2=1))
        self.assertEqual("index", self.error("history", "R1")["detail"]["input_state"])
        self.repo.git("reset", "-q")
        shutil.rmtree(self.repo.root / "systura")
        error = self.error("history", "R1")
        self.assertEqual(("missing-model", "working"), (error["code"], error["detail"]["input_state"]))

    def test_reads_do_not_mutate_repository(self):
        self.repo.write({"R1": {"revision": 1, "body": "Dirty."}, "R2": {"revision": 1}})
        before = tree_state(self.repo.root)
        for args in (("current", "R1"), ("history", "R1", "--content"), ("resolve", "R1@1")):
            self.repo.cli(*args)
        self.assertEqual(before, tree_state(self.repo.root))


class ActualRepositoryTests(unittest.TestCase):
    def test_actual_repository_resolves_revision_one(self):
        root = Path(__file__).resolve().parents[1]
        result = subprocess.run([sys.executable, str(SCRIPT), "--root", str(root), "decisions", "review", "resolve", "R6@1"],
                                capture_output=True, text=True)
        payload = json.loads(result.stdout)
        if payload.get("error", {}).get("detail", {}).get("input_state") in ("index", "working"):
            self.skipTest("actual repository has invalid uncommitted Systura edits")
        self.assertEqual(0, result.returncode, result.stdout)
        self.assertTrue(payload["occurrences"])
        self.assertTrue(all(o["revision"] == 1 for o in payload["occurrences"]))



if __name__ == "__main__":
    unittest.main()
