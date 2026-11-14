"""Pin authoring family (task 012 S4): real Git, subprocess CLI, no mocks.

Covers preview-pin/apply-pin explicit affirmation, source classification,
target currency/pending/provenance, known-conflict blocking and the shared
publisher round trip (`prepared_revision_no_double_allocation` pin leg,
`known_conflict_identity_scope` pin leg, `shared_publication_and_recovery`).
"""

import json
import os
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest

from scripts import systura_publish as publish
from tests.test_systura_catalog import Model, link


REVIEW = Path(__file__).resolve().parents[1] / "scripts" / "systura_review.py"
D1 = "systura/example/decisions/D1-record.md"
D2 = "systura/example/decisions/D2-record.md"
R1 = "systura/example/requirements/R1-record.md"


def model():
    result = Model()
    result.add("R1", "requirements", "Find records")
    result.add("D2", "decisions", "Store")
    result.add("D1", "decisions", "Use index",
               link("Addresses", "R1", "Find records", "requirements", "R1")
               + link("Depends on", "D2", "Store", "decisions", "D2", up=None))
    return result


class Repository(unittest.TestCase):
    def setUp(self):
        temporary = tempfile.TemporaryDirectory()
        self.addCleanup(temporary.cleanup)
        self.outside = Path(temporary.name).resolve()
        self.root = self.outside / "repo"
        self.root.mkdir()
        self.git("init", "-q")
        built = model()
        for path, content in built.files.items():
            self.write(path, content)
        self.write("systura/relationships-index.tsv", built.parse().tsv().decode())
        self.commit()

    def git(self, *args):
        env = {**os.environ, "GIT_AUTHOR_NAME": "t", "GIT_AUTHOR_EMAIL": "t@t",
               "GIT_COMMITTER_NAME": "t", "GIT_COMMITTER_EMAIL": "t@t"}
        return subprocess.run(["git", *args], cwd=self.root, check=True, env=env,
                              capture_output=True, text=True).stdout

    def write(self, path, content):
        (self.root / path).parent.mkdir(parents=True, exist_ok=True)
        (self.root / path).write_text(content, encoding="utf-8")

    def read(self, path):
        return (self.root / path).read_text(encoding="utf-8")

    def commit(self):
        self.git("add", "-A")
        self.git("commit", "-qm", "model")

    def run_cli(self, *args, code=0):
        result = subprocess.run([sys.executable, REVIEW, "--root", self.root, *args],
                                capture_output=True, text=True)
        self.assertEqual(code, result.returncode, result.stdout + result.stderr)
        return json.loads(result.stdout)

    def preview(self, *args, code=0):
        result = self.run_cli("preview-pin", *args, code=code)
        saved = self.outside / "pin.json"
        saved.write_text(json.dumps(result))
        return result, saved

    def apply(self, saved, token, *extra, code=0):
        return self.run_cli(*extra, "apply-pin", "--preview", saved, "--token", token, code=code)

    def error(self, *args):
        return self.preview(*args, code=2)[0]["error"]

    def bump(self, path, old, new):
        self.write(path, self.read(path).replace(f"Revision: {old}", f"Revision: {new}"))


CLEAN = ("D1", "depends-on", "D2", "--revision", "1", "--affirm-reconciled",
         "--source-classification", "non-material")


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

    def test_source_edit_after_preview_is_stale(self):
        result, saved = self.preview(*CLEAN)
        self.write(D1, self.read(D1).replace("Text.", "Edited."))
        error = self.apply(saved, result["token"], code=2)["error"]
        self.assertEqual(("stale-preview", "inputs"), (error["code"], error["detail"]["reason"]))
        self.assertNotIn("D2@1", self.read(D1))

    def test_definition_file_added_after_preview_is_stale(self):
        result, saved = self.preview(*CLEAN)
        added = model()
        path = added.add("R9", "requirements", "Late arrival")
        for name in (path, "systura/requirements-index.tsv"):
            self.write(name, added.files[name])
        error = self.apply(saved, result["token"], code=2)["error"]
        self.assertEqual(("stale-preview", "inputs"), (error["code"], error["detail"]["reason"]))
        self.assertNotIn("D2@1", self.read(D1))

    def test_apply_rejects_non_pin_preview(self):
        result, saved = self.preview(*CLEAN)
        result["request"]["operation"]["name"] = "build"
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
        self.write("systura/example/decisions/D3-record.md",
                   "# D3 New\n\nRevision: 1\n\n## Relationships\n\n"
                   + link("Depends on", "D2", "Store", "decisions", "D2", up=None))
        self.write("systura/decisions-index.tsv", self.read("systura/decisions-index.tsv")
                   + "D3\texample\tNew\tsystura/example/decisions/D3-record.md\n")
        new = ("D3", "depends-on", "D2", "--revision", "1", "--affirm-reconciled", "--source-classification")
        self.assertReason((*new, "non-material"), "invalid-pin", "classification")
        result, saved = self.preview(*new, "new")
        self.apply(saved, result["token"])
        self.assertIn("[D2@1 — Store]", self.read("systura/example/decisions/D3-record.md"))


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
