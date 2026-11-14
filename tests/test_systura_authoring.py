"""Shared publication family (task 012 S4): real Git repositories, subprocess CLI, no mocks.

Covers `shared_publication_and_recovery` and `preview_tamper_and_replay` for the
relationship-build writer, the plan/cli.md cross-process example spellings run
verbatim through `sh`, CLI usage failures (exit 2, JSON envelope) and authoring
(pin) publication contention, interruption and later-edit recovery refusal.
"""

import json
import os
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest

from scripts import systura_catalog as catalog
from scripts import systura_publish as publish
from tests.test_systura_catalog import base
from tests import test_systura_pin as pin


SCRIPTS = Path(__file__).resolve().parents[1] / "scripts"
RELATIONSHIPS = SCRIPTS / "systura_relationships.py"
MAINTAIN = SCRIPTS / "systura_maintain.py"
INDEX = catalog.RELATIONSHIP_INDEX


class Repository(unittest.TestCase):
    def setUp(self):
        temporary = tempfile.TemporaryDirectory()
        self.addCleanup(temporary.cleanup)
        self.root = Path(temporary.name).resolve() / "repo"
        self.root.mkdir()
        self.outside = Path(temporary.name).resolve()
        self.git("init", "-q")
        for path, content in base().files.items():
            (self.root / path).parent.mkdir(parents=True, exist_ok=True)
            (self.root / path).write_text(content, encoding="utf-8")
        (self.root / INDEX).write_text("stale\n")
        self.git("add", "-A")
        self.git("commit", "-qm", "model")

    def git(self, *args):
        env = {**os.environ, "GIT_AUTHOR_NAME": "t", "GIT_AUTHOR_EMAIL": "t@t",
               "GIT_COMMITTER_NAME": "t", "GIT_COMMITTER_EMAIL": "t@t", "GIT_OPTIONAL_LOCKS": "0"}
        return subprocess.run(["git", *args], cwd=self.root, check=True, env=env,
                              capture_output=True, text=True).stdout

    def run_cli(self, script, *args, code=0):
        result = subprocess.run([sys.executable, script, "--root", self.root, *args],
                                capture_output=True, text=True)
        self.assertEqual(code, result.returncode, result.stdout + result.stderr)
        return json.loads(result.stdout) if result.stdout.strip().startswith("{") else result

    def preview(self):
        result = self.run_cli(RELATIONSHIPS, "build")
        saved = self.outside / "build.json"
        saved.write_text(json.dumps(result))
        return result, saved

    def apply(self, saved, token, code=0):
        return self.run_cli(RELATIONSHIPS, "build", "--apply", "--preview", saved, "--token", token, code=code)


class RoundTripTests(Repository):
    def test_preview_writes_nothing_and_apply_publishes_through_journal(self):
        result, saved = self.preview()
        request = result["request"]
        self.assertEqual(publish.token(request), result["token"])
        self.assertEqual({"name": "build", "arguments": {}, "conflicts": []}, request["operation"])
        self.assertEqual(set(publish.MANIFEST_KEYS), set(request["capture"]))
        self.assertEqual([INDEX], [p["path"] for p in request["proposal"]])
        self.assertEqual(b"stale\n", (self.root / INDEX).read_bytes())
        self.assertFalse(publish.journal_path(self.root).exists())
        applied = self.apply(saved, result["token"])
        self.assertEqual(("write", True, [INDEX], result["token"]),
                         (applied["effect"], applied["applied"], applied["changed"], applied["token"]))
        self.assertEqual(base().parse().tsv(), (self.root / INDEX).read_bytes())
        self.assertFalse(publish.journal_path(self.root).exists())
        self.run_cli(RELATIONSHIPS, "check")

    def test_true_no_op_can_be_repeated(self):
        result, saved = self.preview()
        self.apply(saved, result["token"])
        noop, saved = self.preview()
        self.assertEqual([], noop["changed"])
        self.assertEqual([], self.apply(saved, noop["token"])["changed"])
        self.assertEqual([], self.apply(saved, noop["token"])["changed"])

    def test_consumed_preview_cannot_publish_again(self):
        result, saved = self.preview()
        self.apply(saved, result["token"])
        self.assertEqual("stale-preview", self.apply(saved, result["token"], code=2)["error"]["code"])


class TamperTests(Repository):
    def assertStale(self, saved, token, reason):
        error = self.apply(saved, token, code=2)["error"]
        self.assertEqual(("stale-preview", reason), (error["code"], error["detail"].get("reason")))
        self.assertEqual(b"stale\n", (self.root / INDEX).read_bytes())

    def test_wrong_or_missing_token_and_modified_request_fail(self):
        result, saved = self.preview()
        self.assertStale(saved, "0" * 64, "token")
        result["request"]["proposal"][0]["after"] = "0" * 64
        saved.write_text(json.dumps(result))
        self.assertStale(saved, result["token"], "token")
        self.assertEqual("usage", self.run_cli(RELATIONSHIPS, "build", "--apply", "--preview", saved,
                                               code=2)["error"]["code"])

    def test_wrong_root_and_operation_fail(self):
        result, saved = self.preview()
        result["request"]["repository"] = str(self.outside)
        result["token"] = publish.token(result["request"])
        saved.write_text(json.dumps(result))
        self.assertStale(saved, result["token"], "repository")
        result, saved = self.preview()
        result["request"]["operation"]["arguments"] = {"extra": True}
        result["token"] = publish.token(result["request"])
        saved.write_text(json.dumps(result))
        self.assertStale(saved, result["token"], "operation")

    def test_malformed_saved_response_is_usage(self):
        result, saved = self.preview()
        saved.write_text('{"token": "a", "token": "b"}')
        self.assertEqual("usage", self.apply(saved, result["token"], code=2)["error"]["code"])
        saved.write_text(json.dumps({**result, "request": {**result["request"], "version": 1.0}}))
        self.assertEqual("usage", self.apply(saved, result["token"], code=2)["error"]["code"])

    def test_source_only_staged_only_and_ref_only_changes_invalidate(self):
        decision = self.root / "systura/example/decisions/D1-record.md"
        original = decision.read_text()
        result, saved = self.preview()
        decision.write_text(original.replace("Text.", "Edited."))
        self.assertStale(saved, result["token"], "inputs")
        decision.write_text(original)
        self.assertStale(saved, result["token"], "inputs")  # identical bytes, new lstat identity
        result, saved = self.preview()
        blob = self.git("rev-parse", "HEAD:systura/example/decisions/D1-record.md").strip()
        self.git("update-index", "--add", "--cacheinfo", f"100644,{blob},unrelated.txt")
        self.assertStale(saved, result["token"], "inputs")
        result, saved = self.preview()
        self.git("tag", "moved")
        self.assertStale(saved, result["token"], "inputs")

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
        _, working = publish.capture(self.root, head, writes=(INDEX,))
        (self.root / INDEX).write_text("moved\n")
        operation = {"name": "build", "arguments": {}, "conflicts": []}
        with self.assertRaises(catalog.CatalogError) as raised:
            publish.bound_request(self.root, head, operation, working.files, {}, {}, writes=(INDEX,))
        self.assertEqual("capture-race", raised.exception.code)

    def test_detached_head_movement_before_publication_writes_nothing(self):
        self.git("checkout", "-q", "--detach")
        head = self.git("rev-parse", "HEAD").strip()
        moved = self.git("commit-tree", "HEAD^{tree}", "-p", "HEAD", "-m", "moved").strip()
        operation = {"name": "build", "arguments": {}, "conflicts": []}
        calls = []

        def compute(paths):
            calls.append(paths)
            if len(calls) == 3:  # preview, in-lock recompute, then the pre-write recheck
                self.git("update-ref", "--no-deref", "HEAD", moved)
            manifest, working = publish.capture(self.root, head, writes=(INDEX,))
            before = {INDEX: working.files.get(INDEX)}
            after = {INDEX: catalog.parse_catalog(working).tsv()}
            return publish.request(self.root, operation, manifest, before, after), before, after

        req, before, after = compute([])
        saved = self.outside / "build.json"
        saved.write_text(json.dumps(publish.presentation(req, before, after, False)))
        with self.assertRaises(catalog.CatalogError) as raised:
            publish.apply(self.root, saved, publish.token(req), operation, compute)
        self.assertEqual("capture-race", raised.exception.code)
        self.assertEqual(3, len(calls))
        self.assertEqual(b"stale\n", (self.root / INDEX).read_bytes())
        self.assertFalse(publish.journal_path(self.root).exists())

    def test_new_untracked_definition_invalidates(self):
        result, saved = self.preview()
        (self.root / "systura/example/requirements/R9-new.md").write_text("# R9 New\n")
        error = self.apply(saved, result["token"], code=2)["error"]
        self.assertEqual("invalid-catalog", error["code"])  # unindexed definition rejected first
        self.assertEqual(b"stale\n", (self.root / INDEX).read_bytes())


class WriterTests(Repository):
    def test_contention_and_remaining_journal_refuse_without_writing(self):
        result, saved = self.preview()
        with publish.writer_lock(self.root):
            self.assertEqual("writer-busy", self.apply(saved, result["token"], code=2)["error"]["code"])
        journal = publish.journal_path(self.root)
        journal.write_text(json.dumps({INDEX: {"before": publish.encode(b"stale\n"),
                                               "after": publish.encode(b"partial\n")}}))
        self.assertEqual("recovery-required", self.apply(saved, result["token"], code=2)["error"]["code"])
        self.assertEqual(b"stale\n", (self.root / INDEX).read_bytes())

    def test_interrupted_build_is_recovered_by_maintenance_recover(self):
        journal = publish.journal_path(self.root)
        (self.root / INDEX).write_text("partial\n")
        journal.write_text(json.dumps({INDEX: {"before": publish.encode(b"stale\n"),
                                               "after": publish.encode(b"partial\n")}}))
        result = self.run_cli(MAINTAIN, "recover", "--apply")
        self.assertEqual(b"stale\n", (self.root / INDEX).read_bytes())
        self.assertFalse(journal.exists())
        self.assertIn(INDEX, result["recovered"])
        self.assertEqual(".git/systura-maintenance.json", result["journal"])
        self.assertEqual("recovery", result["state"])

    def test_every_preview_refuses_unfinished_journal_uniformly(self):
        journal = publish.journal_path(self.root)
        journal.write_text(json.dumps({INDEX: {"before": publish.encode(b"stale\n"),
                                               "after": publish.encode(b"partial\n")}}))
        for script, args in ((RELATIONSHIPS, ("build",)),
                             (pin.REVIEW, ("preview-revision", "R1", "--non-material")),
                             (MAINTAIN, ("reindex", "--non-material"))):
            with self.subTest(args=args):
                error = self.run_cli(script, *args, code=2)["error"]
                self.assertEqual(("recovery-required", ".git/systura-maintenance.json"),
                                 (error["code"], error["detail"].get("location")))
        self.assertEqual(b"stale\n", (self.root / INDEX).read_bytes())

    def test_later_edit_refuses_recovery_and_keeps_journal(self):
        journal = publish.journal_path(self.root)
        (self.root / INDEX).write_text("someone else\n")
        journal.write_text(json.dumps({INDEX: {"before": publish.encode(b"stale\n"),
                                               "after": publish.encode(b"partial\n")}}))
        result = self.run_cli(MAINTAIN, "recover", "--apply", code=2)
        self.assertEqual("unsafe-recovery", result["error"]["code"])
        self.assertTrue(journal.exists())
        self.assertEqual(b"someone else\n", (self.root / INDEX).read_bytes())

    def test_invalid_working_catalog_blocks_preview_and_apply(self):
        result, saved = self.preview()
        decision = self.root / "systura/example/decisions/D1-record.md"
        decision.write_text(decision.read_text().replace("R1@1", "R1@01"))
        self.assertEqual("invalid-catalog", self.apply(saved, result["token"], code=2)["error"]["code"])
        self.assertEqual("invalid-catalog", self.run_cli(RELATIONSHIPS, "build", code=2)["error"]["code"])
        self.assertEqual(b"stale\n", (self.root / INDEX).read_bytes())


EXAMPLES = r"""
set -e
python3 scripts/systura_review.py --root "$REPO" resolve R1@1 --content > "$OUT/resolve.json"
python3 scripts/systura_review.py --root "$REPO" history R1 > "$OUT/history.json"
python3 scripts/systura_review.py --root "$REPO" status --all --state working > "$OUT/status.json"
python3 scripts/systura_review.py --root "$REPO" preview-pin D1 depends-on D2 \
  --revision 1 --affirm-reconciled --source-classification non-material > "$OUT/pin.json"
TOK=$(python3 -c 'import json, sys; print(json.load(open(sys.argv[1]))["token"])' "$OUT/pin.json")
python3 scripts/systura_review.py --root "$REPO" apply-pin --preview "$OUT/pin.json" --token "$TOK" > "$OUT/applied.json"
python3 scripts/systura_relationships.py --root "$REPO" check --state head > "$OUT/check.json"
"""


class CrossProcessExampleTests(pin.Repository):
    """plan/cli.md examples, exact spellings, executed by an independent shell."""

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
        self.assertIn("[D2@1 — Store]", self.read(pin.D1))
        self.assertEqual("", before)
        self.assertEqual([f" M {pin.D1}"], self.git("status", "--porcelain").splitlines())


class CliUsageTests(pin.Repository):
    def assertUsage(self, *args):
        result = subprocess.run([sys.executable, pin.REVIEW, "--root", self.root, *args],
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
                self.assertUsage(*args)
        self.assertEqual("", self.git("status", "--porcelain"))


class AuthoringWriterTests(pin.Repository):
    def preview(self):
        result = self.run_cli("preview-pin", *pin.CLEAN)
        saved = self.outside / "pin.json"
        saved.write_text(json.dumps(result))
        return result, saved

    def apply(self, saved, token, code=0):
        return self.run_cli("apply-pin", "--preview", saved, "--token", token, code=code)

    def test_contention_and_remaining_journal_refuse_pin_without_writing(self):
        original = self.read(pin.D1)
        result, saved = self.preview()
        with publish.writer_lock(self.root):
            self.assertEqual("writer-busy", self.apply(saved, result["token"], code=2)["error"]["code"])
        publish.journal_path(self.root).write_text(json.dumps(
            {pin.D1: {"before": publish.encode(original.encode()), "after": publish.encode(b"partial\n")}}))
        self.assertEqual("recovery-required", self.apply(saved, result["token"], code=2)["error"]["code"])
        self.assertEqual(original, self.read(pin.D1))

    def test_interrupted_pin_recovers_and_later_edit_refuses(self):
        original = self.read(pin.D1)
        journal = publish.journal_path(self.root)
        entry = {pin.D1: {"before": publish.encode(original.encode()), "after": publish.encode(b"partial\n")}}
        self.write(pin.D1, "partial\n")
        journal.write_text(json.dumps(entry))
        subprocess.run([sys.executable, MAINTAIN, "--root", self.root, "recover", "--apply"], check=True,
                       capture_output=True)
        self.assertEqual(original, self.read(pin.D1))
        self.assertFalse(journal.exists())
        self.write(pin.D1, "someone else\n")
        journal.write_text(json.dumps(entry))
        result = subprocess.run([sys.executable, MAINTAIN, "--root", self.root, "recover", "--apply"],
                                capture_output=True)
        self.assertEqual(2, result.returncode)
        self.assertTrue(journal.exists())
        self.assertEqual("someone else\n", self.read(pin.D1))
        journal.unlink()
        self.write(pin.D1, original)
        result, saved = self.preview()  # recovered state publishes normally
        self.assertTrue(self.apply(saved, result["token"])["applied"])


class CanonicalTests(unittest.TestCase):
    def test_canonical_form_and_strict_parser(self):
        self.assertEqual(b'{"a":[1,true,null],"b":"\xc3\xa9"}', publish.canonical({"b": "é", "a": [1, True, None]}))
        for bad in ('{"a":1,"a":2}', '{"a":1.5}', '{"a":NaN}'):
            with self.subTest(bad=bad), self.assertRaises(ValueError):
                publish.strict_load(bad)


if __name__ == "__main__":
    unittest.main()
