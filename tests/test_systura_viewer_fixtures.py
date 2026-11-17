"""Fixture contracts through real CLI reads, without mocks."""

from tests.systura_fixtures import RepoFixture, tree_state
from tests.systura_viewer_fixtures import (
    LARGE_REVISION, commit_retained_occurrences, exploration_model,
    stage_exploration_changes, stage_freshness_changes, write_known_conflict,
)


class ExplorationFixtureTests(RepoFixture):
    def setUp(self):
        super().setUp()
        self.records = exploration_model()
        self.head = self.repo.commit("exploration model", self.records)

    def test_facets_parallel_edges_cycle_and_isolation(self):
        before = tree_state(self.repo.root)
        graph = self.repo.cli("graph", "--state", "head")
        nodes = {node["id"]: node for node in graph["nodes"]}
        self.assertEqual({"ex", "other"}, {node["entity"] for node in nodes.values()})
        self.assertEqual({"requirements", "decisions", "qualities"},
                         {node["type"] for node in nodes.values()})
        self.assertEqual("retired", nodes["R8"]["lifecycle"])
        # R8 is excluded by both entity=ex and lifecycle=active.
        self.assertNotEqual("ex", nodes["R8"]["entity"])
        self.assertEqual("Isolated beacon", nodes["R9"]["title"])
        isolated = self.repo.cli("node", "R9", "--state", "head")
        self.assertEqual(([], []), (isolated["incoming"], isolated["outgoing"]))
        detail = self.repo.cli("node", "D1", "--state", "head")
        self.assertEqual({("depends-on", "D0"), ("related-to", "D0"),
                          ("addresses", "R1")},
                         {(edge["kind"], edge["target"]) for edge in detail["outgoing"]})
        self.assertEqual([("D0", "depends-on", "D1")],
                         [(edge["source"], edge["kind"], edge["target"])
                          for edge in detail["incoming"]])
        child = self.repo.cli("node", "R2", "--state", "head")
        self.assertEqual(("R2", "refines", "R1", False, None),
                         tuple(child["outgoing"][0][key] for key in
                               ("source", "kind", "target", "reviewable", "pin")))
        self.assertEqual(before, tree_state(self.repo.root))
        self.assertEqual(self.head, self.repo.git("rev-parse", "HEAD"))

    def test_pending_states_and_committed_state_are_distinct(self):
        stage_exploration_changes(self.repo, self.records)
        before = tree_state(self.repo.root)
        working = self.repo.cli("graph", "--state", "working")
        committed = self.repo.cli("graph", "--state", "head")
        nodes = {node["id"]: node for node in working["nodes"]}
        self.assertEqual(["index"], nodes["R1"]["pending_states"])
        self.assertEqual({"index", "working"}, set(nodes["D1"]["pending_states"]))
        self.assertEqual(["working"], nodes["NEW"]["pending_states"])
        self.assertIsNone(nodes["NEW"]["committed_reference"])
        self.assertIsNone(nodes["NEW"]["committed_revision"])
        self.assertEqual(5, sum(not node["pending_states"] for node in nodes.values()))
        self.assertEqual(set(self.records) - {"NEW"},
                         {node["id"] for node in committed["nodes"]})
        # HEAD content still reports pending worktree/index observations.
        self.assertEqual({ident: node["pending_states"] for ident, node in nodes.items()
                          if ident != "NEW"},
                         {node["id"]: node["pending_states"] for node in committed["nodes"]})
        for state, text in (("working", "Working decision text."), ("head", "Text.")):
            detail = self.repo.cli("node", "D1", "--content", "--state", state)
            self.assertEqual(state, detail["state"])
            self.assertIn(text, detail["content"])
            self.assertEqual(self.head, detail["head"])
        self.assertEqual(before, tree_state(self.repo.root))
        self.assertEqual(self.head, self.repo.git("rev-parse", "HEAD"))


class FreshnessFixtureTests(RepoFixture):
    def setUp(self):
        super().setUp()
        self.records = stage_freshness_changes(self.repo)

    def test_one_observation_has_all_statuses_and_only_direct_staleness(self):
        before = tree_state(self.repo.root)
        head = self.repo.git("rev-parse", "HEAD")
        for state in ("working", "head"):
            with self.subTest(state=state):
                result = self.repo.cli("status", "--all", "--state", state)
                entries = result["dependencies"] + result["addresses"]
                self.assertEqual({("B", "A"): "stale", ("C", "B"): "fresh",
                                  ("U", "A"): "unassessed", ("S", "P"): "pending"},
                                 {(e["source"], e["target"]): e["status"] for e in entries})
                self.assertEqual(state, result["state"])
                self.assertEqual(head, result["head"])
                self.assertEqual(["P"], result["pending"])
                self.assertEqual(["incomplete-pin"],
                                 [d["code"] for d in result["diagnostics"]])
        self.assertEqual(before, tree_state(self.repo.root))
        self.assertEqual(head, self.repo.git("rev-parse", "HEAD"))

    def test_unavailable_pin_fails_the_whole_stream_with_edge_identity(self):
        self.records["B"]["links"] = [("Depends on", "A@99", "A")]
        self.repo.write(self.records)
        before = tree_state(self.repo.root)
        result = self.repo.cli("status", "--all", code=2)
        self.assertEqual("revision-unavailable", result["error"]["code"])
        self.assertEqual(("B", "depends-on", "A"),
                         tuple(result["error"]["detail"][k]
                               for k in ("source", "kind", "target")))
        self.assertNotIn("dependencies", result)
        self.assertNotIn("addresses", result)
        self.assertEqual(before, tree_state(self.repo.root))

    def test_malformed_working_pin_blocks_head_and_retained_reads(self):
        self.records["B"]["links"] = [("Depends on", "A@x", "A")]
        self.repo.write(self.records)
        before = tree_state(self.repo.root)
        reads = [(op, "--state", state) for op in ("graph", "validate")
                 for state in ("working", "head")]
        reads += [("status", "--all", "--state", "head"),
                  ("node", "B", "--state", "head"), ("history", "A"),
                  ("resolve", "A@1", "--content")]
        for args in reads:
            with self.subTest(args=args):
                result = self.repo.cli(*args, code=2)
                self.assertEqual("invalid-catalog", result["error"]["code"])
                self.assertEqual("working", result["state"])
        self.assertEqual(before, tree_state(self.repo.root))


class RetainedFixtureTests(RepoFixture):
    def test_occurrences_keep_exact_large_revision_content_and_all_commits(self):
        pre, first, second, repeated = commit_retained_occurrences(self.repo)
        before = tree_state(self.repo.root)
        history = self.repo.cli("history", "A")
        resolved = self.repo.cli("resolve", "--content", "--", f"A@{LARGE_REVISION}")
        self.assertEqual([pre], history["pre_numbering_commits"])
        for result, scope in ((history, "history"), (resolved, "resolve")):
            self.assertEqual(("retained", scope), (result["state"], result["scope"]))
            self.assertEqual([LARGE_REVISION, LARGE_REVISION],
                             [o["revision"] for o in result["occurrences"]])
            self.assertEqual(sorted([[first], sorted([second, repeated])]),
                             sorted(o["commits"] for o in result["occurrences"]))
        for occurrence in resolved["occurrences"]:
            expected = "First literal basis." if first in occurrence["commits"] else "Second literal basis."
            self.assertEqual(f"# A A\n\nRevision: {LARGE_REVISION}\n\n{expected}\n",
                             occurrence["content"])
        node = self.repo.cli("node", "A")
        self.assertEqual(LARGE_REVISION, node["node"]["committed_revision"])
        status = self.repo.cli("status", "B")
        self.assertEqual(LARGE_REVISION, status["dependencies"][0]["pin"])
        self.assertEqual(before, tree_state(self.repo.root))
        self.assertEqual(repeated, self.repo.git("rev-parse", "HEAD"))

    def test_known_conflict_blocks_retained_and_freshness_not_structure(self):
        *_, head = commit_retained_occurrences(self.repo)
        conflict = write_known_conflict(self.repo.root.parent / "conflicts.json")
        flags = ("--known-conflict", str(conflict))
        before = tree_state(self.repo.root)
        conflict_bytes = conflict.read_bytes()
        for args in (("history", "A"), ("resolve", "--content", f"A@{LARGE_REVISION}"),
                     ("status", "--all"), ("status", "B")):
            with self.subTest(args=args):
                result = self.repo.cli(*flags, *args, code=2)
                self.assertEqual("known-conflict", result["error"]["code"])
                self.assertEqual(("A", LARGE_REVISION),
                                 (result["error"]["detail"]["id"],
                                  result["error"]["detail"]["revision"]))
                self.assertIsNone(result["scope"])
                self.assertNotIn("occurrences", result)
                self.assertNotIn("dependencies", result)
        for args in (("graph",), ("node", "A"), ("validate",)):
            self.repo.cli(*flags, *args)
        self.assertEqual(before, tree_state(self.repo.root))
        self.assertEqual(conflict_bytes, conflict.read_bytes())
        self.assertEqual(head, self.repo.git("rev-parse", "HEAD"))
