"""Bounded init-marker authoring family (task 012 S4): real Git, subprocess CLI, no mocks.

Covers init-marker preview/direct apply: revision-1 insertion without prose
change, derived index row and relationship TSV, complete-catalog validation,
already-initialized no-op, new-ID-only rules, staged drafts and conflicts.
"""

import json

from scripts import systura_publish as publish
from tests.systura_fixtures import R1, PinRepository as Repository, tree_state

NEW = "systura/decisions/example/requirements/R5-new-thing.md"
DRAFT = ("# R5 New thing\n\n## Subject\n\nDraft prose.\n\n## Relationships\n\n"
         "- Depends on: [R1 — Find records](R1-record.md)\n")
INDEX = "systura/decisions/requirements-index.tsv"
ROW = f"R5\texample\tNew thing\t{NEW}\n"


class Init(Repository):
    def setUp(self):
        super().setUp()
        self.write(NEW, DRAFT)

    def preview(self, *extra, ident="R5", path=NEW, code=0):
        return self.run_cli(*extra, "init-marker", ident, "--path", path, code=code)

    def apply(self, *extra, ident="R5", path=NEW, code=0):
        return self.run_cli(*extra, "init-marker", ident, "--path", path, "--apply", code=code)

    def assertError(self, code, reason=None, *extra, **kwargs):
        for invoke in (self.preview, self.apply):
            with self.subTest(mode=invoke.__name__):
                state = tree_state(self.root)
                head = self.git("rev-parse", "HEAD")
                error = invoke(*extra, code=2, **kwargs)["error"]
                self.assertEqual((code, reason), (error["code"], error["detail"].get("reason")), error)
                self.assertEqual(state, tree_state(self.root))
                self.assertEqual(head, self.git("rev-parse", "HEAD"))
                self.assertFalse(publish.journal_path(self.root).exists())


class RoundTripTests(Init):
    def test_preview_writes_nothing_and_apply_initializes_revision_one(self):
        index, relationships = self.read(INDEX), self.read("systura/decisions/relationships-index.tsv")
        result = self.preview()
        self.assertEqual(("init-marker", "preview"), (result["scope"], result["effect"]))
        self.assertEqual(sorted([NEW, INDEX, "systura/decisions/relationships-index.tsv"]), result["changed"])
        self.assertEqual({"id": "R5", "path": NEW}, result["operation"]["arguments"])
        self.assertEqual((DRAFT, index), (self.read(NEW), self.read(INDEX)))
        applied = self.apply()
        self.assertEqual(("write", True), (applied["effect"], applied["applied"]))
        self.assertEqual(DRAFT.replace("\n\n## Subject", "\n\nRevision: 1\n\n## Subject", 1), self.read(NEW))
        self.assertIn(ROW, self.read(INDEX))
        self.assertIn("R5\tdepends-on\tR1", self.read("systura/decisions/relationships-index.tsv"))
        self.assertNotEqual(relationships, self.read("systura/decisions/relationships-index.tsv"))
        self.assertFalse(publish.journal_path(self.root).exists())
        current = self.run_cli("current", "R5", "--state", "working")["node"]
        self.assertEqual((1, None, True), (current["revision"], current["committed_revision"], current["pending"]))

    def test_already_initialized_pending_id_is_a_no_op(self):
        result = self.preview()
        self.apply()
        again = self.preview()
        self.assertEqual([], again["changed"])
        self.assertEqual([], self.apply()["changed"])

    def test_preindexed_draft_row_is_accepted(self):
        self.write(INDEX, "".join(sorted(self.read(INDEX).splitlines(True) + [ROW])))
        self.assertEqual(sorted([NEW, "systura/decisions/relationships-index.tsv"]), self.preview()["changed"])

    def test_edit_after_preview_uses_current_draft(self):
        self.preview()
        edited = DRAFT.replace("Draft prose.", "Edited.")
        self.write(NEW, edited)
        self.apply()
        self.assertEqual(edited.replace("\n\n## Subject", "\n\nRevision: 1\n\n## Subject", 1),
                         self.read(NEW))

    def test_direct_apply_without_preview_preserves_git_and_unrelated_bytes(self):
        self.write("unrelated.txt", "staged\n")
        self.git("add", "unrelated.txt")
        self.write("unrelated.txt", "working\n")
        head, index = self.git("rev-parse", "HEAD"), self.git("ls-files", "-s")
        result = self.apply()
        self.assertTrue(result["applied"])
        self.assertIn("R5", result["pending"])
        self.assertEqual(head, self.git("rev-parse", "HEAD"))
        self.assertEqual(index, self.git("ls-files", "-s"))
        self.assertEqual("working\n", self.read("unrelated.txt"))

    def test_obsolete_apply_syntax_preserves_saved_file_and_repository(self):
        saved = self.outside / "init.json"
        saved.write_text(json.dumps(self.preview()))
        content, state = saved.read_bytes(), tree_state(self.root)
        result = self.run_cli("init-marker", "--preview", saved, "--token", "obsolete", code=2)
        self.assertEqual("usage", result["error"]["code"])
        self.assertEqual(state, tree_state(self.root))
        self.assertEqual(content, saved.read_bytes())


class RejectionTests(Init):
    def test_committed_id_is_rejected(self):
        self.assertError("invalid-init", "committed", ident="R1", path=R1)

    def test_retained_identity_is_rejected(self):
        result = self.preview()
        self.apply()
        self.commit()
        self.git("rm", "-q", NEW)
        self.write(INDEX, self.read(INDEX).replace(ROW, ""))
        self.write("systura/decisions/relationships-index.tsv",
                   "".join(l for l in self.read("systura/decisions/relationships-index.tsv").splitlines(True)
                           if not l.startswith("R5\t")))
        self.commit()
        self.write(NEW, DRAFT)
        self.assertError("invalid-init", "retained")

    def test_staged_unnumbered_draft_must_be_unstaged(self):
        self.git("add", NEW)
        self.assertError("invalid-catalog")

    def test_existing_or_malformed_marker_is_not_repaired(self):
        for marker in ("Revision: 2", "Revision: 01", "Revision: 1\n\nRevision: 1"):
            with self.subTest(marker=marker):
                draft = DRAFT.replace("\n\n## Subject", f"\n\n{marker}\n\n## Subject", 1)
                self.write(NEW, draft)
                self.assertError("invalid-catalog")
                self.assertEqual(draft, self.read(NEW))

    def test_mismatched_heading_and_unresolved_reference_fail_before_preview(self):
        self.write(NEW, DRAFT.replace("# R5", "# R6"))
        self.assertError("invalid-catalog")
        self.write(NEW, DRAFT.replace("R1-record.md", "R9-missing.md").replace("R1 —", "R9 —"))
        self.assertError("invalid-catalog")

    def test_second_unindexed_draft_is_rejected(self):
        self.write("systura/decisions/example/requirements/R6-other.md", "# R6 Other\n\nText.\n")
        self.assertError("invalid-catalog")

    def test_any_known_conflict_for_id_blocks(self):
        conflict = self.outside / "conflicts.json"
        conflict.write_text(json.dumps({"format": "systura-conflicts/1", "conflicts": [
            {"id": "R5", "revision": 7, "note": "n"}]}))
        self.assertError("known-conflict", None, "--known-conflict", str(conflict))
        self.assertEqual(DRAFT, self.read(NEW))
