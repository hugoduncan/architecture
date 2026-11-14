"""Discovery and graph-export family (task 012 S6, R26/R27): real Git, subprocess CLI; no mocks.

Every assertion reads only the documented JSON on stdout, as an independent
consumer would: no Markdown parsing and no import of the Systura modules.
"""

from pathlib import Path
import hashlib
import tempfile
import unittest

from tests.test_systura_history import Repo


def model():
    """R1 <-refines- R2 (cross-entity-free), D1 addresses/depends, Q1 affected, R9 isolated, R8 retired."""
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


class Fixture(unittest.TestCase):
    def setUp(self):
        temporary = tempfile.TemporaryDirectory()
        self.addCleanup(temporary.cleanup)
        self.repo = Repo(Path(temporary.name) / "repo")

    def read(self, command, *args, scope=None):
        result = self.repo.cli(command, *args)
        self.assertEqual(("systura/1", "read", self.repo.git("rev-parse", "HEAD")),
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

    def fingerprint(self):
        """Bytes of every file plus the raw Git index: reads must not change either."""
        files = {p.relative_to(self.repo.root).as_posix(): hashlib.sha256(p.read_bytes()).hexdigest()
                 for p in sorted(self.repo.root.rglob("*")) if p.is_file() and ".git" not in p.parts}
        return files, (self.repo.root / ".git" / "index").read_bytes()


class GraphExportTests(Fixture):
    def test_complete_graph_reconstructs_nodes_edges_and_locations(self):
        self.repo.commit("model", model())
        before = self.fingerprint()
        result = self.read("graph", scope="complete")
        self.assertEqual(("head", [], ["addresses", "depends-on"]),
                         (result["state"], result["pending"], result["reviewable_kinds"]))
        nodes = {n["id"]: n for n in result["nodes"]}
        self.assertEqual(sorted(nodes), [n["id"] for n in result["nodes"]])
        self.assertEqual({"R1", "R2", "R8", "R9", "Q1", "D0", "D1"}, set(nodes))
        self.assertEqual({"id": "R8", "entity": "ex", "type": "requirements", "title": "Old need",
                          "revision": 1, "lifecycle": "retired",
                          "location": "systura/ex/requirements/archived/R8-record.md",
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
                          ("D1", "related-to", "D0", None, False), ("R2", "refines", "R1", None, False)],
                         edges)
        self.assertEqual([("incomplete-pin", "D1", "R2")],
                         [(d["code"], d["source"], d["target"]) for d in result["diagnostics"]])
        self.assertNotIn("content", result["nodes"][0])
        again = self.repo.cli("graph")
        self.assertEqual(result, again)
        self.assertEqual(before, self.fingerprint())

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
        self.repo.commit("broken", broken)
        error = self.error("graph")
        self.assertEqual(("invalid-catalog", "head"), (error["code"], error["detail"]["input_state"]))
        self.repo.commit("fix", model())
        self.repo.write(broken)
        self.assertEqual("working", self.error("graph")["detail"]["input_state"])

    def test_refines_cycle_and_unknown_endpoint_fail(self):
        cyclic = model()
        cyclic["R1"]["links"] = [("Refines", "R2", "R2")]
        self.repo.commit("cycle", cyclic)
        self.assertEqual("invalid-catalog", self.error("graph")["code"])
        self.assertIn("Refines cycle", self.error("validate")["message"])

    def test_selected_state_never_mixes_pending_content(self):
        self.repo.commit("model", model())
        changed = model()
        changed["R9"] = {"title": "Isolated renamed", "revision": 2}
        changed["R7"] = {"title": "Brand new"}
        self.repo.write(changed)
        self.repo.git("add", "--all")
        staged_only = model()
        staged_only["R9"] = {"title": "Isolated renamed", "revision": 2}
        staged_only["R7"] = {"title": "Brand new"}
        staged_only["Q1"] = {"kind": "qualities", "title": "Speed"}
        self.repo.write(staged_only)
        self.repo.put("systura/ex/qualities/Q1-record.md", "# Q1 Speed\n\nRevision: 1\n\nWorking edit.\n")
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


# Mutations run by SYSTURA_CAPTURE_HOOK between projection and the final recheck.
# R7 is gitignored and unindexed: physical canonical scanning must still notice it.
RACES = {
    "head-moves": "git commit -q --allow-empty -m moved",
    "staged-index-only": "echo x > notes.txt && git add notes.txt",
    "ignored-unindexed-addition": "echo '# R7 New' > systura/ex/requirements/R7-record.md",
    "deletion": "rm systura/ex/requirements/R9-record.md",
    "inode-replacement": ("cp systura/ex/requirements/R9-record.md r9.tmp && "
                          "mv r9.tmp systura/ex/requirements/R9-record.md"),
    "same-size-restored-mtime": (
        "python3 -c \"import os; p='systura/ex/requirements/R9-record.md'; s=os.stat(p); "
        "b=open(p,'rb').read(); open(p,'wb').write(b.replace(b'Text.', b'Txet.')); "
        "os.utime(p, ns=(s.st_atime_ns, s.st_mtime_ns))\""),
}


class CaptureRaceTests(Fixture):
    def hook(self, script):
        path = self.repo.root.parent / "hook.sh"
        path.write_text("#!/bin/sh\nset -e\n" + script + "\n")
        path.chmod(0o755)
        return {"SYSTURA_CAPTURE_HOOK": str(path)}

    def test_snapshot_races_both_states(self):
        for state in ("head", "working"):
            for name, script in RACES.items():
                with self.subTest(state=state, race=name):
                    self.setUp()
                    self.repo.put(".gitignore", "R7-record.md\n")
                    self.repo.commit("model", model())
                    payload = self.repo.cli("graph", "--state", state, code=2, env=self.hook(script))
                    self.assertEqual("capture-race", payload["error"]["code"])
                    self.assertNotIn("nodes", payload)

    def test_noop_hook_succeeds(self):
        self.repo.commit("model", model())
        result = self.repo.cli("graph", env=self.hook("true"))
        self.assertEqual(7, len(result["nodes"]))
