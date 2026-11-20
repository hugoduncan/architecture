"""Catalog/grammar family (task 012 S1): real files, real Git, subprocess CLI; no mocks."""

from tests.systura_fixtures import scoped_args

import json
import os
import shutil
import stat
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest

from scripts import systura_catalog as catalog
from tests.systura_fixtures import Model, base, git_in, link, snapshot, tree_state, write_model


SCRIPT = Path(__file__).resolve().parents[1] / "scripts" / "systura.py"


class GroupingDeclarationTests(unittest.TestCase):
    def model(self, declaration, archived=False):
        model = Model()
        path = model.add("R1", "requirements", "Find", archived=archived,
                         body="# R1 Find\n\nRevision: 1\n\n" + declaration)
        return model, path

    def test_supported_forms_preserve_source(self):
        forms = ["{label}: {value}", "**{label}:** {value}",
                 "**{label}**: {value}"]
        forms += ["- " + form for form in forms]
        forms += ["#" * level + " {label}  \n\n{value}\n\n# Next\nText."
                  for level in range(2, 7)]
        declarations = ["", "Entity: example\nModel: example\nEntity: example"]
        declarations += [form.format(label=label, value=value)
                         for label in ("Entity", "Model") for form in forms
                         for value in ("example", "  `example`\t")]
        for declaration in declarations:
            for archived in (False, True):
                with self.subTest(declaration=declaration, archived=archived):
                    model, path = self.model(declaration, archived)
                    self.assertEqual(model.files[path].encode(), model.parse().records["R1"].body)

    def test_invalid_declarations_have_source_context(self):
        for label in ("Entity", "Model"):
            for value in ("", "Unknown", "Example", "other", "example other",
                          "[example](example)", "``example``", "example # comment"):
                for declaration in (f"{label}: {value}", f"## {label}\n{value}"):
                    with self.subTest(declaration=declaration):
                        model, path = self.model(declaration)
                        with self.assertRaises(catalog.CatalogError) as caught:
                            model.parse()
                        error = caught.exception
                        self.assertEqual("invalid-catalog", error.code)
                        self.assertEqual((path, 5, "working"),
                                         (error.detail["location"], error.detail["line"],
                                          error.detail["input_state"]))
        for declaration in ("## Model\nexample\nextra", "Entity: example\nModel: other",
                            "Entity: other\nModel: other"):
            with self.subTest(declaration=declaration):
                with self.assertRaises(catalog.CatalogError):
                    self.model(declaration)[0].parse()

    def test_prose_and_code_are_not_declarations(self):
        for declaration in ("## Subject\nAn Entity: other is discussed.",
                            "## Entity behavior\nother", "Inline Model: other",
                            "```markdown\nModel: other\n## Entity\nother\n```",
                            "~~~\nEntity: other\n~~~", "    Model: other",
                            "\tEntity: other", "> Model: other\n> ## Entity\n> other"):
            with self.subTest(declaration=declaration):
                self.model(declaration)[0].parse()

    def test_index_path_agreement_is_independent(self):
        model, _ = self.model("Model: example")
        index = "systura/decisions/requirements-index.tsv"
        model.files[index] = model.files[index].replace("\texample\t", "\tother\t")
        with self.assertRaises(catalog.CatalogError) as caught:
            model.parse()
        self.assertEqual(index, caught.exception.detail["location"])

    def test_preparation_and_retained_loaders_enforce_declarations(self):
        from scripts.systura_history import classify

        for value in ("example", "other"):
            for archived in (False, True):
                model, path = self.model(f"Model: {value}", archived)
                source = snapshot(model.files)
                operations = [lambda: catalog.prepare_reindex(source), lambda: classify(source)]
                if not archived:
                    draft = snapshot({path: model.files[path].replace("Revision: 1\n", "")})
                    operations.append(lambda: catalog.prepare_init(draft, "R1", path))
                for operation in operations:
                    with self.subTest(value=value, archived=archived, operation=operation):
                        if value == "example":
                            operation()
                        else:
                            with self.assertRaises(catalog.CatalogError) as caught:
                                operation()
                            self.assertEqual(path, caught.exception.detail["location"])
                self.assertEqual(model.files[path].encode(), source.files[path])


class GrammarTests(unittest.TestCase):
    def assertInvalid(self, model, fragment, **kw):
        with self.assertRaises(catalog.CatalogError) as caught:
            model.parse(**kw)
        self.assertIn(fragment, str(caught.exception))
        self.assertEqual("invalid-catalog", caught.exception.code)
        return caught.exception

    def test_pinned_edges_keep_logical_target_and_pin_separately(self):
        parsed = base().parse()
        addresses = next(e for e in parsed.edges if e.kind == "addresses")
        self.assertEqual(("R1", 1), (addresses.target, addresses.pin))
        self.assertEqual(b"D1\taddresses\tR1\nD1\taffects\tQ1\n", parsed.tsv())
        self.assertEqual((), parsed.diagnostics)

    def test_ids_containing_at_split_at_final_at(self):
        model = Model()
        model.add("R@x", "requirements", "At id")
        model.add("D1", "decisions", "Choice",
                  link("Addresses", "R@x@3", "At id", "requirements", "R@x")
                  + link("Related to", "R@x", "At id", "requirements", "R@x"))
        edges = {(e.kind, e.target, e.pin) for e in model.parse().edges}
        self.assertEqual({("addresses", "R@x", 3), ("related-to", "R@x", None)}, edges)

    def test_unpinned_reviewable_link_is_explicit_incomplete_diagnostic(self):
        model = Model()
        model.add("R1", "requirements", "Find records")
        model.add("D2", "decisions", "Other")
        model.add("D1", "decisions", "Use index",
                  link("Addresses", "R1", "Find records", "requirements", "R1")
                  + link("Depends on", "D2", "Other", "decisions", "D2", up=None))
        parsed = model.parse()
        self.assertEqual([("addresses", "R1"), ("depends-on", "D2")],
                         [(d["kind"], d["target"]) for d in parsed.diagnostics])
        self.assertTrue(all(d["severity"] == "incomplete" for d in parsed.diagnostics))

    def test_revision_markers(self):
        for marker, fragment in (("Revision: 0", "malformed"), ("Revision: -1", "malformed"),
                                 ("Revision: 01", "malformed"), ("Revision: x", "malformed"),
                                 ("revision: 1", "malformed"), (None, "missing")):
            with self.subTest(marker=marker):
                model = Model()
                model.add("R1", "requirements", "Find", revision=marker)
                self.assertInvalid(model, fragment)
        model = Model()
        model.add("R1", "requirements", "Find", body="# R1 Find\n\nRevision: 2\n\nRevision: 3\n")
        self.assertInvalid(model, "duplicate")
        model = Model()
        model.add("R1", "requirements", "Find", body="# R1 Find\nRevision: 2\n")
        self.assertInvalid(model, "misplaced")
        model = Model()
        model.add("R1", "requirements", "Find",
                  body="# R1 Find\n\nRevision: 12\n\n```\nRevision: 3\n```\n")
        self.assertEqual(12, model.parse().records["R1"].revision)

    def test_malformed_pins_and_pins_on_unreviewable_kinds(self):
        for token in ("R1@0", "R1@01", "R1@-1", "R1@x", "R1@"):
            with self.subTest(token=token):
                model = Model()
                model.add("R1", "requirements", "Find")
                model.add("D1", "decisions", "Use", link("Addresses", token, "Find", "requirements", "R1"))
                self.assertInvalid(model, "malformed pin")
        for label in ("Affects", "Related to", "Replaces"):
            with self.subTest(label=label):
                model = Model()
                model.add("Q1", "qualities", "Ctx")
                model.add("D1", "decisions", "Use", link(label, "Q1@1", "Ctx", "qualities", "Q1"))
                self.assertInvalid(model, "does not permit a pin")

    def test_target_and_endpoint_validation(self):
        cases = (
            (link("Addresses", "R9@1", "Find", "requirements", "R1"), "unknown target"),
            (link("Addresses", "R1@1", "Wrong", "requirements", "R1"), "title"),
            (link("Addresses", "R1@1", "Find", "requirements", "R1", up="../../x/"), "path"),
            (link("Affects", "R1", "Find", "requirements", "R1"), "Affects"),
            (link("Unknown kind", "R1", "Find", "requirements", "R1"), "unsupported"),
            (link("Addresses", "R1@1", "Find", "requirements", "R1")
             + link("Addresses", "R1@2", "Find", "requirements", "R1"), "duplicate relationship"),
        )
        for relations, fragment in cases:
            with self.subTest(fragment=fragment):
                model = Model()
                model.add("R1", "requirements", "Find")
                model.add("D1", "decisions", "Use", relations)
                self.assertInvalid(model, fragment)
        model = Model()
        model.add("R1", "requirements", "Find")
        model.add("R2", "requirements", "Other", link("Addresses", "R1@1", "Find", "requirements", "R1", up=None))
        self.assertInvalid(model, "Addresses must link")

    def test_distinct_kinds_to_same_target_are_separate_edges(self):
        model = Model()
        model.add("R1", "requirements", "Find")
        model.add("D1", "decisions", "Use", link("Addresses", "R1@1", "Find", "requirements", "R1")
                  + link("Related to", "R1", "Find", "requirements", "R1"))
        self.assertEqual(2, len(model.parse().edges))

    def test_refines_multiple_parents_across_entities_and_archive(self):
        model = Model()
        model.add("P1", "requirements", "Parent one", model="alpha")
        model.add("P2", "requirements", "Parent two", archived=True)
        model.add("C1", "requirements", "Child",
                  "- Refines: [P1 — Parent one](../../alpha/requirements/P1-record.md)\n"
                  + link("Refines", "P2", "Parent two", "requirements", "archived/P2", up=None))
        self.assertEqual({"P1", "P2"}, {e.target for e in model.parse().edges})

    def test_refines_rejections(self):
        def refines(token="P1"):
            return link("Refines", token, "Parent", "requirements", "P1", up=None)
        model = Model()
        model.add("P1", "requirements", "Parent")
        model.add("C1", "requirements", "Child", refines("P1@1"))
        self.assertInvalid(model, "does not permit a pin")
        model = Model()
        model.add("P1", "requirements", "Parent", refines())
        self.assertInvalid(model, "self-link")
        model = Model()
        model.add("P1", "decisions", "Parent")
        model.add("C1", "requirements", "Child", link("Refines", "P1", "Parent", "decisions", "P1"))
        self.assertInvalid(model, "Refines must link requirements")

    def test_refines_cycle_across_entity_and_archive_is_rejected(self):
        model = Model()
        model.add("A", "requirements", "A", "- Refines: [B — B](../../beta/requirements/archived/B-record.md)\n")
        model.add("B", "requirements", "B", "- Refines: [A — A](../../../example/requirements/A-record.md)\n",
                  archived=True, model="beta")
        error = self.assertInvalid(model, "Refines cycle")
        self.assertEqual("refines", error.detail["kind"])

    def test_dependency_cycles_are_not_refinement_cycles(self):
        model = Model()
        model.add("A", "requirements", "A", link("Depends on", "B@1", "B", "requirements", "B", up=None)
                  + link("Refines", "B", "B", "requirements", "B", up=None))
        model.add("B", "requirements", "B", link("Depends on", "A@1", "A", "requirements", "A", up=None))
        self.assertEqual(3, len(model.parse().edges))

    def test_catalog_identity_rules(self):
        model = base()
        model.files["systura/decisions/example/requirements/R7-stray.md"] = "# R7 Stray\n\nRevision: 1\n"
        self.assertInvalid(model, "unindexed")
        model = base()
        model.add("R1", "requirements", "Again", archived=True)
        self.assertInvalid(model, "duplicate ID")
        model = base()
        model.files["systura/decisions/requirements-index.tsv"] = "R1\texample\tFind records\tsystura/decisions/other/requirements/R1-record.md\n"
        self.assertInvalid(model, "model/type/archive")
        model = base()
        model.files["systura/decisions/requirements-index.tsv"] = "R1\texample\tFind records\n"
        self.assertInvalid(model, "four nonempty")
        model = base()
        model.files["systura/decisions/example/requirements/R1-record.md"] = "# R1 Other\n\nRevision: 1\n"
        self.assertInvalid(model, "heading")
        with self.assertRaises(catalog.CatalogError) as caught:
            catalog.parse_catalog(snapshot(base().files, symlinks={"systura/decisions/example/requirements/R1-record.md"}))
        self.assertIn("symlink", str(caught.exception))

    def test_fenced_and_prose_pseudo_assertions_are_inert(self):
        model = Model()
        model.add("R1", "requirements", "Find")
        model.add("D1", "decisions", "Use",
                  body="# D1 Use\n\nRevision: 1\n\n```markdown\n## Relationships\n"
                       "- Addresses: [R9@1 — None](../requirements/R9-x.md)\n```\n")
        self.assertEqual((), model.parse().edges)
        model.files["systura/decisions/example/decisions/D1-record.md"] += (
            "\n## Relationships\n\n```\n- Addresses: [R1@1 — Find](../requirements/R1-record.md)\n```\n")
        self.assertInvalid(model, "only assertions")

    def test_missing_model_versus_valid_empty_model(self):
        with self.assertRaises(catalog.CatalogError) as caught:
            catalog.parse_catalog(snapshot({}))
        self.assertEqual("missing-model", caught.exception.code)
        empty = catalog.parse_catalog(snapshot({"systura/decisions/requirements-index.tsv": ""}))
        self.assertEqual(({}, (), b""), (empty.records, empty.edges, empty.tsv()))

    def draft_model(self, indexed=False):
        model = base()
        path = "systura/decisions/example/requirements/R5-new.md"
        model.files[path] = "# R5 New thing\n\n## Subject\n\nDraft.\n"
        if indexed:
            model.files["systura/decisions/requirements-index.tsv"] += f"R5\texample\tNew thing\t{path}\n"
        return model, path

    def test_ordinary_reads_reject_unnumbered_draft(self):
        for indexed in (False, True):
            model, _ = self.draft_model(indexed)
            self.assertInvalid(model, "missing revision marker" if indexed else "unindexed definitions")


class GitCliTests(unittest.TestCase):
    """Real temporary repositories exercised through the subprocess CLI."""

    def setUp(self):
        temporary = tempfile.TemporaryDirectory()
        self.addCleanup(temporary.cleanup)
        self.root = Path(temporary.name).resolve()
        self.git("init", "-q")
        self.write_model(base())
        (self.root / catalog.RELATIONSHIP_INDEX).write_bytes(base().parse().tsv())
        self.git("add", "-A")
        self.git("commit", "-qm", "model")

    def git(self, *args):
        return git_in(self.root, *args)

    def write_model(self, model):
        write_model(self.root, model)

    def cli(self, *args, code=0):
        result = subprocess.run([sys.executable, SCRIPT, "--root", self.root, *scoped_args(args, group="relationships")],
                                capture_output=True, text=True)
        self.assertEqual(code, result.returncode, result.stdout + result.stderr)
        return json.loads(result.stdout)

    def test_check_both_states_is_read_only(self):
        before = tree_state(self.root)
        for state in ("head", "working"):
            result = self.cli("check", "--state", state)
            self.assertEqual((state, "relationship-index", "read", [], True),
                             (result["state"], result["scope"], result["effect"],
                              result["pending"], result["index_matches"]))
            self.assertEqual({"node_count": 3, "edge_count": 2, "reviewable_count": 1,
                              "incomplete_count": 0},
                             {k: result[k] for k in ("node_count", "edge_count", "reviewable_count",
                                                     "incomplete_count")})
            self.assertNotIn("relationships", result)
        self.assertEqual(before, tree_state(self.root))

    def test_index_rows_outside_canonical_locations_are_never_read(self):
        # A FIFO outside the worktree: any open/read of it would block, so a prompt
        # `invalid-catalog` shows the non-canonical row path is never read.
        outside = self.root.parent / f"{self.root.name}-R1-outside.md"
        os.mkfifo(outside)
        self.addCleanup(outside.unlink)
        index = next(p for p in catalog.INDEXES if (self.root / p).exists())
        (self.root / index).write_text(f"R1\texample\tOutside\t../{outside.name}\n")
        result = subprocess.run([sys.executable, SCRIPT, "--root", self.root, "decisions", "relationships", "check"],
                                capture_output=True, text=True, timeout=20)
        self.assertEqual(2, result.returncode, result.stdout + result.stderr)
        self.assertEqual("invalid-catalog", json.loads(result.stdout)["error"]["code"])

    def test_check_detects_drift_without_writing(self):
        index = self.root / catalog.RELATIONSHIP_INDEX
        index.write_text("stale\n")
        result = self.cli("check", code=2)
        self.assertEqual("index-drift", result["error"]["code"])
        self.assertEqual(b"stale\n", index.read_bytes())
        self.cli("check", "--state", "head")  # committed TSV still matches
        index.unlink()
        self.assertEqual("index-drift", self.cli("check", code=2)["error"]["code"])

    def test_build_preview_reports_content_and_leaves_prior_bytes(self):
        index = self.root / catalog.RELATIONSHIP_INDEX
        index.write_text("stale\n")
        result = self.cli("build")
        self.assertEqual(("preview", [catalog.RELATIONSHIP_INDEX], False),
                         (result["effect"], result["changed"], result["applied"]))
        self.assertNotIn("relationships", result)
        self.assertIn("+D1\taddresses\tR1\n", result["diffs"][catalog.RELATIONSHIP_INDEX])
        self.assertEqual(b"stale\n", index.read_bytes())
        index.unlink()
        self.assertEqual([catalog.RELATIONSHIP_INDEX], self.cli("build")["changed"])
        self.assertFalse(index.exists())
        applied = self.cli("build", "--apply")
        self.assertEqual(("write", True), (applied["effect"], applied["applied"]))
        self.assertEqual(b"D1\taddresses\tR1\nD1\taffects\tQ1\n", index.read_bytes())

    def test_invalid_working_catalog_fails_with_input_state_and_preserves_index(self):
        decision = self.root / "systura/decisions/example/decisions/D1-record.md"
        decision.write_text(decision.read_text().replace("R1@1", "R1@01"))
        prior = (self.root / catalog.RELATIONSHIP_INDEX).read_bytes()
        result = self.cli("build", code=2)
        self.assertEqual(("invalid-catalog", "working"),
                         (result["error"]["code"], result["error"]["detail"]["input_state"]))
        self.assertEqual("D1", result["diagnostics"][0]["source"])
        self.assertEqual(prior, (self.root / catalog.RELATIONSHIP_INDEX).read_bytes())

    def test_staged_only_and_working_edits_are_pending(self):
        decision = self.root / "systura/decisions/example/decisions/D1-record.md"
        original = decision.read_text()
        decision.write_text(original.replace("Text.", "Staged text."))
        self.git("add", "-A")
        decision.write_text(original)
        self.assertEqual(["D1"], self.cli("check", "--state", "head")["pending"])
        self.git("reset", "-q")
        self.assertEqual([], self.cli("check")["pending"])
        new = Model()
        new.add("R2", "requirements", "New")
        (self.root / "systura/decisions/example/requirements/R2-record.md").write_text(
            new.files["systura/decisions/example/requirements/R2-record.md"])
        with (self.root / "systura/decisions/requirements-index.tsv").open("a") as stream:
            stream.write(new.files["systura/decisions/requirements-index.tsv"])
        self.assertEqual(["R2"], self.cli("check", "--state", "head")["pending"])

    def test_staged_invalid_catalog_fails_whole_command(self):
        stray = self.root / "systura/decisions/example/requirements/R7-stray.md"
        stray.write_text("# R7 Stray\n\nRevision: 1\n")
        self.git("add", "-A")
        stray.unlink()
        result = self.cli("check", "--state", "head", code=2)
        self.assertEqual("index", result["error"]["detail"]["input_state"])

    def test_symlinked_definition_is_rejected(self):
        target = self.root / "systura/decisions/example/requirements/R1-record.md"
        moved = self.root / "elsewhere.md"
        target.rename(moved)
        target.symlink_to(moved)
        self.assertIn("symlink", self.cli("check", code=2)["error"]["message"])

    def test_usage_and_root_errors_are_json_exit_2(self):
        self.assertEqual("usage", self.cli("check", "--state", "index", code=2)["error"]["code"])
        self.assertEqual("usage", self.cli("build-index", code=2)["error"]["code"])
        result = subprocess.run([sys.executable, SCRIPT, "--root", self.root / "systura", "decisions", "relationships", "check"],
                                capture_output=True, text=True)
        self.assertEqual((2, "usage"), (result.returncode, json.loads(result.stdout)["error"]["code"]))


class ActualRepositoryTests(unittest.TestCase):
    def test_adopted_repository_parses_without_writes(self):
        root = SCRIPT.parents[1]

        def state():
            """Working bytes and index entries of the Systura model."""
            git = lambda *args: subprocess.run(["git", *args], cwd=root, capture_output=True,
                                               check=True).stdout
            files = {p: (root / p).read_bytes() for p in
                     git("ls-files", "-co", "--exclude-standard", "--", "systura").decode().splitlines()
                     if (root / p).is_file()}
            return files, git("ls-files", "-s", "--", "systura")

        before = state()
        try:
            parsed = catalog.parse_catalog(catalog.working_snapshot(root))
        except catalog.CatalogError:
            self.skipTest("actual repository has invalid uncommitted Systura edits")
        self.assertEqual(before, state())
        self.assertTrue(parsed.records)
        outstanding = {(e.source, e.kind, e.target) for e in parsed.edges
                       if e.reviewable and e.pin is None}
        self.assertTrue(all(e.pin is None or e.reviewable for e in parsed.edges))
        self.assertTrue(all(d["code"] == "incomplete-pin" for d in parsed.diagnostics))
        self.assertEqual(outstanding, {(d["source"], d["kind"], d["target"]) for d in parsed.diagnostics})


class DiagnosticOrderTests(unittest.TestCase):
    """results.md: diagnostic arrays ordered by location, line, code, then edge."""

    def test_validate_and_check_order_diagnostics_by_location_and_line(self):
        model = Model()
        for ident in ("R1", "R2", "R3"):
            model.add(ident, "requirements", f"Need {ident}")
        # D1 line order (R3, D2, R2) deliberately differs from edge order (R2, R3, D2).
        model.add("D2", "decisions", "Later", link("Addresses", "R2", "Need R2", "requirements", "R2"))
        model.add("D1", "decisions", "Earlier",
                  link("Addresses", "R3", "Need R3", "requirements", "R3")
                  + link("Depends on", "D2", "Later", "decisions", "D2", up=None)
                  + link("Addresses", "R1@1", "Need R1", "requirements", "R1")
                  + link("Addresses", "R2", "Need R2", "requirements", "R2"))
        temporary = tempfile.TemporaryDirectory()
        self.addCleanup(temporary.cleanup)
        root = Path(temporary.name).resolve()
        git_in(root, "init", "-q")
        write_model(root, model)
        (root / catalog.RELATIONSHIP_INDEX).write_bytes(model.parse().tsv())
        git_in(root, "add", "-A")
        git_in(root, "commit", "-qm", "model")
        d1 = "systura/decisions/example/decisions/D1-record.md"
        d2 = "systura/decisions/example/decisions/D2-record.md"
        for group, command in (("review", "validate"), ("relationships", "check")):
            with self.subTest(command=command):
                result = subprocess.run([sys.executable, SCRIPT, "--root", root, "decisions", group, command],
                                        capture_output=True, text=True)
                self.assertEqual(0, result.returncode, result.stdout + result.stderr)
                got = [(d["location"], d["line"], d["code"], d["target"])
                       for d in json.loads(result.stdout)["diagnostics"]]
                self.assertEqual([(d1, "R3"), (d1, "D2"), (d1, "R2"), (d2, "R2")],
                                 [(g[0], g[3]) for g in got])
                self.assertEqual({"incomplete-pin"}, {g[2] for g in got})
                self.assertEqual(sorted(g[1] for g in got[:3]), [g[1] for g in got[:3]])


class WorkingPathTypeTests(unittest.TestCase):
    def test_invalid_model_paths_fail_without_opening_special_files(self):
        cases = (
            ("systura/decisions/example/requirements/R2-record.md", "fifo"),
            ("systura/decisions/example/requirements/R2-record.md", "directory"),
            ("systura/decisions/requirements-index.tsv", "fifo"),
            ("systura/decisions/requirements-index.tsv", "directory"),
            ("systura/decisions/example/requirements", "fifo"),
            ("systura/decisions/example/requirements/archived", "file"),
            ("systura/decisions/example", "file"),
            ("systura/decisions/archived", "file"),
            ("systura/decisions", "file"),
            ("systura", "file"),
        )
        for location, kind in cases:
            with self.subTest(location=location, kind=kind), tempfile.TemporaryDirectory() as temp:
                root = Path(temp)
                git_in(root, "init", "-q")
                write_model(root, base())
                git_in(root, "add", ".")
                git_in(root, "commit", "-qm", "model")
                path = root / location
                if path.is_dir():
                    shutil.rmtree(path)
                elif path.exists():
                    path.unlink()
                path.parent.mkdir(parents=True, exist_ok=True)
                if kind == "fifo":
                    os.mkfifo(path)
                elif kind == "directory":
                    path.mkdir()
                else:
                    path.write_bytes(b"not a directory")
                before = tree_state(root)
                metadata = path.lstat()
                for state in ("head", "working"):
                    for command in ("validate", "graph"):
                        result = subprocess.run(
                            [sys.executable, str(SCRIPT), "--root", str(root),
                             "decisions", "review", command, "--state", state],
                            capture_output=True, text=True, timeout=10)
                        self.assertEqual(2, result.returncode, result.stdout + result.stderr)
                        response = json.loads(result.stdout)
                        self.assertEqual("invalid-catalog", response["error"]["code"])
                        self.assertEqual("working", response["error"]["detail"]["input_state"])
                        self.assertEqual(location, response["error"]["detail"]["location"])
                        self.assertNotIn("nodes", response)
                        self.assertNotIn("edges", response)
                        self.assertEqual(before, tree_state(root))
                        after = path.lstat()
                        self.assertEqual((stat.S_IFMT(metadata.st_mode), metadata.st_ino,
                                          metadata.st_mtime_ns),
                                         (stat.S_IFMT(after.st_mode), after.st_ino, after.st_mtime_ns))


if __name__ == "__main__":
    unittest.main()
