"""Discovery and graph-export family (task 012 S6, R26/R27): real Git, subprocess CLI; no mocks.

Every assertion reads only the documented JSON on stdout, as an independent
consumer would: no Markdown parsing and no import of the Systura modules.
"""

import unittest

from tests.systura_fixtures import RepoFixture, tree_state


def model():
    """R1 <-refines- R2 (single model `ex`), D1 addresses/depends, Q1 affected, R9 isolated, R8 retired."""
    return {"R1": {"title": "Parent Need"},
            "R2": {"title": "Child need", "links": [("Refines", "R1", "R1")]},
            "R8": {"title": "Old need", "archived": True},
            "R9": {"title": "Isolated [x]? need"},
            "Q1": {"kind": "qualities", "title": "Speed"},
            "D0": {"kind": "decisions", "title": "Base"},
            "D1": {"kind": "decisions", "title": "Choice", "revision": 2,
                   "links": [("Addresses", "R1@1", "R1"), ("Addresses", "R2", "R2"),
                             ("Depends on", "D0@1", "D0"), ("Related to", "D0", "D0"),
                             ("Affects", "Q1", "Q1")]}}


class Fixture(RepoFixture):
    def read(self, command, *args, scope=None):
        result = self.repo.cli(command, *args)
        self.assertEqual(("systura/2", "read", self.repo.git("rev-parse", "HEAD")),
                         (result["format"], result["effect"], result["head"]))
        self.assertEqual(str(self.repo.root.resolve()), result["repository"])
        self.assertEqual(scope or command, result["scope"])
        for forbidden in ("clean", "approved", "status", "freshness"):
            self.assertNotIn(forbidden, result)
        return result

    def error(self, *args):
        payload = self.repo.cli(*args, code=2)
        for key in ("nodes", "edges", "results", "node"):
            self.assertNotIn(key, payload)
        self.assertEqual([], payload["pending"])
        return payload["error"]



class GraphExportTests(Fixture):
    def test_all_grouping_projections_use_model(self):
        commit = self.repo.commit("model", model())
        for command, args, select in (
                ("current", ["R1"], lambda p: [p["node"]]),
                ("find", ["need"], lambda p: p["results"]),
                ("node", ["R8"], lambda p: [p["node"]]),
                ("graph", [], lambda p: p["nodes"]),
                ("history", ["R1"], lambda p: [o["metadata"] for o in p["occurrences"]]),
                ("resolve", ["R1@1"], lambda p: [o["metadata"] for o in p["occurrences"]]),
                ("resolve", ["--content", "--commit", commit, "R1@1"],
                 lambda p: [o["metadata"] for o in p["occurrences"]])):
            with self.subTest(command=command, args=args):
                for metadata in select(self.repo.cli(command, *args)):
                    self.assertEqual("ex", metadata["model"])
                    self.assertNotIn("entity", metadata)
        records = model()
        records["NEW"] = {}
        self.repo.write(records)
        current = self.repo.cli("current", "NEW")
        self.assertIsNone(current["node"])
        self.assertEqual("ex", current["pending_record"]["model"])
        self.assertNotIn("entity", current["pending_record"])

    def test_complete_graph_reconstructs_nodes_edges_and_locations(self):
        records = model()
        records["R3"] = {"title": "Other model need", "model": "other", "links": [("Refines", "R1", "R1")]}
        self.repo.commit("model", records)
        before = tree_state(self.repo.root)
        result = self.read("graph", scope="complete")
        self.assertEqual(("head", [], ["addresses", "depends-on"]),
                         (result["state"], result["pending"], result["reviewable_kinds"]))
        nodes = {n["id"]: n for n in result["nodes"]}
        self.assertEqual(sorted(nodes), [n["id"] for n in result["nodes"]])
        self.assertEqual({"R1", "R2", "R3", "R8", "R9", "Q1", "D0", "D1"}, set(nodes))
        self.assertEqual(("other", "systura/decisions/other/requirements/R3-record.md", "ex"),
                         (nodes["R3"]["model"], nodes["R3"]["location"], nodes["R1"]["model"]))
        self.assertEqual({"id": "R8", "model": "ex", "type": "requirements", "title": "Old need",
                          "revision": 1, "lifecycle": "retired",
                          "location": "systura/decisions/ex/requirements/archived/R8-record.md",
                          "committed_revision": 1, "committed_reference": "R8@1",
                          "pending": False, "pending_states": []}, nodes["R8"])
        self.assertEqual((2, "D1@2", "decisions"), (nodes["D1"]["revision"], nodes["D1"]["committed_reference"],
                                                    nodes["D1"]["type"]))
        for n in nodes.values():
            self.assertTrue((self.repo.root / n["location"]).is_file())
        edges = [(e["source"], e["kind"], e["target"], e["pin"], e["reviewable"]) for e in result["edges"]]
        self.assertEqual(sorted(edges), edges)
        self.assertEqual([("D1", "addresses", "R1", 1, True), ("D1", "addresses", "R2", None, True),
                          ("D1", "affects", "Q1", None, False), ("D1", "depends-on", "D0", 1, True),
                          ("D1", "related-to", "D0", None, False), ("R2", "refines", "R1", None, False),
                          ("R3", "refines", "R1", None, False)],
                         edges)
        self.assertEqual([("incomplete-pin", "D1", "R2")],
                         [(d["code"], d["source"], d["target"]) for d in result["diagnostics"]])
        self.assertNotIn("content", result["nodes"][0])
        again = self.repo.cli("graph")
        self.assertEqual(result, again)
        self.assertEqual(before, tree_state(self.repo.root))

    def test_empty_valid_model_exports_empty_arrays_but_missing_model_fails(self):
        self.repo.commit("empty", {})
        result = self.read("graph", scope="complete")
        self.assertEqual(([], [], []), (result["nodes"], result["edges"], result["pending"]))
        self.assertEqual(0, self.read("validate")["node_count"])
        self.repo.git("rm", "-q", "-r", "systura")
        self.repo.commit("remove model")
        for command in ("graph", "validate", "find", "node"):
            args = (command,) + (("x",) if command in ("find", "node") else ())
            self.assertEqual("missing-model", self.error(*args)["code"])

    def test_invalid_catalog_fails_with_attributed_state(self):
        broken = model()
        broken["D1"]["links"] = [("Addresses", "R1@01", "R1")]
        commands = (("graph",), ("find", "need"), ("node", "R1"))
        self.repo.commit("broken", broken)
        for command in commands:
            error = self.error(*command)
            self.assertEqual(("invalid-catalog", "head"), (error["code"], error["detail"]["input_state"]),
                             command)
        self.repo.commit("fix", model())
        self.repo.write(broken)
        for command in commands:
            error = self.error(*command)
            self.assertEqual(("invalid-catalog", "working"), (error["code"], error["detail"]["input_state"]),
                             command)

    def test_refines_cycle_and_unknown_endpoint_fail(self):
        cyclic = model()
        cyclic["R1"]["links"] = [("Refines", "R2", "R2")]
        self.repo.commit("cycle", cyclic)
        self.assertEqual("invalid-catalog", self.error("graph")["code"])
        self.assertIn("Refines cycle", self.error("validate")["message"])
        self.repo.commit("model", model())
        path = "systura/decisions/ex/decisions/D1-record.md"
        text = (self.repo.root / path).read_text()
        self.repo.put(path, text + "- Depends on: [R7@1 — Ghost](../requirements/R7-record.md)\n")
        self.repo.commit("unknown endpoint")
        for command in ("graph", "validate"):
            error = self.error(command)
            self.assertEqual(("invalid-catalog", "head", "R7"),
                             (error["code"], error["detail"]["input_state"], error["detail"]["target"]))
            self.assertIn("unknown target ID R7", error["message"])

    def test_refines_cycle_after_acyclic_parent_attributes_closing_edge(self):
        self.repo.commit("multiple parents with cycle", {
            "R0": {},
            "R1": {"links": [("Refines", "R0", "R0"), ("Refines", "R2", "R2")]},
            "R2": {"links": [("Refines", "R1", "R1")]},
        })
        before = tree_state(self.repo.root)
        for command in ("validate", "graph"):
            with self.subTest(command=command):
                result = self.repo.cli(command, code=2)
                for key in ("nodes", "edges", "results", "node"):
                    self.assertNotIn(key, result)
                error = result["error"]
                self.assertEqual("invalid-catalog", error["code"])
                self.assertEqual("Refines cycle: R1 -> R2 -> R1", error["message"])
                expected = {"id": "R2", "source": "R2", "kind": "refines", "target": "R1",
                            "location": "systura/decisions/ex/requirements/R2-record.md", "line": 9}
                self.assertEqual("head", error["detail"]["input_state"])
                self.assertEqual(1, len(result["diagnostics"]))
                for key, value in expected.items():
                    self.assertEqual(value, error["detail"][key])
                    self.assertEqual(value, result["diagnostics"][0][key])
                self.assertEqual(error["message"], result["diagnostics"][0]["message"])
                self.assertEqual(before, tree_state(self.repo.root))

    def test_deep_refines_chain_and_cycle_are_read_only(self):
        ids = [f"R{i:04d}" for i in range(1101)]
        records = {ident: {"links": [("Refines", target, target)]}
                   for ident, target in zip(ids, ids[1:])}
        records[ids[-1]] = {}
        self.repo.commit("deep chain", records)
        before = tree_state(self.repo.root)
        result = self.read("validate")
        self.assertEqual((1101, 1100), (result["node_count"], result["edge_count"]))
        graph = self.read("graph", scope="complete")
        self.assertEqual(ids, [node["id"] for node in graph["nodes"]])
        self.assertEqual([(source, "refines", target) for source, target in zip(ids, ids[1:])],
                         [(edge["source"], edge["kind"], edge["target"]) for edge in graph["edges"]])
        self.assertEqual(before, tree_state(self.repo.root))

        records[ids[-1]]["links"] = [("Refines", ids[0], ids[0])]
        self.repo.commit("close deep cycle", records)
        before = tree_state(self.repo.root)
        for command in ("validate", "graph"):
            with self.subTest(command=command):
                error = self.error(command)
                self.assertEqual("invalid-catalog", error["code"])
                self.assertEqual("Refines cycle: " + " -> ".join(ids + [ids[0]]), error["message"])
                detail = error["detail"]
                self.assertEqual(("head", "R1100", "refines", "R0000",
                                  "systura/decisions/ex/requirements/R1100-record.md", 9),
                                 tuple(detail[key] for key in
                                       ("input_state", "source", "kind", "target", "location", "line")))
                self.assertEqual(before, tree_state(self.repo.root))

    def test_selected_state_never_mixes_pending_content(self):
        self.repo.commit("model", model())
        changed = model()
        changed["R9"] = {"title": "Isolated renamed", "revision": 2}
        changed["R7"] = {"title": "Brand new"}
        self.repo.write(changed)
        self.repo.git("add", "--all")
        self.repo.put("systura/decisions/ex/qualities/Q1-record.md", "# Q1 Speed\n\nRevision: 1\n\nWorking edit.\n")
        head = self.read("graph", scope="complete")
        self.assertEqual(["Q1", "R7", "R9"], head["pending"])
        head_nodes = {n["id"]: n for n in head["nodes"]}
        self.assertNotIn("R7", head_nodes)
        self.assertEqual(("Isolated [x]? need", 1, True, ["index", "working"]),
                         tuple(head_nodes["R9"][k] for k in ("title", "revision", "pending", "pending_states")))
        self.assertEqual(["working"], head_nodes["Q1"]["pending_states"])
        working = self.read("graph", "--state", "working", scope="complete")
        self.assertEqual(("working", head["pending"]), (working["state"], working["pending"]))
        new = {n["id"]: n for n in working["nodes"]}["R7"]
        self.assertEqual((1, None, None, True), (new["revision"], new["committed_revision"],
                                                 new["committed_reference"], new["pending"]))
        self.repo.git("checkout", "--", ".")
        self.repo.git("clean", "-fdq")
        self.repo.git("restore", "--worktree", "--source=HEAD", "systura")
        staged = self.read("graph", scope="complete")
        self.assertEqual(["R7", "R9"], staged["pending"])
        self.assertEqual(["index"], {n["id"]: n for n in staged["nodes"]}["R9"]["pending_states"])
        self.assertNotIn("R7", {n["id"] for n in self.read("graph", "--state", "working",
                                                            scope="complete")["nodes"]})


class DiscoveryTests(Fixture):
    def test_title_search_is_literal_casefolded_and_misses_succeed(self):
        self.repo.commit("model", model())
        def ids(query, *args):
            result = self.read("find", query, *args)
            self.assertEqual(("title-substring", query), (result["match"], result["query"]))
            return [n["id"] for n in result["results"]]
        self.assertEqual(["R1", "R2", "R8", "R9"], ids("NEED"))
        self.assertEqual(["R9"], ids("[x]?"))
        self.assertEqual([], ids("n.ed"))
        self.assertEqual([], ids("absent"))
        self.assertEqual(7, len(ids("")))

    def test_exact_id_retrieves_active_retired_isolated_and_unknown_fails(self):
        self.repo.commit("model", model())
        for ident, lifecycle in (("R8", "retired"), ("R9", "active"), ("D1", "active")):
            result = self.read("find", ident, "--id")
            self.assertEqual(("id", [ident], lifecycle),
                             (result["match"], [n["id"] for n in result["results"]],
                              result["results"][0]["lifecycle"]))
        error = self.error("find", "R99", "--id")
        self.assertEqual(("unknown-id", "R99"), (error["code"], error["detail"]["id"]))
        self.assertEqual([], self.read("find", "R99")["results"])

    def test_node_adjacency_both_directions_and_content(self):
        self.repo.commit("model", model())
        r1 = self.read("node", "R1")
        self.assertNotIn("content", r1)
        self.assertEqual([], r1["outgoing"])
        self.assertEqual([("D1", "addresses", 1), ("R2", "refines", None)],
                         [(e["source"], e["kind"], e["pin"]) for e in r1["incoming"]])
        d1 = self.read("node", "D1", "--content")
        self.assertEqual([], d1["incoming"])
        self.assertEqual(["addresses", "addresses", "affects", "depends-on", "related-to"],
                         [e["kind"] for e in d1["outgoing"]])
        self.assertEqual((self.repo.root / d1["node"]["location"]).read_text(), d1["content"])
        self.assertEqual([("incomplete-pin", "R2")], [(d["code"], d["target"]) for d in d1["diagnostics"]])
        isolated = self.read("node", "R9")
        self.assertEqual(([], []), (isolated["incoming"], isolated["outgoing"]))
        self.assertEqual("unknown-id", self.error("node", "R99")["code"])

    def test_pending_new_id_is_absent_from_head_but_found_in_working(self):
        self.repo.commit("model", model())
        self.repo.write({**model(), "R7": {"title": "Brand new"}})
        self.assertEqual(["R7"], self.read("find", "", "--state", "head")["pending"])
        self.assertEqual("unknown-id", self.error("node", "R7")["code"])
        found = self.read("find", "R7", "--id", "--state", "working")["results"][0]
        self.assertEqual((None, True, ["working"]),
                         (found["committed_reference"], found["pending"], found["pending_states"]))


class ValidateAndUsageTests(Fixture):
    def test_validate_counts_and_incomplete_pins(self):
        self.repo.commit("model", model())
        result = self.read("validate")
        self.assertEqual((7, 6, 3, 1), tuple(result[k] for k in ("node_count", "edge_count",
                                                                 "reviewable_count", "incomplete_count")))
        self.assertEqual(["incomplete-pin"], [d["code"] for d in result["diagnostics"]])

    def test_usage_errors_are_structured(self):
        self.repo.commit("model", model())
        for args in (("graph", "--state", "index"), ("graph", "R1"), ("find",), ("node",),
                     ("validate", "--content")):
            self.assertEqual("usage", self.error(*args)["code"])


if __name__ == "__main__":
    unittest.main()

