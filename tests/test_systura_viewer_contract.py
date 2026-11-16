"""Public process contract and pure validation tests; no mocks."""

import copy
import json
import unittest

from scripts.systura_viewer_contract import IncompatibleOutput, browser_value, decode, validate
from scripts.systura_viewer_process import ReadAdapter
from tests.systura_fixtures import RepoFixture, tree_state


class ViewerContractTests(RepoFixture):
    def setUp(self):
        super().setUp()
        self.large = 10**99 + 7
        self.records = {
            "R1": {"revision": self.large},
            "R2": {"links": [("Refines", "R1", "R1")]},
            "R8": {"archived": True}, "R9": {},
            "D0": {"kind": "decisions"},
            "Q1": {"kind": "qualities"},
            "D1": {"kind": "decisions", "links": [
                ("Addresses", f"R1@{self.large}", "R1"),
                ("Addresses", "R2", "R2"),
                ("Depends on", "D0@1", "D0"),
                ("Related to", "D0", "D0"),
                ("Replaces", "D0", "D0"), ("Affects", "Q1", "Q1")]}}
        self.repo.commit("viewer contract", self.records)
        self.adapter = ReadAdapter(self.repo.root)
        self.addCleanup(self.adapter.close)

    def check(self, payload, operation="graph", ident=None, returncode=0):
        return decode(json.dumps(payload), operation=operation,
                      repository=self.repo.root.resolve(), ident=ident, returncode=returncode)

    def test_real_reads_preserve_all_kinds_content_and_exact_numbers(self):
        before = tree_state(self.repo.root)
        head = self.repo.git("rev-parse", "HEAD")
        graph = self.adapter.read("graph")
        self.assertEqual(6, len({edge["kind"] for edge in graph["edges"]}))
        detail = self.adapter.read("node", "R1")
        self.assertEqual("node", detail["scope"])
        self.assertEqual("complete", graph["scope"])
        self.assertEqual(head.strip(), detail["head"])
        self.assertEqual(str(self.repo.root.resolve()), detail["repository"])
        self.assertEqual([], detail["outgoing"])
        self.assertEqual({"D1", "R2"}, {e["source"] for e in detail["incoming"]})
        self.assertIsNotNone(detail["node"]["committed_reference"])
        transported = json.loads(json.dumps(browser_value(detail)))
        self.assertEqual(str(self.large), transported["node"]["revision"])
        self.assertEqual(str(self.large), transported["incoming"][0]["pin"])
        self.assertIs(False, transported["node"]["pending"])
        self.assertIn(f"Revision: {self.large}", detail["content"])
        self.assertEqual(before, tree_state(self.repo.root))
        self.assertEqual(head, self.repo.git("rev-parse", "HEAD"))

    def test_pending_new_and_staged_only_nodes(self):
        self.records["R1"]["body"] = "staged change"
        self.repo.write(self.records)
        self.repo.git("add", "--all")
        self.records["R1"].pop("body")
        self.records["NEW"] = {"body": "<script>literal</script>"}
        self.repo.write(self.records)
        graph = self.adapter.read("graph")
        nodes = {n["id"]: n for n in graph["nodes"]}
        self.assertEqual(["index"], nodes["R1"]["pending_states"])
        self.assertIsNone(nodes["NEW"]["committed_reference"])
        self.assertEqual("retired", nodes["R8"]["lifecycle"])
        self.assertIn("R9", nodes)
        detail = self.adapter.read("node", "NEW")
        self.assertIn("<script>literal</script>", detail["content"])
        self.assertTrue(detail["node"]["pending"])
        self.assertIsNone(detail["node"]["committed_reference"])

    def test_unknown_identity_remains_a_cli_error(self):
        result = self.check(self.repo.cli("node", "absent", "--content", "--state", "working", code=2),
                            "node", "absent", 2)
        self.assertEqual("unknown-id", result["error"]["code"])

    def test_invalid_envelopes_are_not_empty_results(self):
        valid = self.repo.cli("graph", "--state", "working")
        for key in valid:
            changed = copy.deepcopy(valid)
            del changed[key]
            with self.subTest(missing=key), self.assertRaises(IncompatibleOutput):
                self.check(changed)
        for key, value in (("format", "systura/2"), ("nodes", {}),
                           ("diagnostics", None), ("state", "head"), ("head", "bad")):
            changed = {**valid, key: value}
            with self.subTest(field=key), self.assertRaises(IncompatibleOutput):
                self.check(changed)
        for key, value in (("revision", True), ("revision", 10**100),
                           ("pending", "false"), ("committed_reference", "R1@0")):
            changed = copy.deepcopy(valid)
            changed["nodes"][0][key] = value
            with self.subTest(node_field=key), self.assertRaises(IncompatibleOutput):
                self.check(changed)
        with self.assertRaises(IncompatibleOutput):
            self.check(valid, returncode=1)

    def test_node_identity_and_relationship_ownership_are_checked(self):
        result = self.repo.cli("node", "R1", "--content", "--state", "working")
        with self.assertRaises(IncompatibleOutput):
            self.check(result, "node", "R2")
        result["incoming"][0]["target"] = "R2"
        with self.assertRaises(IncompatibleOutput):
            self.check(result, "node", "R1")


class JsonTransportTests(unittest.TestCase):
    def test_nested_numbers_keep_booleans_and_nulls(self):
        self.assertEqual({"detail": ["9007199254740993", True, None]},
                         browser_value({"detail": [2**53 + 1, True, None]}))

    def test_malformed_json_and_duplicate_keys_fail(self):
        for output in ("{", "NaN", '{"format": 1, "format": 2}', "null", "[]"):
            with self.subTest(output=output), self.assertRaises(IncompatibleOutput):
                decode(output, operation="graph", repository="/tmp")
