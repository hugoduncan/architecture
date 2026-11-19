"""Case B: non-material model-label edits in real Git catalogs; no mocks."""

from tests.systura_fixtures import RepoFixture, tree_state


class ModelLabelPreservationTests(RepoFixture):
    def setUp(self):
        super().setUp()
        self.original = {
            "R1": {"body": "Entity: ex"},
            "D1": {"kind": "decisions", "links": [("Addresses", "R1@1", "R1")]},
        }
        self.edited = {**self.original, "R1": {"body": "Model: ex"}}
        self.first = self.repo.commit("legacy declaration", self.original)
        self.path = "systura/ex/requirements/R1-record.md"
        self.legacy = (self.repo.root / self.path).read_text()

    def test_nonmaterial_label_edit_preserves_pending_and_exact_states(self):
        # The matching label change does not change the proposition or revision.
        for stage, working, expected in (
                (False, self.edited, ["working"]),
                (True, self.edited, ["index", "working"]),
                (True, self.original, ["index"])):
            with self.subTest(pending_states=expected):
                self.repo.git("reset", "--hard", self.first)
                self.repo.write(self.edited)
                if stage:
                    self.repo.git("add", "--all")
                self.repo.write(working)
                before = tree_state(self.repo.root)
                current = self.repo.cli("current", "R1", "--state", "working")
                self.assertEqual("R1@1", current["committed_reference"])
                node = current["node"]
                self.assertEqual((1, True, expected),
                                 (node["revision"], node["pending"], node["pending_states"]))
                edge = self.repo.cli("status", "D1")["addresses"][0]
                self.assertEqual(("pending", "match", 1),
                                 (edge["status"], edge["comparison"], edge["pin"]))
                for args in (("history", "R1"), ("resolve", "R1@1")):
                    retained = self.repo.cli(*args, "--content")
                    self.assertEqual(["R1"], retained["pending"])
                    self.assertEqual(self.legacy, retained["occurrences"][0]["content"])
                    self.assertEqual([self.first], retained["occurrences"][0]["commits"])
                self.assertEqual(before, tree_state(self.repo.root))

        second = self.repo.commit("non-material preferred label", self.edited)
        self.assertEqual([], self.repo.cli("current", "R1")["pending"])
        self.assertEqual("fresh", self.repo.cli("status", "D1")["addresses"][0]["status"])
        # Freshness is pin comparison, not approval of the relationship.
        for args in (("history", "R1"), ("resolve", "R1@1")):
            plain = self.repo.cli(*args)["occurrences"]
            full = self.repo.cli(*args, "--content")["occurrences"]
            self.assertEqual(2, len(full))
            self.assertEqual(plain, [{k: v for k, v in o.items() if k != "content"} for o in full])
            self.assertEqual({self.first, second}, {o["commits"][0] for o in full})
            for occurrence in full:
                commit = occurrence["commits"][0]
                self.assertEqual(1, occurrence["revision"])
                self.assertEqual("ex", occurrence["metadata"]["model"])
                self.assertEqual(self.path, occurrence["metadata"]["location"])
                self.assertEqual(self.repo.git("show", f"{commit}:{self.path}") + "\n",
                                 occurrence["content"])
                exact = self.repo.cli("resolve", "R1@1", "--commit", commit, "--content")
                self.assertEqual([occurrence], exact["occurrences"])

    def test_matching_title_index_edit_is_pending_but_inconsistent_edit_fails(self):
        self.repo.write({**self.original, "R1": {"body": "Entity: ex", "title": "Clear title"}})
        current = self.repo.cli("current", "R1", "--state", "working")
        self.assertEqual(("R1@1", ["working"]),
                         (current["committed_reference"], current["node"]["pending_states"]))
        self.repo.git("add", "--all")
        self.assertEqual(["index", "working"],
                         self.repo.cli("current", "R1")["node"]["pending_states"])
        self.repo.put(self.path, self.legacy)
        error = self.repo.cli("current", "R1", code=2)["error"]
        self.assertEqual(("invalid-catalog", "working"),
                         (error["code"], error["detail"]["input_state"]))
