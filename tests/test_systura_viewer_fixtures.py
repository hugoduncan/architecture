"""Fixture contracts through real CLI reads, without mocks."""

from tests.systura_fixtures import RepoFixture, tree_state
from tests.systura_viewer_fixtures import exploration_model, stage_exploration_changes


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
