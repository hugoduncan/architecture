"""Shared publication family (task 012 S4): real Git repositories, subprocess CLI, no mocks.

Covers `shared_publication_and_recovery` and `preview_tamper_and_replay` for the
relationship-build writer, the plan/cli.md cross-process example spellings run
verbatim through `sh`, CLI usage failures (exit 2, JSON envelope) and authoring
(pin) publication contention.
"""

import copy
import hashlib
import json
import os
import subprocess
import sys
import unittest

from scripts import systura_catalog as catalog
from scripts import systura_capture as capture
from scripts import systura_conflicts as conflicts
from scripts import systura_publish as publish
from tests.systura_fixtures import (CLEAN, D1, INDEX, R1 as R1_PATH, MAINTAIN, RELATIONSHIPS, REVIEW, SCRIPTS,
                                    BuildRepository as Repository,
                                    PinRepository, tree_state)


class RoundTripTests(Repository):
    def test_preview_writes_nothing_and_apply_publishes_through_journal(self):
        result, saved = self.preview()
        request = result["request"]
        # plan/publication.md: TOK = lowercase SHA-256 of the frozen canonical JSON of the request.
        frozen = json.dumps(request, sort_keys=True, separators=(",", ":"),
                            ensure_ascii=False, allow_nan=False).encode("utf-8")
        self.assertEqual(hashlib.sha256(frozen).hexdigest(), result["token"])
        self.assertEqual({"version", "repository", "operation", "capture", "proposal"}, set(request))
        self.assertEqual(1, request["version"])
        self.assertEqual({"name": "build", "arguments": {}, "conflicts": []}, request["operation"])
        self.assertEqual({"head", "refs", "history_configuration", "index", "files",
                          "directories", "path_sets", "allocations", "conflicts"},
                         set(request["capture"]))
        self.assertEqual([INDEX], [p["path"] for p in request["proposal"]])
        self.assertEqual(b"stale\n", (self.root / INDEX).read_bytes())
        self.assertFalse(publish.journal_path(self.root).exists())
        applied = self.apply(saved, result["token"])
        self.assertEqual(("write", True, [INDEX], result["token"]),
                         (applied["effect"], applied["applied"], applied["changed"], applied["token"]))
        self.assertEqual(b"D1\taddresses\tR1\nD1\taffects\tQ1\n", (self.root / INDEX).read_bytes())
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
        self.assertEqual("usage", self.apply(saved, result["token"], code=2)["error"]["code"])

    def test_malformed_saved_response_is_usage(self):
        result, saved = self.preview()
        saved.write_text('{"token": "a", "token": "b"}')
        self.assertEqual("usage", self.apply(saved, result["token"], code=2)["error"]["code"])
        saved.write_text(json.dumps({**result, "request": {**result["request"], "version": 1.0}}))
        self.assertEqual("usage", self.apply(saved, result["token"], code=2)["error"]["code"])
        saved.write_text(json.dumps({**result, "request": {**result["request"], "version": float("nan")}}))
        self.assertIn("NaN", saved.read_text())
        self.assertEqual("usage", self.apply(saved, result["token"], code=2)["error"]["code"])

    def test_source_only_staged_only_and_ref_only_changes_invalidate(self):
        decision = self.root / "systura/decisions/example/decisions/D1-record.md"
        original = decision.read_text()
        result, saved = self.preview()
        decision.write_text(original.replace("Text.", "Edited."))
        self.assertStale(saved, result["token"], "inputs")
        decision.write_text(original)
        self.assertStale(saved, result["token"], "inputs")  # identical bytes, new lstat identity
        result, saved = self.preview()
        blob = self.git("rev-parse", "HEAD:systura/decisions/example/decisions/D1-record.md").strip()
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
        result, saved = self.preview()
        (self.root / "systura/decisions/example/requirements/R9-new.md").write_text("# R9 New\n")
        error = self.apply(saved, result["token"], code=2)["error"]
        self.assertEqual("invalid-catalog", error["code"])  # unindexed definition rejected first
        self.assertEqual(b"stale\n", (self.root / INDEX).read_bytes())


class WriterTests(Repository):
    def test_contention_and_remaining_journal_refuse_without_writing(self):
        result, saved = self.preview()
        with publish.operation_lock(self.root):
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
                             (REVIEW, ("preview-revision", "R1", "--non-material")),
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
        decision = self.root / "systura/decisions/example/decisions/D1-record.md"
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


class CrossProcessExampleTests(PinRepository):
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
        self.assertIn("[D2@1 — Store]", self.read(D1))
        self.assertEqual("", before)
        self.assertEqual([f" M {D1}"], self.git("status", "--porcelain").splitlines())


class CliUsageTests(PinRepository):
    def assertUsage(self, *args):
        result = subprocess.run([sys.executable, REVIEW, "--root", self.root, *args],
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
    def preview(self):
        result = self.run_cli("preview-pin", *CLEAN)
        saved = self.outside / "pin.json"
        saved.write_text(json.dumps(result))
        return result, saved

    def apply(self, saved, token, code=0):
        return self.run_cli("apply-pin", "--preview", saved, "--token", token, code=code)

    def test_contention_and_remaining_journal_refuse_pin_without_writing(self):
        original = self.read(D1)
        result, saved = self.preview()
        with publish.operation_lock(self.root):
            self.assertEqual("writer-busy", self.apply(saved, result["token"], code=2)["error"]["code"])
        publish.journal_path(self.root).write_text(json.dumps(
            {D1: {"before": publish.encode(original.encode()), "after": publish.encode(b"partial\n")}}))
        self.assertEqual("recovery-required", self.apply(saved, result["token"], code=2)["error"]["code"])
        self.assertEqual(original, self.read(D1))

    def test_allocating_writers_refuse_contention_and_remaining_journal(self):
        draft = "systura/decisions/example/requirements/R5-new.md"
        cases = (
            ("apply-revision", REVIEW, ("preview-revision", "R1", "--material", "--reason",
                                        "continuing-requirement"), ("apply-revision",), None),
            ("init-marker", REVIEW, ("preview-init-marker", "R5", "--path", draft),
             ("init-marker",), draft),
            ("retire", MAINTAIN, ("retire", "R1"), ("retire", "R1", "--apply"), None),
            ("change", MAINTAIN, ("change", "D2", "--title", "Other", "--non-material"),
             ("change", "D2", "--title", "Other", "--non-material", "--apply"), None))
        journal = publish.journal_path(self.root)
        for name, script, preview, apply, extra in cases:
            with self.subTest(writer=name):
                if extra:
                    self.write(extra, "# R5 New\n\n## Subject\n\nDraft.\n")
                result = self.cli(script, *preview)
                saved = self.outside / f"{name}.json"
                saved.write_text(json.dumps(result))
                run = lambda: self.cli(script, *apply, "--preview", saved, "--token", result["token"],
                                       code=2)["error"]["code"]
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

    def cli(self, script, *args, code=0):
        result = subprocess.run([sys.executable, script, "--root", self.root, *args],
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
                self.assert_rejected("preview-pin", *arguments)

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
                self.assert_rejected("preview-revision", "R1", *arguments)

    def assert_rejected(self, *arguments):
        before = tree_state(self.root)
        head = self.git("rev-parse", "HEAD")
        result = self.run_cli(*arguments, code=2)
        self.assertEqual("usage", result["error"]["code"])
        self.assertEqual(before, tree_state(self.root))
        self.assertEqual(head, self.git("rev-parse", "HEAD"))
        self.assertFalse(publish.journal_path(self.root).exists())


class SavedAuthoringRequestTests(PinRepository):
    def test_malformed_requests_with_valid_tokens_are_usage_without_writes(self):
        cases = (
            ('preview-pin', CLEAN, 'apply-pin'),
            ('preview-revision', ('R1', '--material', '--reason', 'continuing-requirement'), 'apply-revision'),
            ('preview-init-marker', ('R5', '--path', 'systura/decisions/example/requirements/R5-new.md'), 'init-marker'),
        )
        for preview, args, apply in cases:
            if preview == 'preview-init-marker':
                self.write('systura/decisions/example/requirements/R5-new.md', '# R5 Draft\n\nDraft.\n')
            response = self.run_cli(preview, *args)
            original = response['request']
            mutations = {
                'missing-arguments': lambda r: r['operation'].update(arguments={}),
                'unknown-argument': lambda r: r['operation']['arguments'].update(extra=True),
                'wrong-argument-type': lambda r: r['operation']['arguments'].update(
                    {next(iter(r['operation']['arguments'])): []}),
                'boolean-version': lambda r: r.update(version=True),
                'unknown-request-field': lambda r: r.update(extra=True),
                'bad-operation-name': lambda r: r['operation'].update(name=[]),
                'bad-conflict-paths': lambda r: r['operation'].update(conflicts=[{}]),
                'bad-proposal': lambda r: r.update(proposal=[{'path': '../outside'}]),
                'bad-head': lambda r: r['capture']['head'].update(oid=[]),
                'bad-index': lambda r: r['capture']['index'].update(entries={}),
                'unknown-file-field': lambda r: r['capture']['files'][0].update(extra=True),
                'bad-path-set': lambda r: r['capture']['path_sets'].update(model=[{}]),
                'bad-allocations': lambda r: r['capture'].update(allocations=[{}]),
                'bad-conflicts': lambda r: r['capture'].update(conflicts=[{}]),
            }
            if preview == 'preview-pin':
                mutations.update({
                    'false-affirmation': lambda r: r['operation']['arguments'].update({'affirm-reconciled': False}),
                    'bad-kind': lambda r: r['operation']['arguments'].update(kind='affects'),
                    'boolean-revision': lambda r: r['operation']['arguments'].update(revision=True),
                    'missing-prepared': lambda r: r['operation']['arguments'].update({'source-classification': 'prepared-material'}),
                    'unexpected-prepared': lambda r: r['operation']['arguments'].update({'prepared-revision': 2}),
                })
            if preview == 'preview-revision':
                mutations.update({
                    'both-classifications': lambda r: r['operation']['arguments'].update({'non-material': True}),
                    'false-material': lambda r: r['operation']['arguments'].update(material=False),
                    'missing-reason': lambda r: r['operation']['arguments'].pop('reason'),
                    'bad-reason': lambda r: r['operation']['arguments'].update(reason=[]),
                })
            for name, mutate in mutations.items():
                with self.subTest(operation=preview, case=name):
                    request = copy.deepcopy(original)
                    mutate(request)
                    frozen = json.dumps(request, sort_keys=True, separators=(',', ':'),
                                        ensure_ascii=False, allow_nan=False).encode('utf-8')
                    token = hashlib.sha256(frozen).hexdigest()
                    saved = self.outside / 'malformed.json'
                    saved.write_text(json.dumps({**response, 'request': request, 'token': token}))
                    before = tree_state(self.root)
                    result = self.run_cli(apply, '--preview', str(saved), '--token', token, code=2)
                    self.assertEqual('usage', result['error']['code'])
                    self.assertEqual(before, tree_state(self.root))
                    self.assertFalse(publish.journal_path(self.root).exists())


if __name__ == "__main__":
    unittest.main()
