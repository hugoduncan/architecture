"""Pin authoring family (task 012 S4): real Git, subprocess CLI, no mocks.

Covers preview-pin/apply-pin explicit affirmation, source classification,
target currency/pending/provenance, known-conflict blocking and the shared
publisher round trip (`prepared_revision_no_double_allocation` pin leg,
`known_conflict_identity_scope` pin leg, `shared_publication_and_recovery`).
"""

import json
from pathlib import Path
import subprocess
import unittest

from scripts import systura_publish as publish
from tests.systura_fixtures import CLEAN, D1, D2, PinRepository as Repository, link, pin_model as model


class RoundTripTests(Repository):
    def test_preview_writes_nothing_and_apply_pins_only_that_line(self):
        original = self.read(D1)
        result, saved = self.preview(*CLEAN)
        self.assertEqual(("pin", "preview", [D1]), (result["scope"], result["effect"], result["changed"]))
        self.assertEqual({"source": "D1", "kind": "depends-on", "target": "D2", "revision": 1,
                          "affirm-reconciled": True, "source-classification": "non-material"},
                         result["request"]["operation"]["arguments"])
        self.assertEqual(["D1", "D2"], [a["id"] for a in result["request"]["capture"]["allocations"]])
        self.assertEqual(original, self.read(D1))
        applied = self.apply(saved, result["token"])
        self.assertEqual(("write", True), (applied["effect"], applied["applied"]))
        self.assertEqual(original.replace("[D2 — Store]", "[D2@1 — Store]"), self.read(D1))
        self.assertFalse(publish.journal_path(self.root).exists())
        status = self.run_cli("status", "D1")
        self.assertEqual("pending", status["dependencies"][0]["status"])
        self.assertEqual(1, status["dependencies"][0]["pin"])
        self.assertEqual("stale-preview", self.apply(saved, result["token"], code=2)["error"]["code"])

    def test_repinning_same_revision_is_a_repeatable_no_op(self):
        result, saved = self.preview("D1", "addresses", "R1", "--revision", "1", "--affirm-reconciled",
                                     "--source-classification", "non-material")
        self.apply(saved, result["token"])
        self.commit()
        noop, saved = self.preview("D1", "addresses", "R1", "--revision", "1", "--affirm-reconciled",
                                   "--source-classification", "non-material")
        self.assertEqual([], noop["changed"])
        self.assertEqual([], self.apply(saved, noop["token"])["changed"])

    def test_pending_non_material_source_edit_is_pinned_as_reviewed(self):
        edited = self.read(D1).replace("Text.", "Edited prose.")
        self.assertNotEqual(edited, self.read(D1))
        self.write(D1, edited)
        result, saved = self.preview(*CLEAN)
        self.assertEqual([D1], result["changed"])
        self.apply(saved, result["token"])
        self.assertEqual(edited.replace("[D2 — Store]", "[D2@1 — Store]"), self.read(D1))
        self.assertIn("Revision: 1", self.read(D1))

    def test_source_edit_after_preview_is_stale(self):
        result, saved = self.preview(*CLEAN)
        self.write(D1, self.read(D1).replace("Text.", "Edited."))
        error = self.apply(saved, result["token"], code=2)["error"]
        self.assertEqual(("stale-preview", "inputs"), (error["code"], error["detail"]["reason"]))
        self.assertNotIn("D2@1", self.read(D1))

    def test_target_edit_after_preview_is_refused(self):
        result, saved = self.preview(*CLEAN)
        self.write(D2, self.read(D2).replace("Text.", "Edited."))
        original = self.read(D1)
        error = self.apply(saved, result["token"], code=2)["error"]
        self.assertEqual(("invalid-pin", "target-pending"), (error["code"], error["detail"]["reason"]))
        self.assertEqual(original, self.read(D1))
        self.assertNotIn("D2@1", self.read(D1))

    def test_definition_file_added_after_preview_is_stale(self):
        result, saved = self.preview(*CLEAN)
        added = model()
        path = added.add("R9", "requirements", "Late arrival")
        for name in (path, "systura/decisions/requirements-index.tsv"):
            self.write(name, added.files[name])
        error = self.apply(saved, result["token"], code=2)["error"]
        self.assertEqual(("stale-preview", "inputs"), (error["code"], error["detail"]["reason"]))
        self.assertNotIn("D2@1", self.read(D1))

    def test_apply_rejects_non_pin_preview(self):
        result, saved = self.preview(*CLEAN)
        result["request"]["operation"]["name"] = "build"
        result["request"]["operation"]["arguments"] = {}
        result["token"] = publish.token(result["request"])
        saved.write_text(json.dumps(result))
        self.assertEqual("stale-preview", self.apply(saved, result["token"], code=2)["error"]["code"])


class UsageTests(Repository):
    def test_missing_affirmation_classification_and_bad_revision_are_usage(self):
        for args in (CLEAN[:5] + CLEAN[6:], CLEAN[:6],
                     ("D1", "depends-on", "D2", "--revision", "01", *CLEAN[5:]),
                     ("D1", "affects", "D2", *CLEAN[3:]),
                     (*CLEAN, "--prepared-revision", "2"),
                     ("D1", "depends-on", "D2", "--revision", "1", "--affirm-reconciled",
                      "--source-classification", "prepared-material")):
            with self.subTest(args=args):
                self.assertEqual("usage", self.error(*args)["code"])
        self.assertEqual("usage", self.run_cli("apply-pin", "--preview", "x", code=2)["error"]["code"])


class PreconditionTests(Repository):
    def assertReason(self, args, code, reason=None):
        error = self.error(*args)
        self.assertEqual((code, reason), (error["code"], error["detail"].get("reason")), error)
        return error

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
        result, saved = self.preview(*prepared, "2")
        self.apply(saved, result["token"])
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
        result, saved = self.preview(*new, "new")
        self.apply(saved, result["token"])
        self.assertIn("[D2@1 — Store]", self.read("systura/decisions/example/decisions/D3-record.md"))


class ConflictTests(Repository):
    def conflict(self, ident, revision):
        path = self.outside / f"{ident}-{revision}.json"
        path.write_text(json.dumps({"format": "systura-conflicts/1",
                                    "conflicts": [{"id": ident, "revision": revision, "note": "n"}]}))
        return str(path)

    def test_source_target_and_prior_pin_identities_block(self):
        for ident in ("D1", "D2"):
            with self.subTest(ident=ident):
                error = self.run_cli("--known-conflict", self.conflict(ident, 1), "preview-pin", *CLEAN,
                                     code=2)["error"]
                self.assertEqual(("known-conflict", ident), (error["code"], error["detail"]["id"]))
        self.run_cli("--known-conflict", self.conflict("R1", 7), "preview-pin", *CLEAN)
        # Repin: committed D2@1 pin, D2 advanced to 2; the prior pin identity D2@1 blocks.
        self.write(D1, self.read(D1).replace("[D2 — Store]", "[D2@1 — Store]"))
        self.bump(D2, 1, 2)
        self.commit()
        repin = ("D1", "depends-on", "D2", "--revision", "2", *CLEAN[5:])
        error = self.run_cli("--known-conflict", self.conflict("D2", 1), "preview-pin", *repin,
                             code=2)["error"]
        self.assertEqual(("known-conflict", "D2", 1),
                         (error["code"], error["detail"]["id"], error["detail"]["revision"]))
        self.run_cli("--known-conflict", self.conflict("R1", 7), "preview-pin", *repin)

    def test_prepared_number_blocks(self):
        self.bump(D1, 1, 2)
        error = self.run_cli("--known-conflict", self.conflict("D1", 2), "preview-pin", "D1", "depends-on",
                             "D2", "--revision", "1", "--affirm-reconciled", "--source-classification",
                             "prepared-material", "--prepared-revision", "2", code=2)["error"]
        self.assertEqual(("known-conflict", 2), (error["code"], error["detail"]["revision"]))

    def test_saved_conflict_paths_stay_mandatory_and_edits_invalidate(self):
        path = self.conflict("R1", 7)
        result = self.run_cli("--known-conflict", path, "preview-pin", *CLEAN)
        saved = self.outside / "pin.json"
        saved.write_text(json.dumps(result))
        Path(path).write_text(Path(path).read_text().replace('"n"', '"m"'))
        error = self.apply(saved, result["token"], code=2)["error"]
        self.assertEqual(("stale-preview", "inputs"), (error["code"], error["detail"]["reason"]))
        other = self.conflict("R1", 8)
        error = self.apply(saved, result["token"], "--known-conflict", other, code=2)["error"]
        self.assertEqual(("stale-preview", "operation"), (error["code"], error["detail"]["reason"]))


if __name__ == "__main__":
    unittest.main()
