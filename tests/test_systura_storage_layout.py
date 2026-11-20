"""Decisions family migration: real Git, exact bytes, and public CLI results."""

import json
import shutil
from tests.systura_fixtures import scoped_args

import subprocess
import sys

from scripts import systura_capture as capture
from scripts import systura_catalog as catalog
from scripts import systura_history as history
from scripts import systura_publish as publish
from tests.systura_fixtures import RepoFixture, SCRIPTS, tree_state


OLD = "systura"
NEW = "systura/decisions"
OLD_MODEL = "systura"
NEW_MODEL = "systura-decisions-protocol"


class StorageLayoutTests(RepoFixture):
    def write_layout(self, root, model):
        # Each view has the same IDs, revisions, pins and literal definition bytes.
        shutil.rmtree(self.repo.root / "systura", ignore_errors=True)
        rows = {}
        for ident, kind, archive in (("R1", "requirements", ""),
                                     ("R2", "requirements", "archived/"),
                                     ("D1", "decisions", "")):
            path = f"{root}/{model}/{kind}/{archive}{ident}-record.md"
            body = f"# {ident} {ident}\r\n\r\nRevision: 1\r\n\r\nLiteral café.\r\n"
            if ident == "D1":
                body += ("\r\n## Relationships\r\n\r\n"
                         "- Addresses: [R1@1 — R1](../requirements/R1-record.md)\r\n")
            target = self.repo.root / path
            target.parent.mkdir(parents=True, exist_ok=True)
            target.write_bytes(body.encode())
            rows.setdefault(f"{root}/{archive}{kind}-index.tsv", []).append(
                f"{ident}\t{model}\t{ident}\t{path}\n")
        for index, lines in rows.items():
            self.repo.put(index, "".join(lines))
        self.repo.put(f"{root}/relationships-index.tsv", "D1\taddresses\tR1\n")

    def setUp(self):
        super().setUp()
        self.write_layout(OLD, OLD_MODEL)
        self.first = self.repo.commit("old Decisions layout")
        self.original = tree_state(self.repo.root)

    def command(self, script, *args, code=0):
        result = subprocess.run([sys.executable, str(SCRIPTS / script), "--root",
                                 str(self.repo.root), *scoped_args(list(map(str, args)))],
                                capture_output=True, text=True)
        self.assertEqual(code, result.returncode, result.stdout + result.stderr)
        payload = json.loads(result.stdout)
        self.assertEqual("systura/2", payload["format"])
        return payload

    def publish(self, script, *args):
        before = tree_state(self.repo.root)
        self.command(script, *args)
        self.assertEqual(before, tree_state(self.repo.root))
        result = self.command(script, *args, "--apply")
        self.assertEqual(before[1], tree_state(self.repo.root)[1])
        return result

    def test_old_head_index_and_migrated_working_keep_original_metadata(self):
        self.write_layout(NEW, NEW_MODEL)
        for staged, expected in ((False, ["working"]), (True, ["index", "working"])):
            with self.subTest(staged=staged):
                if staged:
                    self.repo.git("add", "--all")
                before = tree_state(self.repo.root)
                for ident in ("D1", "R1", "R2"):
                    working = self.repo.cli("current", ident, "--state", "working")
                    head = self.repo.cli("current", ident, "--state", "head")
                    self.assertEqual(NEW_MODEL, working["node"]["model"])
                    self.assertEqual(OLD_MODEL, head["node"]["model"])
                    self.assertEqual(expected, working["node"]["pending_states"])
                    self.assertEqual(f"{ident}@1", working["committed_reference"])
                    retained = self.repo.cli("resolve", f"{ident}@1", "--content")["occurrences"]
                    self.assertEqual(1, len(retained))
                    item = retained[0]
                    self.assertEqual(OLD_MODEL, item["metadata"]["model"])
                    self.assertEqual(self.original[0][item["metadata"]["location"]],
                                     item["content"].encode())
                for state in ("head", "working"):
                    self.command("systura_relationships.py", "check", "--state", state)
                    graph = self.repo.cli("graph", "--state", state)
                    self.assertEqual(["D1", "R1", "R2"], graph["pending"])
                edge = self.repo.cli("status", "D1")["addresses"][0]
                self.assertEqual(("pending", "match", 1),
                                 (edge["status"], edge["comparison"], edge["pin"]))
                self.assertEqual(before, tree_state(self.repo.root))

    def test_history_preserves_archives_bytes_model_rename_and_tree_cache(self):
        self.write_layout(NEW, NEW_MODEL)
        second = self.repo.commit("move Decisions storage and rename protocol model")
        self.repo.put("unrelated.txt", "No Decisions change.\n")
        third = self.repo.commit("unrelated change")
        before = tree_state(self.repo.root)
        retained = history.load(self.repo.root, third)
        self.assertIs(retained.catalogs[second], retained.catalogs[third])
        self.assertIsNot(retained.catalogs[self.first], retained.catalogs[second])
        for ident in ("D1", "R1", "R2"):
            occurrences = self.repo.cli("history", ident, "--content")["occurrences"]
            self.assertEqual(2, len(occurrences))
            self.assertEqual({OLD_MODEL, NEW_MODEL}, {o["metadata"]["model"] for o in occurrences})
            for item in occurrences:
                self.assertEqual(1, item["revision"])
                self.assertEqual("retired" if ident == "R2" else "active", item["metadata"]["lifecycle"])
                for commit in item["commits"]:
                    exact = self.repo.cli("resolve", f"{ident}@1", "--commit", commit, "--content")
                    self.assertEqual([dict(item, commits=[commit])], exact["occurrences"])
                    original = subprocess.check_output(
                        ["git", "show", f"{commit}:{item['metadata']['location']}"], cwd=self.repo.root)
                    self.assertEqual(original, item["content"].encode())
            self.assertEqual([], self.repo.cli("current", ident)["pending"])
        self.assertEqual("fresh", self.repo.cli("status", "D1")["addresses"][0]["status"])
        self.assertEqual(before, tree_state(self.repo.root))

    def test_current_writes_are_new_only_and_ignore_entities(self):
        # Legacy current state is readable, not a live legacy write mode.
        self.repo.cli("validate")
        before = tree_state(self.repo.root)
        for script, args in (("systura_relationships.py", ("build",)),
                             ("systura_maintain.py", ("reindex", "--non-material")),
                             ("systura_review.py", ("revision", "R1", "--material",
                                                    "--reason", "continuing-requirement"))):
            self.assertEqual("invalid-catalog", self.command(script, *args, code=2)["error"]["code"])
            self.assertEqual(before, tree_state(self.repo.root))
        self.write_layout(NEW, NEW_MODEL)
        self.repo.commit("migrated")
        self.repo.put("systura/entities/requirements-index.tsv", "not Decisions syntax\n")
        self.repo.put("systura/entities/ex/requirements/R1-record.md", "not a Decisions definition\n")
        self.repo.put("systura/entities/notes.md", "[R1](../decisions/systura-decisions-protocol/requirements/R1-record.md)\n")
        (self.repo.root / "systura/entities/link").symlink_to("/no/such/entity")
        self.repo.commit("independent Entities content")
        entities = {p: b for p, b in tree_state(self.repo.root)[0].items() if p.startswith("systura/entities/")}
        self.repo.cli("validate")
        self.repo.cli("history", "R1")
        self.publish("systura_relationships.py", "build")
        self.publish("systura_maintain.py", "reindex", "--non-material")
        destination = f"{NEW}/{NEW_MODEL}/requirements/R1-renamed.md"
        self.publish("systura_maintain.py", "change", "R1", "--path", destination, "--non-material")
        self.assertEqual(entities, {p: b for p, b in tree_state(self.repo.root)[0].items()
                                   if p.startswith("systura/entities/")})
        self.assertTrue((self.repo.root / destination).exists())
        self.assertFalse((self.repo.root / "systura/requirements-index.tsv").exists())
        error = self.command("systura_maintain.py", "change", "R1", "--path",
                             "systura/systura-decisions-protocol/requirements/R1-old.md",
                             "--non-material", code=2)["error"]
        self.assertEqual("invalid-maintenance", error["code"])

    def test_scoped_results_are_identical_without_or_with_malformed_entities(self):
        self.write_layout(NEW, NEW_MODEL)
        head = self.repo.commit("migrated")
        results = []
        decisions = []
        for malformed in (False, True):
            with self.subTest(malformed_entities=malformed):
                self.repo.git("reset", "--hard", head)
                entities = {}
                if malformed:
                    entities = {
                        "systura/entities/requirements-index.tsv": b"invalid catalog\n",
                        "systura/entities/example/model.md": b"\xffinvalid model\n",
                        "systura/entities/example/R1.md": b"# R1\nRevision: invalid\n",
                    }
                    for path, content in entities.items():
                        target = self.repo.root / path
                        target.parent.mkdir(parents=True, exist_ok=True)
                        target.write_bytes(content)
                else:
                    self.assertFalse((self.repo.root / "systura/entities").exists())
                before = tree_state(self.repo.root)
                observed = [self.repo.cli("graph"), self.repo.cli("validate"),
                            self.command("systura_relationships.py", "check")]
                self.assertEqual(before, tree_state(self.repo.root))
                for script, args in (
                    ("systura_relationships.py", ("build",)),
                    ("systura_maintain.py", ("reindex", "--non-material")),
                    ("systura_review.py", ("revision", "R1", "--material",
                                           "--reason", "continuing-requirement")),
                ):
                    preview_state = tree_state(self.repo.root)
                    observed.append(self.command(script, *args))
                    self.assertEqual(preview_state, tree_state(self.repo.root))
                    observed.append(self.command(script, *args, "--apply"))
                after, index = tree_state(self.repo.root)
                self.assertEqual(before[1], index)
                self.assertEqual(head, self.repo.git("rev-parse", "HEAD"))
                self.assertEqual(entities, {p: b for p, b in after.items()
                                            if p.startswith("systura/entities/")})
                self.assertIn(b"Revision: 2", after[f"{NEW}/{NEW_MODEL}/requirements/R1-record.md"])
                results.append(observed)
                decisions.append({p: b for p, b in after.items() if p.startswith(NEW + "/")})
        # The same HEAD and root permit comparison of the complete public results.
        self.assertEqual(results[0], results[1])
        self.assertEqual(decisions[0], decisions[1])

    def test_mixed_roots_fail_in_working_index_head_and_retained_history(self):
        for state in ("working", "index", "head", "retained"):
            with self.subTest(state=state):
                self.repo.git("reset", "--hard", self.first)
                self.repo.git("clean", "-fd")
                # Even an empty second index must not hide a second catalog root.
                self.repo.put(f"{NEW}/requirements-index.tsv", "")
                if state != "working":
                    self.repo.git("add", "--all")
                if state in ("head", "retained"):
                    bad = self.repo.commit("mixed roots")
                if state == "index":
                    (self.repo.root / f"{NEW}/requirements-index.tsv").unlink()
                if state == "retained":
                    self.write_layout(NEW, NEW_MODEL)
                    self.repo.commit("repair current layout")
                before = tree_state(self.repo.root)
                response = self.repo.cli("history", "R1", code=2)
                self.assertEqual("invalid-catalog", response["error"]["code"])
                self.assertEqual(state, response["error"]["detail"]["input_state"])
                self.assertIn("mixed old/new", response["error"]["message"])
                if state == "retained":
                    self.assertEqual(bad, response["error"]["detail"]["commit"])
                self.assertEqual(before, tree_state(self.repo.root))
                self.assertFalse(publish.journal_path(self.repo.root).exists())

    def test_new_index_cannot_reference_old_or_entities_paths(self):
        self.write_layout(NEW, NEW_MODEL)
        index = self.repo.root / f"{NEW}/requirements-index.tsv"
        original = index.read_text()
        for path in ("systura/systura/requirements/R1-record.md",
                     "systura/entities/systura-decisions-protocol/requirements/R1-record.md",
                     f"{NEW}/{NEW_MODEL}/requirements/../../../../outside/R1-record.md"):
            with self.subTest(path=path):
                index.write_text(f"R1\t{NEW_MODEL}\tR1\t{path}\n")
                before = tree_state(self.repo.root)
                self.assertEqual("invalid-catalog", self.repo.cli("validate", code=2)["error"]["code"])
                self.assertEqual(before, tree_state(self.repo.root))
        index.write_text(original)

    def test_family_branch_symlinks_are_not_traversed(self):
        self.write_layout(NEW, NEW_MODEL)
        self.repo.commit("migrated")
        (self.repo.root / "systura/entities").symlink_to(self.repo.root.parent, target_is_directory=True)
        self.repo.git("add", "systura/entities")
        self.repo.cli("validate")
        self.repo.commit("Entities branch is independent")
        self.repo.cli("history", "R1")
        shutil.move(self.repo.root / NEW, self.repo.root.parent / "external-decisions")
        (self.repo.root / NEW).symlink_to(self.repo.root.parent / "external-decisions", target_is_directory=True)
        before = tree_state(self.repo.root)
        error = self.repo.cli("validate", code=2)["error"]
        self.assertEqual(("invalid-catalog", "working", NEW),
                         (error["code"], error["detail"]["input_state"], error["detail"]["location"]))
        self.assertEqual(before, tree_state(self.repo.root))

    def test_staged_migration_stays_pending_when_working_returns_to_old_layout(self):
        self.write_layout(NEW, NEW_MODEL)
        self.repo.git("add", "--all")
        self.write_layout(OLD, OLD_MODEL)
        before = tree_state(self.repo.root)
        current = self.repo.cli("current", "R1", "--state", "working")
        self.assertEqual((OLD_MODEL, ["index"]),
                         (current["node"]["model"], current["node"]["pending_states"]))
        self.assertEqual(["D1", "R1", "R2"], current["pending"])
        self.assertEqual(before, tree_state(self.repo.root))

    def test_legacy_symlink_index_is_rejected_before_history_classification(self):
        path = self.repo.root / "systura/requirements-index.tsv"
        path.unlink()
        path.symlink_to("relationships-index.tsv")
        self.repo.commit("unsafe old index")
        self.write_layout(NEW, NEW_MODEL)
        self.repo.commit("new clean layout")
        before = tree_state(self.repo.root)
        error = self.repo.cli("history", "R1", code=2)["error"]
        self.assertEqual(("invalid-catalog", "retained", "systura/requirements-index.tsv"),
                         (error["code"], error["detail"]["input_state"], error["detail"]["location"]))
        self.assertEqual(before, tree_state(self.repo.root))

    def test_old_catalog_addition_invalidates_capture_and_direct_publication(self):
        self.write_layout(NEW, NEW_MODEL)
        self.repo.commit("migrated")
        self.command("systura_relationships.py", "build")
        before_capture, *_ = capture.read_capture(self.repo.root, self.repo.git("rev-parse", "HEAD"))
        self.repo.put("systura/requirements-index.tsv", "")
        before = tree_state(self.repo.root)
        with self.assertRaises(catalog.CatalogError) as raised:
            capture.recheck(self.repo.root, before_capture)
        self.assertEqual("capture-race", raised.exception.code)
        error = self.command("systura_relationships.py", "build", "--apply", code=2)["error"]
        self.assertEqual("invalid-catalog", error["code"])
        self.assertEqual(before, tree_state(self.repo.root))
        self.assertFalse(publish.journal_path(self.repo.root).exists())

    def test_viewer_adapter_reads_new_working_and_exact_old_occurrence(self):
        from scripts.systura_viewer_process import ReadAdapter

        self.write_layout(NEW, NEW_MODEL)
        adapter = ReadAdapter(self.repo.root)
        self.addCleanup(adapter.close)
        before = tree_state(self.repo.root)
        for state, model in (("head", OLD_MODEL), ("working", NEW_MODEL)):
            graph = adapter.read("graph", state=state)
            self.assertEqual({model}, {node["model"] for node in graph["nodes"]})
            node = adapter.read("node", "R1", state=state)
            self.assertEqual(model, node["node"]["model"])
        exact = adapter.read("resolve", "R1", number="1")["occurrences"][0]
        self.assertEqual([self.first], exact["commits"])
        self.assertEqual(OLD_MODEL, exact["metadata"]["model"])
        self.assertEqual(self.original[0][exact["metadata"]["location"]], exact["content"].encode())
        self.assertEqual(before, tree_state(self.repo.root))

    def test_retained_legacy_model_named_decisions_keeps_its_original_scope(self):
        self.write_layout(OLD, "decisions")
        legacy = self.repo.commit("legacy model named decisions")
        self.repo.cli("validate")
        self.write_layout(NEW, NEW_MODEL)
        self.repo.commit("migrate legacy decisions model")
        item = self.repo.cli("resolve", "R1@1", "--commit", legacy, "--content")["occurrences"][0]
        self.assertEqual("decisions", item["metadata"]["model"])
        self.assertEqual("systura/decisions/requirements/R1-record.md", item["metadata"]["location"])

    def test_indexed_legacy_entities_model_survives_old_head_index_and_history(self):
        self.write_layout(OLD, "entities")
        legacy = self.repo.commit("legacy model named entities")
        original = tree_state(self.repo.root)[0]
        self.repo.cli("validate")
        self.write_layout(NEW, NEW_MODEL)
        for state in ("head", "working"):
            node = self.repo.cli("current", "R1", "--state", state)["node"]
            self.assertEqual("entities" if state == "head" else NEW_MODEL, node["model"])
            self.assertEqual(["working"], node["pending_states"])
        # An unrelated new Entities branch must not become Decisions input.
        self.repo.put("systura/entities/requirements/R1-record.md", "unrelated Entities bytes")
        self.repo.put("systura/entities/requirements/UNINDEXED-record.md", "unindexed Entities bytes")
        self.repo.commit("migrated with independent Entities branch")
        before = tree_state(self.repo.root)
        for ident in ("R1", "R2", "D1"):
            item = self.repo.cli("resolve", f"{ident}@1", "--commit", legacy, "--content")["occurrences"][0]
            self.assertEqual("entities", item["metadata"]["model"])
            self.assertEqual(original[item["metadata"]["location"]], item["content"].encode())
        self.assertEqual(before, tree_state(self.repo.root))

    def test_indexed_legacy_entities_symlink_is_rejected(self):
        self.write_layout(OLD, "entities")
        path = self.repo.root / "systura/entities/requirements/R1-record.md"
        path.unlink()
        path.symlink_to("../../relationships-index.tsv")
        bad = self.repo.commit("unsafe explicitly indexed legacy definition")
        self.write_layout(NEW, NEW_MODEL)
        self.repo.commit("safe migrated state")
        before = tree_state(self.repo.root)
        error = self.repo.cli("history", "R1", code=2)["error"]
        self.assertEqual(("invalid-catalog", "retained", bad),
                         (error["code"], error["detail"]["input_state"], error["detail"]["commit"]))
        self.assertEqual(before, tree_state(self.repo.root))

    def test_new_type_named_models_allow_model_guides(self):
        for model in catalog.KINDS:
            with self.subTest(model=model):
                self.write_layout(NEW, model)
                self.repo.put(f"{NEW}/{model}/INDEX.md", "# Model guide\n")
                self.repo.commit("new model named " + model)
                self.repo.cli("validate")
                self.repo.cli("history", "R1")
                self.publish("systura_maintain.py", "reindex", "--non-material")
                self.assertEqual(model, self.repo.cli("current", "R1")["node"]["model"])

    def test_owned_legacy_entities_model_rejects_unindexed_definitions(self):
        self.write_layout(OLD, "entities")
        self.repo.commit("legacy entities model")
        extra = "systura/entities/requirements/R9-extra.md"
        self.repo.put(extra, "# R9 Extra\n\nRevision: 1\n")
        snapshot = catalog.working_snapshot(self.repo.root)
        for state in ("working", "retained"):
            with self.subTest(state=state):
                with self.assertRaises(catalog.CatalogError) as raised:
                    catalog.parse_catalog(catalog.Snapshot(state, snapshot.files))
                self.assertIn("unindexed", str(raised.exception))
        self.assertEqual("invalid-catalog", self.repo.cli("validate", code=2)["error"]["code"])
        bad = self.repo.commit("unindexed legacy definition")
        self.write_layout(NEW, NEW_MODEL)
        self.repo.commit("migrated")
        error = self.repo.cli("history", "R1", code=2)["error"]
        self.assertEqual(("invalid-catalog", "retained", bad),
                         (error["code"], error["detail"]["input_state"], error["detail"]["commit"]))
        self.assertIn("unindexed", error["message"])

    def test_owned_legacy_entities_extra_symlink_and_unsafe_ancestor_fail(self):
        for location in ("systura/entities/requirements/R9-extra.md",
                         "systura/entities/qualities"):
            with self.subTest(location=location):
                self.repo.git("reset", "--hard", self.first)
                self.repo.git("clean", "-fd")
                self.write_layout(OLD, "entities")
                path = self.repo.root / location
                path.symlink_to("../../relationships-index.tsv")
                self.repo.commit("unsafe legacy model entry")
                self.write_layout(NEW, NEW_MODEL)
                self.repo.commit("migrated safe state")
                error = self.repo.cli("history", "R1", code=2)["error"]
                self.assertEqual(("invalid-catalog", "retained", location),
                                 (error["code"], error["detail"]["input_state"], error["detail"]["location"]))
