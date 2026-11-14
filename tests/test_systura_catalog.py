"""Catalog/grammar family (task 012 S1): real files, real Git, subprocess CLI; no mocks."""

import json
import os
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest

from scripts import systura_catalog as catalog


SCRIPT = Path(__file__).resolve().parents[1] / "scripts" / "systura_relationships.py"


def snapshot(files, symlinks=()):
    return catalog.Snapshot("working", {k: v.encode() for k, v in files.items()}, frozenset(symlinks))


class Model:
    """In-memory definition builder for pure parsing tests."""

    def __init__(self):
        self.files = {}

    def add(self, ident, kind, title, relations="", revision="Revision: 1", archived=False,
            entity="example", body=None):
        sub = "/archived" if archived else ""
        path = f"systura/{entity}/{kind}{sub}/{ident}-record.md"
        marker = f"\n{revision}\n" if revision is not None else ""
        text = body if body is not None else f"# {ident} {title}\n{marker}\n## Subject\n\nText.\n"
        if relations:
            text += "\n## Relationships\n\n" + relations
        self.files[path] = text
        index = f"systura/{'archived/' if archived else ''}{kind}-index.tsv"
        self.files[index] = self.files.get(index, "") + f"{ident}\t{entity}\t{title}\t{path}\n"
        return path

    def parse(self, **kw):
        return catalog.parse_catalog(snapshot(self.files), **kw)


def link(label, token, title, kind, ident, up="../"):
    target = f"{ident}-record.md" if up is None else f"{up}{kind}/{ident}-record.md"
    return f"- {label}: [{token} — {title}]({target})\n"


def base():
    model = Model()
    model.add("R1", "requirements", "Find records")
    model.add("Q1", "qualities", "Context usage")
    model.add("D1", "decisions", "Use index",
              link("Addresses", "R1@1", "Find records", "requirements", "R1")
              + link("Affects", "Q1", "Context usage", "qualities", "Q1"))
    return model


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
        model.add("P1", "requirements", "Parent one", entity="alpha")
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
                  archived=True, entity="beta")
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
        model.files["systura/example/requirements/R7-stray.md"] = "# R7 Stray\n\nRevision: 1\n"
        self.assertInvalid(model, "unindexed")
        model = base()
        model.add("R1", "requirements", "Again", archived=True)
        self.assertInvalid(model, "duplicate ID")
        model = base()
        model.files["systura/requirements-index.tsv"] = "R1\texample\tFind records\tsystura/other/requirements/R1-record.md\n"
        self.assertInvalid(model, "entity/type/archive")
        model = base()
        model.files["systura/requirements-index.tsv"] = "R1\texample\tFind records\n"
        self.assertInvalid(model, "four nonempty")
        model = base()
        model.files["systura/example/requirements/R1-record.md"] = "# R1 Other\n\nRevision: 1\n"
        self.assertInvalid(model, "heading")
        with self.assertRaises(catalog.CatalogError) as caught:
            catalog.parse_catalog(snapshot(base().files, symlinks={"systura/example/requirements/R1-record.md"}))
        self.assertIn("symlink", str(caught.exception))

    def test_fenced_and_prose_pseudo_assertions_are_inert(self):
        model = Model()
        model.add("R1", "requirements", "Find")
        model.add("D1", "decisions", "Use",
                  body="# D1 Use\n\nRevision: 1\n\n```markdown\n## Relationships\n"
                       "- Addresses: [R9@1 — None](../requirements/R9-x.md)\n```\n")
        self.assertEqual((), model.parse().edges)
        model.files["systura/example/decisions/D1-record.md"] += (
            "\n## Relationships\n\n```\n- Addresses: [R1@1 — Find](../requirements/R1-record.md)\n```\n")
        self.assertInvalid(model, "only assertions")

    def test_missing_model_versus_valid_empty_model(self):
        with self.assertRaises(catalog.CatalogError) as caught:
            catalog.parse_catalog(snapshot({}))
        self.assertEqual("missing-model", caught.exception.code)
        empty = catalog.parse_catalog(snapshot({"systura/requirements-index.tsv": ""}))
        self.assertEqual(({}, (), b""), (empty.records, empty.edges, empty.tsv()))


class InitPreparationTests(unittest.TestCase):
    def draft_model(self, indexed=False):
        model = base()
        path = "systura/example/requirements/R5-new.md"
        model.files[path] = "# R5 New thing\n\n## Subject\n\nDraft.\n"
        if indexed:
            model.files["systura/requirements-index.tsv"] += f"R5\texample\tNew thing\t{path}\n"
        return model, path

    def test_ordinary_reads_reject_unnumbered_draft(self):
        for indexed in (False, True):
            model, _ = self.draft_model(indexed)
            with self.assertRaises(catalog.CatalogError):
                model.parse()

    def test_bounded_preparation_yields_complete_valid_proposal(self):
        for indexed in (False, True):
            with self.subTest(indexed=indexed):
                model, path = self.draft_model(indexed)
                proposal = catalog.prepare_init(snapshot(model.files), "R5", path)
                parsed = catalog.parse_catalog(proposal)
                self.assertEqual(1, parsed.records["R5"].revision)
                self.assertEqual(b"# R5 New thing\n\nRevision: 1\n\n## Subject\n\nDraft.\n", proposal.files[path])

    def test_preparation_rejects_extra_draft_and_existing_marker(self):
        model, path = self.draft_model()
        model.files["systura/example/requirements/R6-other.md"] = "# R6 Other\n\nText.\n"
        with self.assertRaises(catalog.CatalogError):
            catalog.prepare_init(snapshot(model.files), "R5", path)
        model, path = self.draft_model()
        model.files[path] = "# R5 New thing\n\nRevision: 01\n"
        with self.assertRaises(catalog.CatalogError):
            catalog.prepare_init(snapshot(model.files), "R5", path)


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
        env = {**os.environ, "GIT_AUTHOR_NAME": "t", "GIT_AUTHOR_EMAIL": "t@t",
               "GIT_COMMITTER_NAME": "t", "GIT_COMMITTER_EMAIL": "t@t"}
        return subprocess.run(["git", *args], cwd=self.root, check=True, env=env,
                              capture_output=True, text=True).stdout

    def write_model(self, model):
        for path, content in model.files.items():
            (self.root / path).parent.mkdir(parents=True, exist_ok=True)
            (self.root / path).write_text(content, encoding="utf-8")

    def cli(self, *args, code=0):
        result = subprocess.run([sys.executable, SCRIPT, "--root", self.root, *args],
                                capture_output=True, text=True)
        self.assertEqual(code, result.returncode, result.stdout + result.stderr)
        return json.loads(result.stdout)

    def tree_state(self):
        return (self.git("status", "--porcelain", "--untracked-files=all"),
                (self.root / ".git/index").read_bytes())

    def test_check_both_states_is_read_only(self):
        before = self.tree_state()
        for state in ("head", "working"):
            result = self.cli("check", "--state", state)
            parsed = base().parse()
            self.assertEqual((state, "relationship-index", "read", [], True),
                             (result["state"], result["scope"], result["effect"],
                              result["pending"], result["index_matches"]))
            self.assertEqual({"node_count": len(parsed.records), "edge_count": len(parsed.edges),
                              "reviewable_count": sum(1 for e in parsed.edges if e.reviewable),
                              "incomplete_count": len(parsed.diagnostics)},
                             {k: result[k] for k in ("node_count", "edge_count", "reviewable_count",
                                                     "incomplete_count")})
            self.assertNotIn("relationships", result)
        self.assertEqual(before, self.tree_state())

    def test_check_rechecks_capture_boundary(self):
        hook = self.root.parent / f"{self.root.name}-hook.sh"
        hook.write_text("#!/bin/sh\nset -e\ngit commit -q --allow-empty -m moved\n")
        hook.chmod(0o755)
        self.addCleanup(hook.unlink)
        env = {**os.environ, "SYSTURA_CAPTURE_HOOK": str(hook), "GIT_AUTHOR_NAME": "t",
               "GIT_AUTHOR_EMAIL": "t@t", "GIT_COMMITTER_NAME": "t", "GIT_COMMITTER_EMAIL": "t@t"}
        result = subprocess.run([sys.executable, SCRIPT, "--root", self.root, "check"],
                                capture_output=True, text=True, env=env)
        self.assertEqual(2, result.returncode, result.stdout + result.stderr)
        payload = json.loads(result.stdout)
        self.assertEqual("capture-race", payload["error"]["code"])
        self.assertNotIn("index_matches", payload)

    def test_index_rows_outside_canonical_locations_are_never_read(self):
        outside = self.root.parent / f"{self.root.name}-R1-outside.md"
        outside.write_text("# R1 Outside\n")
        self.addCleanup(outside.unlink)
        index = next(p for p in catalog.INDEXES if (self.root / p).exists())
        row = f"R1\texample\tOutside\t../{outside.name}\n"
        snapshot = catalog.working_snapshot(self.root)
        (self.root / index).write_text(row)
        captured = catalog.working_snapshot(self.root)
        self.assertNotIn(f"../{outside.name}", captured.files)
        self.assertFalse(any("outside" in str(entry) for entry in captured.inventory))
        self.assertEqual(set(snapshot.files) - set(catalog.INDEXES), set(captured.files) - set(catalog.INDEXES))
        self.assertEqual("invalid-catalog", self.cli("check", code=2)["error"]["code"])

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
        self.assertEqual("usage", self.cli("build", "--apply", code=2)["error"]["code"])

    def test_invalid_working_catalog_fails_with_input_state_and_preserves_index(self):
        decision = self.root / "systura/example/decisions/D1-record.md"
        decision.write_text(decision.read_text().replace("R1@1", "R1@01"))
        prior = (self.root / catalog.RELATIONSHIP_INDEX).read_bytes()
        result = self.cli("build", code=2)
        self.assertEqual(("invalid-catalog", "working"),
                         (result["error"]["code"], result["error"]["detail"]["input_state"]))
        self.assertEqual("D1", result["diagnostics"][0]["source"])
        self.assertEqual(prior, (self.root / catalog.RELATIONSHIP_INDEX).read_bytes())

    def test_staged_only_and_working_edits_are_pending(self):
        decision = self.root / "systura/example/decisions/D1-record.md"
        original = decision.read_text()
        decision.write_text(original.replace("Text.", "Staged text."))
        self.git("add", "-A")
        decision.write_text(original)
        self.assertEqual(["D1"], self.cli("check", "--state", "head")["pending"])
        self.git("reset", "-q")
        self.assertEqual([], self.cli("check")["pending"])
        new = Model()
        new.add("R2", "requirements", "New")
        (self.root / "systura/example/requirements/R2-record.md").write_text(
            new.files["systura/example/requirements/R2-record.md"])
        with (self.root / "systura/requirements-index.tsv").open("a") as stream:
            stream.write(new.files["systura/requirements-index.tsv"])
        self.assertEqual(["R2"], self.cli("check", "--state", "head")["pending"])

    def test_staged_invalid_catalog_fails_whole_command(self):
        stray = self.root / "systura/example/requirements/R7-stray.md"
        stray.write_text("# R7 Stray\n\nRevision: 1\n")
        self.git("add", "-A")
        stray.unlink()
        result = self.cli("check", "--state", "head", code=2)
        self.assertEqual("index", result["error"]["detail"]["input_state"])

    def test_symlinked_definition_is_rejected(self):
        target = self.root / "systura/example/requirements/R1-record.md"
        moved = self.root / "elsewhere.md"
        target.rename(moved)
        target.symlink_to(moved)
        self.assertIn("symlink", self.cli("check", code=2)["error"]["message"])

    def test_usage_and_root_errors_are_json_exit_2(self):
        self.assertEqual("usage", self.cli("check", "--state", "index", code=2)["error"]["code"])
        self.assertEqual("usage", self.cli("build-index", code=2)["error"]["code"])
        result = subprocess.run([sys.executable, SCRIPT, "--root", self.root / "systura", "check"],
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
    """cli.main sorts every diagnostic array by location/line/code/edge (results.md)."""

    def test_main_sorts_diagnostics_with_null_as_empty(self):
        import contextlib
        import io
        from scripts import systura_cli as cli

        def d(location, line, code, source=None):
            return catalog.diagnostic(code, "incomplete", "m", location=location, line=line,
                                      source=source, kind="addresses" if source else None,
                                      target="R1" if source else None)

        unsorted = [d("b.md", 2, "x"), d("a.md", 104, "incomplete-pin", "D11"), d(None, None, "z"),
                    d("a.md", 101, "incomplete-pin", "D11"), d("a.md", 101, "incomplete-pin", "D10"),
                    d("a.md", 102, "incomplete-pin", "D11")]
        out = io.StringIO()
        with contextlib.redirect_stdout(out):
            self.assertEqual(0, cli.main(lambda argv, context: cli.envelope(diagnostics=unsorted), "", []))
        got = [(x["location"], x["line"], x["source"]) for x in json.loads(out.getvalue())["diagnostics"]]
        self.assertEqual([(None, None, None), ("a.md", 101, "D10"), ("a.md", 101, "D11"),
                          ("a.md", 102, "D11"), ("a.md", 104, "D11"), ("b.md", 2, None)], got)


if __name__ == "__main__":
    unittest.main()
