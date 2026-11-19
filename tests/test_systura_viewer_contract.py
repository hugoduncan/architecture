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

    def test_incompatible_error_envelopes_fail_for_every_read_region(self):
        # Validate actual CLI errors as values, without substituting a process or
        # browser response. Error envelopes must never carry successful content.
        before = tree_state(self.repo.root)
        head = self.repo.git('rev-parse', 'HEAD')
        index = self.repo.git('ls-files', '--stage')
        adapter = ReadAdapter(self.repo.root, known_conflicts=[
            self.repo.root.parent / 'absent-contract-conflicts.json'])
        self.addCleanup(adapter.close)
        reads = [('graph', None, {}), ('validate', None, {}),
                 ('status', None, {'all_entries': True}),
                 ('node', 'D1', {}), ('status', 'D1', {}),
                 ('node', 'R1', {'state': 'head'}),
                 ('history', 'R1', {}),
                 ('resolve', 'R1', {'number': str(self.large)})]
        success_fields = {'nodes': [], 'edges': [], 'node': {}, 'content': '',
                          'incoming': [], 'outgoing': [], 'occurrences': [],
                          'pre_numbering_commits': [], 'revision': 1,
                          'dependencies': [], 'addresses': [], 'node_count': 0,
                          'edge_count': 0, 'reviewable_count': 0, 'incomplete_count': 0}
        for operation, ident, options in reads:
            result = adapter.read(operation, ident, **options)
            context = dict(operation=operation, ident=ident,
                           repository=self.repo.root.resolve(), returncode=2,
                           state=options.get('state', 'working'),
                           number=self.large if operation == 'resolve' else None)
            self.assertEqual('invalid-conflict', result['error']['code'])
            self.assertEqual(result, decode(json.dumps(result), **context))
            changes = [*success_fields.items(), ('effect', 'write'),
                       ('format', 'systura/1'), ('scope', operation),
                       ('error', {'code': 'invalid-conflict', 'message': 'bad', 'detail': []})]
            for field, value in changes:
                with self.subTest(operation=operation, ident=ident, field=field):
                    with self.assertRaises(IncompatibleOutput):
                        decode(json.dumps({**result, field: value}), **context)
            with self.subTest(operation=operation, exit_status=True):
                with self.assertRaises(IncompatibleOutput):
                    decode(json.dumps(result), **{**context, 'returncode': 0})
        self.assertEqual(before, tree_state(self.repo.root))
        self.assertEqual(head, self.repo.git('rev-parse', 'HEAD'))
        self.assertEqual(index, self.repo.git('ls-files', '--stage'))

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
        for key, value in (("format", "systura/1"), ("nodes", {}),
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

    def test_model_metadata_and_result_versions(self):
        graph = self.repo.cli("graph", "--state", "working")
        retained = self.repo.cli("history", "R1")
        for payload, operation, ident, select in (
                (graph, "graph", None, lambda p: p["nodes"][0]),
                (retained, "history", "R1", lambda p: p["occurrences"][0]["metadata"])):
            self.assertEqual("systura/2", payload["format"])
            for marker in (None, "systura/1", "systura/999"):
                with self.subTest(operation=operation, marker=marker):
                    with self.assertRaises(IncompatibleOutput):
                        self.check({**payload, "format": marker}, operation, ident)
            for fields in ({}, {"model": None}, {"model": 1}, {"entity": "ex"},
                           {"model": "ex", "entity": "ex"},
                           {"model": "ex", "entity": "other"}):
                changed = copy.deepcopy(payload)
                metadata = select(changed)
                metadata.pop("model")
                metadata.update(fields)
                with self.subTest(operation=operation, fields=fields):
                    with self.assertRaises(IncompatibleOutput):
                        self.check(changed, operation, ident)
            changed = copy.deepcopy(payload)
            select(changed)["extension"] = "An entity is not a model declaration."
            self.check(changed, operation, ident)

    def test_graph_edge_source_must_be_a_node(self):
        valid = self.repo.cli("graph", "--state", "working")
        self.check(valid)
        changed = copy.deepcopy(valid)
        changed["edges"][0]["source"] = "R404"
        with self.assertRaises(IncompatibleOutput):
            self.check(changed)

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


class RetainedContractTests(RepoFixture):
    def setUp(self):
        super().setUp()
        from tests.systura_viewer_fixtures import LARGE_REVISION, commit_retained_occurrences
        self.number = LARGE_REVISION
        self.commits = commit_retained_occurrences(self.repo)

    def checked(self, result, operation, **options):
        return decode(json.dumps(result), operation=operation, repository=self.repo.root.resolve(),
                      ident="A", number=self.number if operation == "resolve" else None,
                      **options)

    def test_real_retained_reads_keep_occurrences_content_and_all_commits(self):
        before = tree_state(self.repo.root)
        for operation, args in (("history", ["A"]),
                                ("resolve", ["--content", f"A@{self.number}"])):
            with self.subTest(operation=operation):
                result = self.repo.cli(operation, *args)
                self.assertIs(result, validate(result, operation, self.repo.root.resolve(), ident="A",
                              number=self.number if operation == "resolve" else None))
                transported = browser_value(self.checked(result, operation))
                self.assertEqual("retained", transported["state"])
                self.assertEqual(operation, transported["scope"])
                self.assertEqual(2, len(transported["occurrences"]))
                self.assertEqual(set(self.commits[1:]),
                                 {c for o in transported["occurrences"] for c in o["commits"]})
                self.assertTrue(all(o["revision"] == str(self.number)
                                    for o in transported["occurrences"]))
                self.assertEqual(sorted([[self.commits[1]], sorted(self.commits[2:])]),
                                 sorted(o["commits"] for o in transported["occurrences"]))
                if operation == "history":
                    self.assertEqual([self.commits[0]], transported["pre_numbering_commits"])
                else:
                    for occurrence in transported["occurrences"]:
                        text = ("First literal basis." if self.commits[1] in occurrence["commits"]
                                else "Second literal basis.")
                        self.assertEqual(f"# A A\n\nRevision: {self.number}\n\n{text}\n",
                                         occurrence["content"])
        self.assertEqual(before, tree_state(self.repo.root))

    def test_retained_required_fields_and_mismatches_fail(self):
        for operation, args in (("history", ["A"]),
                                ("resolve", ["--content", f"A@{self.number}"])):
            result = self.repo.cli(operation, *args)
            for key in result:
                changed = copy.deepcopy(result)
                del changed[key]
                with self.subTest(operation=operation, missing=key), self.assertRaises(IncompatibleOutput):
                    self.checked(changed, operation)
            for key in result["occurrences"][0]:
                changed = copy.deepcopy(result)
                del changed["occurrences"][0][key]
                with self.subTest(operation=operation, occurrence_missing=key), self.assertRaises(IncompatibleOutput):
                    self.checked(changed, operation)
            for key, value in (("id", "B"), ("revision", True), ("commits", []),
                               ("commits", ["bad"]), ("exact_available", "true")):
                changed = copy.deepcopy(result)
                changed["occurrences"][0][key] = value
                with self.subTest(operation=operation, field=key), self.assertRaises(IncompatibleOutput):
                    self.checked(changed, operation)
        result["occurrences"][0]["revision"] = self.number + 1
        with self.assertRaises(IncompatibleOutput):
            self.checked(result, "resolve")

    def test_head_success_requires_requested_state(self):
        for operation, args in (("graph", []), ("node", ["--content", "A"])):
            result = self.repo.cli(operation, "--state", "head", *args)
            self.assertEqual("head", self.checked(result, operation, state="head")["state"])
            with self.assertRaises(IncompatibleOutput):
                self.checked(result, operation)

    def test_catalog_errors_preserve_reported_working_state_for_retained_and_head(self):
        from tests.systura_viewer_fixtures import retained_model
        records = retained_model()
        records["B"]["links"] = [("Depends on", "A@x", "A")]
        self.repo.write(records)
        for operation, args in (("history", ["A"]),
                                ("resolve", ["--content", f"A@{self.number}"]),
                                ("node", ["--state", "head", "--content", "A"])):
            result = self.repo.cli(operation, *args, code=2)
            checked = self.checked(result, operation, returncode=2, state="head")
            self.assertEqual("working", checked["state"])
            self.assertIsNone(checked["scope"])
            self.assertEqual("invalid-catalog", checked["error"]["code"])
            changed = {**result, "scope": operation}
            with self.assertRaises(IncompatibleOutput):
                self.checked(changed, operation, returncode=2, state="head")


class FindingsContractTests(RepoFixture):
    def setUp(self):
        super().setUp()
        from tests.systura_viewer_fixtures import stage_freshness_changes
        self.records = stage_freshness_changes(self.repo)

    def checked(self, result, operation, ident=None, **options):
        return decode(json.dumps(result), operation=operation,
                      repository=self.repo.root.resolve(), ident=ident, **options)

    def test_real_findings_scopes_states_and_statuses(self):
        before = tree_state(self.repo.root)
        head = self.repo.git("rev-parse", "HEAD")
        for state in ("working", "head"):
            for operation, args, ident, scope in (
                    ("validate", [], None, "validate"),
                    ("status", ["--all"], None, "relationship-freshness"),
                    ("status", ["B"], "B", "relationship-freshness")):
                with self.subTest(operation=operation, ident=ident, state=state):
                    result = self.checked(self.repo.cli(operation, "--state", state, *args),
                                          operation, ident, state=state)
                    self.assertEqual(scope, result["scope"])
                    self.assertEqual(state, result["state"])
                    if operation == "validate":
                        self.assertEqual((7, 5, 4, 1), tuple(result[k] for k in
                                         ("node_count", "edge_count", "reviewable_count", "incomplete_count")))
                    elif ident is None:
                        self.assertEqual({("B", "A"): "stale", ("C", "B"): "fresh",
                                          ("U", "A"): "unassessed", ("S", "P"): "pending"},
                                         {(e["source"], e["target"]): e["status"]
                                          for e in result["dependencies"] + result["addresses"]})
                    else:
                        self.assertEqual(["B"], [e["source"] for e in result["dependencies"]])
        self.assertEqual(before, tree_state(self.repo.root))
        self.assertEqual(head, self.repo.git("rev-parse", "HEAD"))

    def test_required_fields_and_invalid_types_are_rejected(self):
        for operation, args in (("validate", []), ("status", ["--all"])):
            result = self.repo.cli(operation, "--state", "working", *args)
            for key in result:
                changed = {**result}
                del changed[key]
                with self.subTest(operation=operation, missing=key), self.assertRaises(IncompatibleOutput):
                    self.checked(changed, operation)
        for key in result["dependencies"][0]:
            changed = copy.deepcopy(result)
            del changed["dependencies"][0][key]
            with self.subTest(missing=key), self.assertRaises(IncompatibleOutput):
                self.checked(changed, "status")
        for key, value in (("source_revision", True), ("target_revision", None),
                           ("target_committed_revision", 0), ("source_pending", 1),
                           ("target_lifecycle", "gone"), ("status", "approved"),
                           ("comparison", "valid"), ("reason", None), ("kind", "addresses")):
            changed = copy.deepcopy(result)
            changed["dependencies"][0][key] = value
            with self.subTest(field=key), self.assertRaises(IncompatibleOutput):
                self.checked(changed, "status")
        counts = self.repo.cli("validate", "--state", "working")
        for value in (True, -1, "7", None):
            with self.subTest(count=value), self.assertRaises(IncompatibleOutput):
                self.checked({**counts, "node_count": value}, "validate")

    def test_status_identity_scope_and_ownership_must_match(self):
        result = self.repo.cli("status", "B")
        for changed, ident in ((result, None), (result, "C"),
                               ({**result, "scope": "status"}, "B")):
            with self.subTest(ident=ident, scope=changed["scope"]), self.assertRaises(IncompatibleOutput):
                self.checked(changed, "status", ident)
        result["dependencies"][0]["source"] = "C"
        with self.assertRaises(IncompatibleOutput):
            self.checked(result, "status", "B")

    def test_catalog_errors_keep_reported_state_and_no_findings(self):
        self.records["B"]["links"] = [("Depends on", "A@x", "A")]
        self.repo.write(self.records)
        for operation, args, ident in (("validate", [], None), ("status", ["--all"], None),
                                       ("status", ["B"], "B")):
            result = self.repo.cli(operation, "--state", "head", *args, code=2)
            checked = self.checked(result, operation, ident, state="head", returncode=2)
            self.assertEqual("working", checked["state"])
            self.assertIsNone(checked["scope"])
            for key, value in (("scope", "validate"), ("dependencies", []), ("node_count", 0)):
                with self.subTest(operation=operation, field=key), self.assertRaises(IncompatibleOutput):
                    self.checked({**result, key: value}, operation, ident, state="head", returncode=2)

    def test_large_status_revisions_and_counts_convert_without_rounding(self):
        from tests.systura_viewer_fixtures import LARGE_REVISION, retained_model
        self.repo.commit("large revisions", retained_model())
        result = browser_value(self.checked(self.repo.cli("status", "B"), "status", "B"))
        entry = result["dependencies"][0]
        for key in ("pin", "target_revision", "target_committed_revision"):
            self.assertEqual(str(LARGE_REVISION), entry[key])
        self.assertIs(entry["target_pending"], False)
        counts = browser_value(self.checked(self.repo.cli("validate", "--state", "working"), "validate"))
        self.assertEqual("2", counts["node_count"])
