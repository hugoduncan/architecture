"""Public publication and recovery checks with real Git and no mocks."""

from tests.systura_fixtures import scoped_args

import json
import os
import subprocess
import sys
import unittest

from scripts import systura_catalog as catalog
from scripts import systura_capture as capture
from scripts import systura_conflicts as conflicts
from scripts import systura_publish as publish
from tests.systura_fixtures import (CLEAN, D1, INDEX, R1 as R1_PATH, SCRIPTS,
                                    BuildRepository as Repository,
                                    PinRepository, tree_state)


class RoundTripTests(Repository):
    def test_preview_writes_nothing_and_apply_publishes_through_journal(self):
        before = tree_state(self.root)
        head = self.git("rev-parse", "HEAD")
        result = self.preview()
        self.assertEqual(before, tree_state(self.root))
        self.assertEqual(("preview", False, [INDEX]),
                         (result["effect"], result["applied"], result["changed"]))
        self.assertNotIn("token", result)
        self.assertNotIn("request", result)
        self.assertFalse(publish.journal_path(self.root).exists())
        applied = self.apply()
        self.assertEqual(("write", True, [INDEX]),
                         (applied["effect"], applied["applied"], applied["changed"]))
        self.assertEqual(b"D1\taddresses\tR1\nD1\taffects\tQ1\n", (self.root / INDEX).read_bytes())
        self.assertEqual(head, self.git("rev-parse", "HEAD"))
        self.assertEqual(before[1], tree_state(self.root)[1])
        self.assertFalse(publish.journal_path(self.root).exists())
        self.run_cli("relationships", "check")

    def test_direct_apply_and_true_no_op_can_be_repeated(self):
        self.apply()
        self.assertEqual([], self.preview()["changed"])
        before = tree_state(self.root)
        for _ in range(2):
            self.assertEqual([], self.apply()["changed"])
            self.assertEqual(before, tree_state(self.root))


class TamperTests(Repository):
    def test_obsolete_saved_arguments_are_usage_without_writes(self):
        saved = self.outside / "build.json"
        saved.write_text('{"token": "a", "token": "b"}')
        original = saved.read_bytes()
        before = tree_state(self.root)
        for args in (("--preview", saved), ("--token", "0" * 64),
                     ("--preview", saved, "--token", "0" * 64)):
            with self.subTest(args=args):
                error = self.run_cli("relationships", "build", "--apply", *args, code=2)["error"]
                self.assertEqual("usage", error["code"])
                self.assertEqual(before, tree_state(self.root))
                self.assertEqual(original, saved.read_bytes())
                self.assertFalse(publish.journal_path(self.root).exists())

    def test_source_staged_and_ref_changes_after_preview_use_current_inputs(self):
        self.preview()
        decision = self.root / "systura/decisions/example/decisions/D1-record.md"
        decision.write_text(decision.read_text().replace("Text.", "Edited."))
        blob = self.git("rev-parse", "HEAD:systura/decisions/example/decisions/D1-record.md").strip()
        self.git("update-index", "--add", "--cacheinfo", f"100644,{blob},unrelated.txt")
        self.git("tag", "added-after-preview")
        before = tree_state(self.root)
        head = self.git("rev-parse", "HEAD")
        self.apply()
        after = tree_state(self.root)
        self.assertEqual({k: v for k, v in before[0].items() if k != INDEX},
                         {k: v for k, v in after[0].items() if k != INDEX})
        self.assertEqual(before[1], after[1])
        self.assertEqual(head, self.git("rev-parse", "HEAD"))
        self.assertEqual(head.strip(), self.git("rev-parse", "added-after-preview").strip())
        self.run_cli("relationships", "check")

    def test_capture_rereads_detached_head(self):
        self.git("checkout", "-q", "--detach")
        head = self.git("rev-parse", "HEAD").strip()
        moved = self.git("commit-tree", "HEAD^{tree}", "-p", "HEAD", "-m", "moved").strip()
        manifest, _ = publish.capture(self.root, head)
        self.assertEqual({"oid": head, "symbolic": None}, manifest["head"])
        self.git("update-ref", "--no-deref", "HEAD", moved)
        with self.assertRaises(catalog.CatalogError) as raised:
            publish.capture(self.root, head)
        self.assertEqual("capture-race", raised.exception.code)

    def test_bound_request_rejects_working_change_since_first_capture(self):
        head = self.git("rev-parse", "HEAD").strip()
        initial, _, _ = capture.first_capture(self.root, head, writes=(INDEX,))
        (self.root / INDEX).write_text("moved\n")
        operation = {"name": "build", "arguments": {}, "conflicts": []}
        with self.assertRaises(catalog.CatalogError) as raised:
            publish.bound_request(self.root, head, operation, initial, {}, {}, writes=(INDEX,))
        self.assertEqual("capture-race", raised.exception.code)

    def test_proposal_boundary_rejects_changed_inputs_without_writes(self):
        for change in ("staged-only", "retained-ref", "conflict", "same-byte-replacement"):
            with self.subTest(change=change):
                self.git("reset", "--hard", "HEAD")
                conflict = self.outside / "conflicts.json"
                conflict.write_text('{"format":"systura-conflicts/1","conflicts":[]}')
                known = conflicts.load([str(conflict)])
                head = self.git("rev-parse", "HEAD").strip()
                initial, working, catalogs = capture.first_capture(
                    self.root, head, known.entries, writes=(INDEX,))
                self.assertEqual([], capture.pending(catalogs))
                path = self.root / "systura/decisions/example/requirements/R1-record.md"
                if change == "staged-only":
                    blob = subprocess.run(["git", "-C", str(self.root), "hash-object", "-w", "--stdin"],
                                          input=path.read_bytes() + b"Edited.\n", capture_output=True,
                                          check=True).stdout.decode().strip()
                    self.git("update-index", "--cacheinfo", f"100644,{blob},{path.relative_to(self.root)}")
                    self.assertEqual(["R1"], capture.current_state(self.root, head)[2])
                elif change == "retained-ref":
                    self.git("tag", "during-proposal")
                elif change == "conflict":
                    conflict.write_text(conflict.read_text() + "\n")
                else:
                    replacement = self.outside / "replacement"
                    replacement.write_bytes(path.read_bytes())
                    os.replace(replacement, path)
                before = tree_state(self.root)
                operation = {"name": "build", "arguments": {}, "conflicts": [str(conflict)]}
                with self.assertRaises(catalog.CatalogError) as raised:
                    publish.bound_request(self.root, head, operation, initial, {}, {},
                                          writes=(INDEX,), conflicts=known.entries)
                self.assertEqual("capture-race", raised.exception.code)
                self.assertEqual(before, tree_state(self.root))
                self.assertFalse(publish.journal_path(self.root).exists())

    def test_new_untracked_definition_invalidates(self):
        self.preview()
        (self.root / "systura/decisions/example/requirements/R9-new.md").write_text("# R9 New\n")
        error = self.apply(code=2)["error"]
        self.assertEqual("invalid-catalog", error["code"])  # unindexed definition rejected first
        self.assertEqual(b"stale\n", (self.root / INDEX).read_bytes())


class WriterTests(Repository):
    def test_contention_and_remaining_journal_refuse_without_writing(self):
        self.preview()
        with publish.operation_lock(self.root):
            self.assertEqual("writer-busy", self.apply(code=2)["error"]["code"])
        journal = publish.journal_path(self.root)
        journal.write_text(json.dumps({INDEX: {"before": publish.encode(b"stale\n"),
                                               "after": publish.encode(b"partial\n")}}))
        self.assertEqual("recovery-required", self.apply(code=2)["error"]["code"])
        self.assertEqual(b"stale\n", (self.root / INDEX).read_bytes())

    def test_interrupted_build_is_recovered_by_maintenance_recover(self):
        journal = publish.journal_path(self.root)
        (self.root / INDEX).write_text("partial\n")
        journal.write_text(json.dumps({INDEX: {"before": publish.encode(b"stale\n"),
                                               "after": publish.encode(b"partial\n")}}))
        result = self.run_cli("maintain", "recover", "--apply")
        self.assertEqual(b"stale\n", (self.root / INDEX).read_bytes())
        self.assertFalse(journal.exists())
        self.assertIn(INDEX, result["recovered"])
        self.assertEqual(".git/systura-maintenance.json", result["journal"])
        self.assertEqual("recovery", result["state"])

    def test_every_preview_refuses_unfinished_journal_uniformly(self):
        journal = publish.journal_path(self.root)
        journal.write_text(json.dumps({INDEX: {"before": publish.encode(b"stale\n"),
                                               "after": publish.encode(b"partial\n")}}))
        for group, args in (("relationships", ("build",)),
                             ("review", ("revision", "R1", "--non-material")),
                             ("maintain", ("reindex", "--non-material"))):
            with self.subTest(args=args):
                error = self.run_cli(group, *args, code=2)["error"]
                self.assertEqual(("recovery-required", ".git/systura-maintenance.json"),
                                 (error["code"], error["detail"].get("location")))
        self.assertEqual(b"stale\n", (self.root / INDEX).read_bytes())

    def test_later_edit_refuses_recovery_and_keeps_journal(self):
        journal = publish.journal_path(self.root)
        (self.root / INDEX).write_text("someone else\n")
        journal.write_text(json.dumps({INDEX: {"before": publish.encode(b"stale\n"),
                                               "after": publish.encode(b"partial\n")}}))
        result = self.run_cli("maintain", "recover", "--apply", code=2)
        self.assertEqual("unsafe-recovery", result["error"]["code"])
        self.assertTrue(journal.exists())
        self.assertEqual(b"someone else\n", (self.root / INDEX).read_bytes())

    def test_invalid_working_catalog_blocks_preview_and_apply(self):
        self.preview()
        decision = self.root / "systura/decisions/example/decisions/D1-record.md"
        decision.write_text(decision.read_text().replace("R1@1", "R1@01"))
        self.assertEqual("invalid-catalog", self.apply(code=2)["error"]["code"])
        self.assertEqual("invalid-catalog", self.run_cli("relationships", "build", code=2)["error"]["code"])
        self.assertEqual(b"stale\n", (self.root / INDEX).read_bytes())


EXAMPLES = r"""
set -e
python3 scripts/systura.py --root "$REPO" decisions review resolve R1@1 --content > "$OUT/resolve.json"
python3 scripts/systura.py --root "$REPO" decisions review history R1 > "$OUT/history.json"
python3 scripts/systura.py --root "$REPO" decisions review status --all --state working > "$OUT/status.json"
python3 scripts/systura.py --root "$REPO" decisions review pin D1 depends-on D2 \
  --revision 1 --affirm-reconciled --source-classification non-material > "$OUT/pin.json"
python3 scripts/systura.py --root "$REPO" decisions review pin D1 depends-on D2 \
  --revision 1 --affirm-reconciled --source-classification non-material --apply > "$OUT/applied.json"
python3 scripts/systura.py --root "$REPO" decisions relationships check --state head > "$OUT/check.json"
"""


class CrossProcessExampleTests(PinRepository):
    """Current command spellings executed by an independent shell."""

    def test_documented_examples_run_end_to_end(self):
        out = self.outside / "out"
        out.mkdir()
        before = self.git("status", "--porcelain")
        subprocess.run(["sh", "-c", EXAMPLES], cwd=SCRIPTS.parent, check=True,
                       env={**os.environ, "REPO": str(self.root), "OUT": str(out)},
                       capture_output=True, text=True)
        load = lambda name: json.loads((out / name).read_text())
        self.assertEqual(1, load("resolve.json")["revision"])
        self.assertIn("Revision: 1", load("resolve.json")["occurrences"][0]["content"])
        self.assertEqual("R1", load("history.json")["id"])
        self.assertIn("dependencies", load("status.json"))
        self.assertEqual(("write", True), (load("applied.json")["effect"], load("applied.json")["applied"]))
        self.assertIn("[D2@1 — Store]", self.read(D1))
        self.assertEqual("", before)
        self.assertEqual([f" M {D1}"], self.git("status", "--porcelain").splitlines())


class CliUsageTests(PinRepository):
    def assertUsage(self, *args):
        result = subprocess.run([sys.executable, SCRIPTS / "systura.py", "--root", self.root, *scoped_args(args, group="review")],
                                capture_output=True, text=True)
        self.assertEqual(2, result.returncode, result.stdout + result.stderr)
        self.assertEqual("usage", json.loads(result.stdout)["error"]["code"])

    def test_invalid_state_options_and_missing_inputs_exit_2_with_json(self):
        for args in (("status", "--all", "--state", "staged"),
                     ("current", "R1", "--bogus"),
                     ("preview-pin", "D1", "depends-on", "D2", "--revision", "1", "--affirm-reconciled"),
                     ("apply-pin", "--token", "0" * 64),
                     ("apply-revision", "--preview", str(self.outside / "x.json")),
                     ("preview-revision", "R1"),
                     ("init-marker", "--preview", str(self.outside / "x.json")),
                     ("preview-init-marker", "R5")):
            with self.subTest(args=args):
                before = tree_state(self.root)
                self.assertUsage(*args)
                self.assertEqual(before, tree_state(self.root))


class AuthoringWriterTests(PinRepository):
    def apply(self, code=0):
        return self.run_cli("pin", *CLEAN, "--apply", code=code)

    def test_contention_and_remaining_journal_refuse_pin_without_writing(self):
        original = self.read(D1)
        with publish.operation_lock(self.root):
            self.assertEqual("writer-busy", self.apply(code=2)["error"]["code"])
        publish.journal_path(self.root).write_text(json.dumps(
            {D1: {"before": publish.encode(original.encode()), "after": publish.encode(b"partial\n")}}))
        self.assertEqual("recovery-required", self.apply(code=2)["error"]["code"])
        self.assertEqual(original, self.read(D1))

    def test_allocating_writers_refuse_contention_and_remaining_journal(self):
        draft = "systura/decisions/example/requirements/R5-new.md"
        cases = (
            ("review", ("revision", "R1", "--material", "--reason",
                      "continuing-requirement"), None),
            ("review", ("init-marker", "R5", "--path", draft), draft),
            ("maintain", ("retire", "R1"), None),
            ("maintain", ("change", "D2", "--title", "Other", "--non-material"), None))
        journal = publish.journal_path(self.root)
        for group, arguments, extra in cases:
            with self.subTest(writer=arguments[0]):
                if extra:
                    self.write(extra, "# R5 New\n\n## Subject\n\nDraft.\n")
                run = lambda: self.cli(group, *arguments, "--apply", code=2)["error"]["code"]
                before = tree_state(self.root)
                with publish.operation_lock(self.root):
                    self.assertEqual("writer-busy", run())
                self.assertEqual(before, tree_state(self.root))
                journal.write_text(json.dumps({R1_PATH: {"before": None, "after": None}}))
                self.assertEqual("recovery-required", run())
                self.assertEqual(before, tree_state(self.root))
                journal.unlink()
                if extra:
                    (self.root / extra).unlink()

    def cli(self, group, *args, code=0):
        result = subprocess.run([sys.executable, SCRIPTS / "systura.py", "--root", self.root, *scoped_args(args, group=group)],
                                capture_output=True, text=True)
        self.assertEqual(code, result.returncode, result.stdout + result.stderr)
        return json.loads(result.stdout)



class SemanticInputUsageTests(PinRepository):
    """Reject missing judgments before proposal construction or publication."""

    def test_pin_requires_explicit_reconciliation_and_classification(self):
        cases = (
            ("missing-affirmation", tuple(x for x in CLEAN if x != "--affirm-reconciled")),
            ("missing-classification", CLEAN[:-2]),
            ("invalid-kind", ("D1", "affects", *CLEAN[2:])),
            ("invalid-revision", (*CLEAN[:4], "0", *CLEAN[5:])),
            ("missing-prepared", (*CLEAN[:-1], "prepared-material")),
            ("unexpected-prepared", (*CLEAN, "--prepared-revision", "2")),
        )
        for name, arguments in cases:
            with self.subTest(case=name):
                self.assert_rejected("pin", *arguments)

    def test_revision_requires_one_classification_and_applicable_reason(self):
        cases = (
            ("missing-classification", ()),
            ("both-classifications", ("--material", "--non-material", "--reason",
                                      "continuing-requirement")),
            ("missing-reason", ("--material",)),
            ("unexpected-reason", ("--non-material", "--reason", "continuing-requirement")),
            ("invalid-reason", ("--material", "--reason", "automatic")),
        )
        for name, arguments in cases:
            with self.subTest(case=name):
                self.assert_rejected("revision", "R1", *arguments)

    def assert_rejected(self, *arguments):
        before = tree_state(self.root)
        head = self.git("rev-parse", "HEAD")
        for mode in ((), ("--apply",)):
            with self.subTest(mode=mode):
                result = self.run_cli(*arguments, *mode, code=2)
                self.assertEqual("usage", result["error"]["code"])
                self.assertEqual(before, tree_state(self.root))
                self.assertEqual(head, self.git("rev-parse", "HEAD"))
                self.assertFalse(publish.journal_path(self.root).exists())


class ObsoleteAuthoringTransportTests(PinRepository):
    def test_saved_transport_is_rejected_and_caller_file_is_preserved(self):
        saved = self.outside / "old-preview.json"
        saved.write_text('{"request": {}, "token": "old-token"}')
        original = saved.read_bytes()
        cases = (
            ("pin", *CLEAN),
            ("revision", "R1", "--material", "--reason", "continuing-requirement"),
            ("init-marker", "R5", "--path", "systura/decisions/example/requirements/R5-new.md"),
        )
        for arguments in cases:
            for obsolete in (("--preview", str(saved)), ("--token", "old-token")):
                with self.subTest(operation=arguments[0], obsolete=obsolete[0]):
                    before = tree_state(self.root)
                    head = self.git("rev-parse", "HEAD")
                    result = self.run_cli(*arguments, "--apply", *obsolete, code=2)
                    self.assertEqual("usage", result["error"]["code"])
                    self.assertEqual(before, tree_state(self.root))
                    self.assertEqual(head, self.git("rev-parse", "HEAD"))
                    self.assertEqual(original, saved.read_bytes())
                    self.assertFalse(publish.journal_path(self.root).exists())


if __name__ == "__main__":
    unittest.main()
