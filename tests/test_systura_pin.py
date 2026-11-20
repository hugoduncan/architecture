"""Pin authoring family (task 012 S4): real Git, subprocess CLI, no mocks.

Covers pin preview/direct apply, explicit affirmation, source classification,
target currency/pending/provenance, known-conflict blocking and the shared
publisher round trip (`prepared_revision_no_double_allocation` pin leg,
`known_conflict_identity_scope` pin leg, `shared_publication_and_recovery`).
"""

import json
from pathlib import Path
import subprocess
import unittest

from scripts import systura_publish as publish
from tests.systura_fixtures import CLEAN, D1, D2, PinRepository, link, pin_model as model, tree_state


class Repository(PinRepository):
    def preview(self, *args, code=0):
        return self.run_cli("pin", *args, code=code)

    def apply(self, *args, code=0):
        return self.run_cli("pin", *args, "--apply", code=code)

    def error(self, *args, code, reason=None):
        for mode in ((), ("--apply",)):
            with self.subTest(mode=mode):
                state = tree_state(self.root)
                head = self.git("rev-parse", "HEAD")
                error = self.run_cli("pin", *args, *mode, code=2)["error"]
                self.assertEqual((code, reason),
                                 (error["code"], error["detail"].get("reason")), error)
                self.assertEqual(state, tree_state(self.root))
                self.assertEqual(head, self.git("rev-parse", "HEAD"))
                self.assertFalse(publish.journal_path(self.root).exists())


class RoundTripTests(Repository):
    def test_preview_writes_nothing_and_apply_pins_only_that_line(self):
        self.write("unrelated.txt", "staged\n")
        self.git("add", "unrelated.txt")
        self.write("unrelated.txt", "working\n")
        state = tree_state(self.root)
        head = self.git("rev-parse", "HEAD")
        original = self.read(D1)
        result = self.preview(*CLEAN)
        self.assertEqual(("pin", "preview", [D1]), (result["scope"], result["effect"], result["changed"]))
        self.assertEqual({"source": "D1", "kind": "depends-on", "target": "D2", "revision": 1,
                          "affirm-reconciled": True, "source-classification": "non-material"},
                         result["operation"]["arguments"])
        self.assertNotIn("request", result)
        self.assertNotIn("token", result)
        self.assertEqual(original, self.read(D1))
        self.assertEqual(state, tree_state(self.root))
        applied = self.apply(*CLEAN)
        self.assertEqual(head, self.git("rev-parse", "HEAD"))
        self.assertEqual("staged", self.git("show", ":unrelated.txt").strip())
        self.assertEqual("working\n", self.read("unrelated.txt"))
        self.assertEqual(("write", True), (applied["effect"], applied["applied"]))
        self.assertEqual(original.replace("[D2 — Store]", "[D2@1 — Store]"), self.read(D1))
        self.assertFalse(publish.journal_path(self.root).exists())
        status = self.run_cli("status", "D1")
        self.assertEqual("pending", status["dependencies"][0]["status"])
        self.assertEqual(1, status["dependencies"][0]["pin"])
        self.assertEqual([], self.apply(*CLEAN)["changed"])

    def test_repinning_same_revision_is_a_repeatable_no_op(self):
        args = ("D1", "addresses", "R1", "--revision", "1", "--affirm-reconciled",
                "--source-classification", "non-material")
        self.apply(*args)
        self.commit()
        noop = self.preview(*args)
        self.assertEqual([], noop["changed"])
        self.assertEqual([], self.apply(*args)["changed"])

    def test_pending_non_material_source_edit_is_pinned_as_reviewed(self):
        edited = self.read(D1).replace("Text.", "Edited prose.")
        self.assertNotEqual(edited, self.read(D1))
        self.write(D1, edited)
        result = self.preview(*CLEAN)
        self.assertEqual([D1], result["changed"])
        self.apply(*CLEAN)
        self.assertEqual(edited.replace("[D2 — Store]", "[D2@1 — Store]"), self.read(D1))
        self.assertIn("Revision: 1", self.read(D1))

    def test_source_edit_after_preview_uses_current_state(self):
        self.preview(*CLEAN)
        self.write(D1, self.read(D1).replace("Text.", "Edited."))
        self.apply(*CLEAN)
        self.assertIn("Edited.", self.read(D1))
        self.assertIn("D2@1", self.read(D1))

    def test_target_edit_after_preview_is_refused(self):
        result = self.preview(*CLEAN)
        self.write(D2, self.read(D2).replace("Text.", "Edited."))
        original = self.read(D1)
        error = self.apply(*CLEAN, code=2)["error"]
        self.assertEqual(("invalid-pin", "target-pending"), (error["code"], error["detail"]["reason"]))
        self.assertEqual(original, self.read(D1))
        self.assertNotIn("D2@1", self.read(D1))

    def test_definition_file_added_after_preview_uses_current_catalog(self):
        result = self.preview(*CLEAN)
        added = model()
        path = added.add("R9", "requirements", "Late arrival")
        for name in (path, "systura/decisions/requirements-index.tsv"):
            self.write(name, added.files[name])
        self.apply(*CLEAN)
        self.assertIn("D2@1", self.read(D1))
        self.assertEqual(added.files[path], self.read(path))

    def test_obsolete_saved_preview_syntax_is_inert(self):
        saved = self.outside / "pin.json"
        saved.write_text(json.dumps(self.preview(*CLEAN)))
        original = saved.read_bytes()
        state = tree_state(self.root)
        error = self.run_cli("apply-pin", "--preview", str(saved), "--token", "old", code=2)["error"]
        self.assertEqual("usage", error["code"])
        self.assertEqual(state, tree_state(self.root))
        self.assertEqual(original, saved.read_bytes())


class UsageTests(Repository):
    def test_missing_affirmation_classification_and_bad_revision_are_usage(self):
        for args in (CLEAN[:5] + CLEAN[6:], CLEAN[:6],
                     ("D1", "depends-on", "D2", "--revision", "01", *CLEAN[5:]),
                     ("D1", "affects", "D2", *CLEAN[3:]),
                     (*CLEAN, "--prepared-revision", "2"),
                     ("D1", "depends-on", "D2", "--revision", "1", "--affirm-reconciled",
                      "--source-classification", "prepared-material")):
            with self.subTest(args=args):
                self.error(*args, code="usage")
        self.assertEqual("usage", self.run_cli("apply-pin", "--preview", "x", code=2)["error"]["code"])


class PreconditionTests(Repository):
    def assertReason(self, args, code, reason=None):
        self.error(*args, code=code, reason=reason)

    def test_missing_edge_and_unknown_ids(self):
        self.assertReason(("D2", "depends-on", "D1", *CLEAN[3:]), "invalid-pin", "edge")
        self.assertReason(("D1", "depends-on", "D9", *CLEAN[3:]), "unknown-id")

    def test_duplicate_selected_edge_is_rejected(self):
        line = link("Depends on", "D2", "Store", "decisions", "D2", up=None)
        duplicated = self.read(D1).replace(line, line + line, 1)
        self.write(D1, duplicated)
        self.assertReason(CLEAN, "invalid-catalog")
        self.assertEqual(duplicated, self.read(D1))

    def test_target_must_be_committed_current_revision_and_not_pending(self):
        self.assertReason(("D1", "depends-on", "D2", "--revision", "2", *CLEAN[5:]),
                          "invalid-pin", "target-revision")
        self.bump(D2, 1, 2)
        self.assertReason(CLEAN, "invalid-pin", "target-pending")
        self.bump(D2, 2, 1)
        self.preview(*CLEAN)

    def test_staged_target_change_is_pending(self):
        self.write(D2, self.read(D2) + "\nMore.\n")
        self.git("add", D2)
        (self.root / D2).write_bytes(subprocess.run(["git", "show", f"HEAD:{D2}"], cwd=self.root,
                                                    capture_output=True, check=True).stdout)
        self.assertReason(CLEAN, "invalid-pin", "target-pending")

    def test_non_material_source_with_prepared_marker_requires_prepared_classification(self):
        self.bump(D1, 1, 2)
        self.assertReason(CLEAN, "prepared-revision-required")
        prepared = ("D1", "depends-on", "D2", "--revision", "1", "--affirm-reconciled",
                    "--source-classification", "prepared-material", "--prepared-revision")
        result = self.preview(*prepared, "2")
        self.apply(*prepared, "2")
        self.assertIn("Revision: 2", self.read(D1))  # pinning never allocates again
        self.assertIn("[D2@1 — Store]", self.read(D1))
        self.assertReason((*prepared, "3"), "invalid-pin", "classification")

    def test_prepared_revision_must_exceed_retained_allocation(self):
        self.bump(D1, 1, 2)
        self.commit()
        self.bump(D1, 2, 1)  # working marker below a retained allocation
        self.assertReason(("D1", "depends-on", "D2", "--revision", "1", "--affirm-reconciled",
                           "--source-classification", "prepared-material", "--prepared-revision", "1"),
                          "invalid-pin", "classification")

    def test_new_classification_requires_uncommitted_revision_one_source(self):
        self.assertReason(("D1", "depends-on", "D2", "--revision", "1", "--affirm-reconciled",
                           "--source-classification", "new"), "invalid-pin", "classification")
        self.write("systura/decisions/example/decisions/D3-record.md",
                   "# D3 New\n\nRevision: 1\n\n## Relationships\n\n"
                   + link("Depends on", "D2", "Store", "decisions", "D2", up=None))
        self.write("systura/decisions/decisions-index.tsv", self.read("systura/decisions/decisions-index.tsv")
                   + "D3\texample\tNew\tsystura/decisions/example/decisions/D3-record.md\n")
        new = ("D3", "depends-on", "D2", "--revision", "1", "--affirm-reconciled", "--source-classification")
        self.assertReason((*new, "non-material"), "invalid-pin", "classification")
        result = self.preview(*new, "new")
        self.apply(*new, "new")
        self.assertIn("[D2@1 — Store]", self.read("systura/decisions/example/decisions/D3-record.md"))


class ConflictTests(Repository):
    def conflict(self, ident, revision):
        path = self.outside / f"{ident}-{revision}.json"
        path.write_text(json.dumps({"format": "systura-conflicts/1",
                                    "conflicts": [{"id": ident, "revision": revision, "note": "n"}]}))
        return str(path)

    def assert_conflict_rejected(self, ident, revision, args):
        conflict = self.conflict(ident, revision)
        for mode in ((), ("--apply",)):
            with self.subTest(ident=ident, revision=revision, mode=mode):
                before = tree_state(self.root)
                head = self.git("rev-parse", "HEAD")
                error = self.run_cli("--known-conflict", conflict, "pin", *args, *mode,
                                     code=2)["error"]
                self.assertEqual(("known-conflict", ident, revision),
                                 (error["code"], error["detail"]["id"], error["detail"]["revision"]))
                self.assertEqual(before, tree_state(self.root))
                self.assertEqual(head, self.git("rev-parse", "HEAD"))
                self.assertFalse(publish.journal_path(self.root).exists())

    def test_source_target_and_prior_pin_identities_block(self):
        for ident in ("D1", "D2"):
            self.assert_conflict_rejected(ident, 1, CLEAN)
        self.run_cli("--known-conflict", self.conflict("R1", 7), "pin", *CLEAN)
        # Repin: committed D2@1 pin, D2 advanced to 2; the prior pin identity D2@1 blocks.
        self.write(D1, self.read(D1).replace("[D2 — Store]", "[D2@1 — Store]"))
        self.bump(D2, 1, 2)
        self.commit()
        repin = ("D1", "depends-on", "D2", "--revision", "2", *CLEAN[5:])
        self.assert_conflict_rejected("D2", 1, repin)
        self.run_cli("--known-conflict", self.conflict("R1", 7), "pin", *repin)

    def test_prepared_number_blocks(self):
        self.bump(D1, 1, 2)
        prepared = ("D1", "depends-on", "D2", "--revision", "1", "--affirm-reconciled",
                    "--source-classification", "prepared-material", "--prepared-revision", "2")
        self.assert_conflict_rejected("D1", 2, prepared)

    def test_conflicts_are_explicit_current_invocation_inputs(self):
        path = self.conflict("R1", 7)
        self.run_cli("--known-conflict", path, "pin", *CLEAN)
        # A current conflict blocks apply, regardless of the earlier preview.
        Path(path).write_text(json.dumps({"format": "systura-conflicts/1",
                                         "conflicts": [{"id": "D2", "revision": 1, "note": "n"}]}))
        state = tree_state(self.root)
        error = self.run_cli("--known-conflict", path, "pin", *CLEAN, "--apply", code=2)["error"]
        self.assertEqual("known-conflict", error["code"])
        self.assertEqual(state, tree_state(self.root))
        # Omitted paths are not inherited from a previous invocation.
        self.apply(*CLEAN)
        self.assertIn("D2@1", self.read(D1))


if __name__ == "__main__":
    unittest.main()
