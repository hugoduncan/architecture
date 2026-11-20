"""Invocation-local publication with real catalogs and Git; no mocks."""


import json
from pathlib import Path
import subprocess
import sys

from scripts import systura_authoring as authoring
from scripts import systura_catalog as catalog
from scripts import systura_cli as cli
from scripts import systura_publish as publish
from tests.systura_fixtures import R1, PinRepository, tree_state


class DirectPublicationTests(PinRepository):
    def proposal(self, material=True):
        root, head = catalog.repository(self.root)
        arguments = authoring.revision_arguments(
            "R1", material, "continuing-requirement" if material else None)
        return authoring.revision_proposal(root, head, arguments, [])

    def test_direct_result_preview_and_write_keep_capture_internal(self):
        root, head = catalog.repository(self.root)
        original = tree_state(root)
        command = ("revision", "R1", "--material", "--reason", "continuing-requirement")
        preview = self.run_cli(*command)
        self.assertEqual(original, tree_state(root))
        self.write(R1, self.read(R1).replace("Text.", "Current text."))
        index = tree_state(root)[1]
        written = self.run_cli(*command, "--apply")
        for result, effect, applied in ((preview, "preview", False), (written, "write", True)):
            self.assertEqual("systura/2", result["format"])
            self.assertEqual("working", result["state"])
            self.assertEqual("revision", result["scope"])
            self.assertEqual("revision", result["operation"]["name"])
            self.assertEqual(effect, result["effect"])
            self.assertIs(applied, result["applied"])
            self.assertEqual([R1], result["changed"])
            self.assertIn("+Revision: 2", result["diffs"][R1])
            self.assertNotIn("request", result)
            self.assertNotIn("token", result)
        self.assertIn("R1", written["pending"])
        self.assertIn("Current text.", self.read(R1))
        self.assertEqual(index, tree_state(root)[1])
        self.assertEqual(head, self.git("rev-parse", "HEAD").strip())
        self.assertFalse(publish.journal_path(root).exists())

    def test_obsolete_syntax_is_usage_and_preserves_state(self):
        scripts = Path(__file__).resolve().parents[1] / "scripts"
        cases = (
            ("review", ["preview-pin"]), ("review", ["apply-pin"]),
            ("review", ["preview-revision"]), ("review", ["apply-revision"]),
            ("review", ["preview-init-marker"]),
            ("review", ["init-marker", "--preview", "old.json", "--token", "old"]),
            ("maintain", ["reindex", "--non-material", "--apply", "--preview", "old.json"]),
            ("relationships", ["build", "--apply", "--token", "old"]),
        )
        self.write("old.json", "Inert caller file.\n")
        before, head = tree_state(self.root), self.git("rev-parse", "HEAD")
        for entry, arguments in cases:
            with self.subTest(entry=entry, arguments=arguments):
                result = subprocess.run([sys.executable, scripts / "systura.py",
                                         "--root", self.root, "decisions", entry, *arguments],
                                        capture_output=True, text=True)
                self.assertEqual(2, result.returncode, result.stdout + result.stderr)
                self.assertEqual("usage", json.loads(result.stdout)["error"]["code"])
                self.assertEqual(before, tree_state(self.root))
                self.assertEqual(head, self.git("rev-parse", "HEAD"))
                self.assertFalse(publish.journal_path(self.root).exists())

    def test_apply_uses_current_inputs_not_an_earlier_preview(self):
        earlier = self.proposal()
        self.write(R1, self.read(R1).replace("Text.", "Edited."))
        head = self.git("rev-parse", "HEAD")
        index = tree_state(self.root)[1]
        with publish.operation_lock(self.root):
            current = self.proposal()
            applied = publish.apply_proposal(self.root, current, self.proposal)
        self.assertNotEqual(earlier.request, applied.request)
        self.assertIn("Edited.", self.read(R1))
        self.assertIn("Revision: 2", self.read(R1))
        self.assertEqual(head, self.git("rev-parse", "HEAD"))
        self.assertEqual(index, tree_state(self.root)[1])
        self.assertFalse(publish.journal_path(self.root).exists())

    def test_changed_proposal_bytes_refuse_publication(self):
        state = tree_state(self.root)
        head = self.git("rev-parse", "HEAD")
        for material in (True, False):
            for field in ("before", "after"):
                with self.subTest(material=material, field=field):
                    with publish.operation_lock(self.root):
                        proposed = self.proposal(material)
                        getattr(proposed, field)[R1] = b"Invalid definition bytes.\n"
                        with self.assertRaises(catalog.CatalogError) as raised:
                            publish.apply_proposal(
                                self.root, proposed, lambda: self.proposal(material))
                    self.assertEqual("capture-race", raised.exception.code)
                    self.assertEqual(state, tree_state(self.root))
                    self.assertEqual(head, self.git("rev-parse", "HEAD"))
                    self.assertFalse(publish.journal_path(self.root).exists())

    def test_changes_after_invocation_capture_refuse_even_for_no_op(self):
        for material in (True, False):
            with self.subTest(material=material):
                with publish.operation_lock(self.root):
                    proposed = self.proposal(material)
                    self.write(R1, self.read(R1) + "\nExternal edit.\n")
                    state = tree_state(self.root)
                    with self.assertRaises(catalog.CatalogError) as raised:
                        publish.apply_proposal(self.root, proposed,
                                               lambda: self.proposal(material))
                self.assertEqual("capture-race", raised.exception.code)
                self.assertEqual(state, tree_state(self.root))
                self.assertFalse(publish.journal_path(self.root).exists())

    def assert_capture_change_refused(self, change):
        # Exercise real input changes between proposal capture and publication.
        root, head = catalog.repository(self.root)
        conflict_file = self.outside / "conflicts.json"
        conflict_file.write_text('{"format":"systura-conflicts/1","conflicts":[]}')
        arguments = authoring.revision_arguments("R1", True, "continuing-requirement")

        def compute():
            return authoring.revision_proposal(root, head, arguments, [str(conflict_file)])

        with publish.operation_lock(root):
            proposed = compute()
            change(conflict_file)
            state = tree_state(root)
            current_head = self.git("rev-parse", "HEAD")
            conflict_bytes = conflict_file.read_bytes()
            with self.assertRaises(catalog.CatalogError) as raised:
                publish.apply_proposal(root, proposed, compute)
        self.assertEqual("capture-race", raised.exception.code)
        self.assertEqual(state, tree_state(root))
        self.assertEqual(current_head, self.git("rev-parse", "HEAD"))
        self.assertEqual(conflict_bytes, conflict_file.read_bytes())
        self.assertFalse(publish.journal_path(root).exists())

    def test_head_change_refuses_publication(self):
        self.assert_capture_change_refused(
            lambda _: self.git("commit", "--allow-empty", "-qm", "External commit"))

    def test_staged_unrelated_change_refuses_publication(self):
        def stage(_):
            self.write("notes.txt", "External staged note.\n")
            self.git("add", "notes.txt")

        self.assert_capture_change_refused(stage)

    def test_retained_ref_change_refuses_publication(self):
        self.assert_capture_change_refused(lambda _: self.git("branch", "external"))

    def test_conflict_file_byte_change_refuses_publication(self):
        # The assertion is unchanged, but the exact invocation input has changed.
        self.assert_capture_change_refused(
            lambda path: path.write_bytes(path.read_bytes() + b"\n"))

    def test_symlink_replacement_refuses_publication_without_touching_target(self):
        # A destination changed after capture must not redirect publication outside the repo.
        destination = self.root / R1
        external = self.outside / "external-record.md"
        external.write_bytes(destination.read_bytes())
        head = self.git("rev-parse", "HEAD")
        with publish.operation_lock(self.root):
            proposed = self.proposal()
            destination.unlink()
            destination.symlink_to(external)
            state = tree_state(self.root)
            external_bytes = external.read_bytes()
            with self.assertRaises(catalog.CatalogError) as raised:
                publish.apply_proposal(self.root, proposed, self.proposal)
        self.assertEqual("invalid-catalog", raised.exception.code)
        self.assertTrue(destination.is_symlink())
        self.assertEqual(external, destination.readlink())
        self.assertEqual(external_bytes, external.read_bytes())
        self.assertEqual(state, tree_state(self.root))
        self.assertEqual(head, self.git("rev-parse", "HEAD"))
        self.assertFalse(publish.journal_path(self.root).exists())

    def test_target_becoming_pending_during_pin_publication_refuses_write(self):
        from tests.systura_fixtures import D2

        root, head = catalog.repository(self.root)
        arguments = authoring.pin_arguments("D1", "depends-on", "D2", 1, "non-material")

        def compute():
            return authoring.pin_proposal(root, head, arguments, [])

        with publish.operation_lock(root):
            proposed = compute()
            self.write(D2, self.read(D2) + "\nUncommitted target change.\n")
            state = tree_state(root)
            with self.assertRaises(catalog.CatalogError) as raised:
                publish.apply_proposal(root, proposed, compute)
        self.assertEqual("invalid-pin", raised.exception.code)
        self.assertEqual(state, tree_state(root))
        self.assertEqual(head, self.git("rev-parse", "HEAD").strip())
        self.assertFalse(publish.journal_path(root).exists())

    def test_source_revision_change_requires_new_semantic_classification(self):
        from tests.systura_fixtures import D1

        root, head = catalog.repository(self.root)
        arguments = authoring.pin_arguments("D1", "depends-on", "D2", 1, "non-material")

        def compute():
            return authoring.pin_proposal(root, head, arguments, [])

        with publish.operation_lock(root):
            proposed = compute()
            self.bump(D1, 1, 2)
            state = tree_state(root)
            with self.assertRaises(catalog.CatalogError) as raised:
                publish.apply_proposal(root, proposed, compute)
        self.assertEqual("prepared-revision-required", raised.exception.code)
        self.assertEqual(state, tree_state(root))
        self.assertEqual(head, self.git("rev-parse", "HEAD").strip())
        self.assertFalse(publish.journal_path(root).exists())

    def test_direct_publication_keeps_operation_lock_through_recheck_and_result(self):
        # Trace pauses execution, but does not replace collaborators or acquire a lock.
        # The child runs the real dispatcher, publication, and result construction.
        from tests.systura_fixtures import MAINTAIN, REVIEW
        import selectors

        driver = """
import sys
from scripts import systura_cli as cli, systura

def pause(frame, event, arg):
    if event == "call" and frame.f_code.co_name == "recheck" and frame.f_globals.get("__name__") == "scripts.systura_publish":
        phase = "recheck"
    elif event == "call" and frame.f_code is cli.envelope.__code__ and frame.f_locals.get("effect") == "write":
        phase = "result"
    else:
        return pause
    print(phase, flush=True)
    if sys.stdin.readline().strip() != "continue":
        raise RuntimeError("missing test synchronization")
    return pause

sys.settrace(pause)
raise SystemExit(systura.main(["--root", sys.argv[1], "decisions", "review", "revision", "R1",
                             "--material", "--reason", "continuing-requirement", "--apply"]))
"""
        head = self.git("rev-parse", "HEAD")
        index = tree_state(self.root)[1]
        with subprocess.Popen([sys.executable, "-u", "-c", driver, str(self.root)],
                              stdin=subprocess.PIPE, stdout=subprocess.PIPE,
                              stderr=subprocess.PIPE, text=True) as child:
            try:
                with selectors.DefaultSelector() as ready:
                    ready.register(child.stdout, selectors.EVENT_READ)
                    for phase in ("recheck", "result"):
                        self.assertTrue(ready.select(timeout=20), f"timeout waiting for {phase}")
                        self.assertEqual(phase, child.stdout.readline().strip())
                        if phase == "result":
                            self.assertIn("Revision: 2", self.read(R1))
                        for script, arguments in ((REVIEW, ("graph",)),
                                                  (MAINTAIN, ("reindex", "--non-material"))):
                            result = subprocess.run(
                                [sys.executable, str(REVIEW.parent / "systura.py"), "--root", str(self.root),
                                 "decisions", script.stem.removeprefix("systura_"), *arguments],
                                capture_output=True, text=True, timeout=10)
                            self.assertEqual(2, result.returncode, result.stdout + result.stderr)
                            self.assertEqual("writer-busy", json.loads(result.stdout)["error"]["code"])
                        child.stdin.write("continue\n")
                        child.stdin.flush()
                output, errors = child.communicate(timeout=20)
                self.assertEqual(0, child.returncode, output + errors)
                self.assertTrue(json.loads(output)["applied"])
            finally:
                if child.poll() is None:
                    child.kill()
                    child.communicate()
        self.assertIn("Revision: 2", self.read(R1))
        self.assertEqual(head, self.git("rev-parse", "HEAD"))
        self.assertEqual(index, tree_state(self.root)[1])
        self.assertFalse(publish.journal_path(self.root).exists())
        self.assertEqual("complete", self.run_cli("graph")["scope"])
        admitted = subprocess.run(
            [sys.executable, str(MAINTAIN.parent / "systura.py"), "--root", str(self.root), "decisions", "maintain", "reindex", "--non-material"],
            capture_output=True, text=True, timeout=10)
        self.assertEqual(0, admitted.returncode, admitted.stdout + admitted.stderr)

    def test_unfinished_journal_refuses_direct_publication(self):
        proposed = self.proposal()
        journal = publish.journal_path(self.root)
        journal.write_text("{}")
        state = tree_state(self.root)
        with publish.operation_lock(self.root):
            with self.assertRaises(catalog.CatalogError) as raised:
                publish.apply_proposal(self.root, proposed, self.proposal)
        self.assertEqual("recovery-required", raised.exception.code)
        self.assertEqual("{}", journal.read_text())
        self.assertEqual(state, tree_state(self.root))


class DirectFamilyTests(PinRepository):
    def apply_current(self, entry, command, arguments, changes):
        """Explicit public inputs and fixture-authored output bytes, not proposals."""
        import difflib

        self.write("notes.txt", "Staged note.\n")
        self.git("add", "notes.txt")
        self.write("notes.txt", "Unstaged note.\n")
        head = self.git("rev-parse", "HEAD")
        state = tree_state(self.root)
        expected_files = dict(state[0])
        expected_diffs = {}
        for path, after in changes.items():
            before = expected_files.get(path)
            self.assertNotEqual(before, after, path)
            expected_diffs[path] = "".join(difflib.unified_diff(
                [] if before is None else before.decode().splitlines(keepends=True),
                [] if after is None else after.decode().splitlines(keepends=True),
                fromfile="/dev/null" if before is None else path,
                tofile="/dev/null" if after is None else path))
            if after is None:
                expected_files.pop(path)
            else:
                expected_files[path] = after
        script = Path(__file__).resolve().parents[1] / "scripts" / "systura.py"
        for mode, effect in (((), "preview"), (("--apply",), "write")):
            process = subprocess.run([sys.executable, script, "--root", self.root,
                                      "decisions", entry, *command, *mode], capture_output=True, text=True)
            self.assertEqual(0, process.returncode, process.stdout + process.stderr)
            result = json.loads(process.stdout)
            self.assertEqual(effect, result["effect"])
            self.assertEqual(effect == "write", result["applied"])
            self.assertEqual(command[0], result["scope"])
            self.assertEqual({"name": command[0], "arguments": arguments, "conflicts": []},
                             result["operation"])
            self.assertEqual(sorted(changes), result["changed"])
            self.assertEqual(expected_diffs, result["diffs"])
            self.assertNotIn("request", result)
            self.assertNotIn("token", result)
            self.assertEqual((state[0] if effect == "preview" else expected_files, state[1]),
                             tree_state(self.root))
            self.assertEqual(head, self.git("rev-parse", "HEAD"))
            self.assertFalse(publish.journal_path(self.root).exists())

    def test_pin_proposal_publishes_without_saved_request(self):
        from tests.systura_fixtures import D1

        self.apply_current("review",
                           ("pin", "D1", "depends-on", "D2", "--revision", "1",
                            "--affirm-reconciled", "--source-classification", "non-material"),
                           {"source": "D1", "kind": "depends-on", "target": "D2", "revision": 1,
                            "affirm-reconciled": True, "source-classification": "non-material"},
                           {D1: self.read(D1).replace("[D2 —", "[D2@1 —").encode()})

    def test_init_proposal_publishes_definition_and_indexes(self):
        path = "systura/decisions/example/requirements/R5-new.md"
        index = "systura/decisions/requirements-index.tsv"
        self.write(path, "# R5 New\n\nDraft.\n")
        self.apply_current("review", ("init-marker", "R5", "--path", path),
                           {"id": "R5", "path": path},
                           {path: b"# R5 New\n\nRevision: 1\n\nDraft.\n",
                            index: (self.read(index) + f"R5\texample\tNew\t{path}\n").encode()})

    def test_maintenance_proposals_publish_navigation_and_lifecycle(self):
        from tests.systura_fixtures import D1

        index = "systura/decisions/requirements-index.tsv"
        archived_index = "systura/decisions/archived/requirements-index.tsv"
        archived = R1.replace("/R1-record.md", "/archived/R1-record.md")
        title = "Find all records"
        self.apply_current("maintain", ("change", "R1", "--title", title, "--non-material"),
                           {"id": "R1", "title": title, "non-material": True},
                           {path: self.read(path).replace("Find records", title).encode()
                            for path in (R1, D1, index)} | {
                               "systura/decisions/decisions-index.tsv":
                               b"D1\texample\tUse index\tsystura/decisions/example/decisions/D1-record.md\n"
                               b"D2\texample\tStore\tsystura/decisions/example/decisions/D2-record.md\n"})
        self.commit()
        row = self.read(index)
        self.apply_current("maintain", ("retire", "R1"), {"id": "R1"},
                           {R1: None, archived: self.read(R1).replace("Revision: 1", "Revision: 2").encode(),
                            index: b"", archived_index: row.replace(R1, archived).encode(),
                            D1: self.read(D1).replace("../requirements/R1-record.md",
                                                     "../requirements/archived/R1-record.md").encode()})
        self.commit()
        self.apply_current("maintain", ("restore", "R1"), {"id": "R1"},
                           {archived: None, R1: self.read(archived).replace("Revision: 2", "Revision: 3").encode(),
                            index: row.encode(), archived_index: b"",
                            D1: self.read(D1).replace("../requirements/archived/R1-record.md",
                                                     "../requirements/R1-record.md").encode()})
        self.commit()
        self.apply_current("maintain", ("reindex", "--non-material"), {"non-material": True}, {})

    def test_relationship_build_repairs_drift_without_saved_request(self):
        path = "systura/decisions/relationships-index.tsv"
        self.write(path, "")
        self.apply_current("relationships", ("build",), {},
                           {path: b"D1\taddresses\tR1\nD1\tdepends-on\tD2\n"})


class DirectRecoveryTests(PinRepository):
    def recover_cli(self, *, code=0):
        script = Path(__file__).resolve().parents[1] / "scripts/systura.py"
        result = subprocess.run(
            [sys.executable, str(script), "--root", str(self.root), "decisions", "maintain", "recover", "--apply"],
            capture_output=True, text=True, timeout=10)
        self.assertEqual(code, result.returncode, result.stdout + result.stderr)
        return json.loads(result.stdout)

    def interrupted_change(self):
        # Represent interruption after one atomic replacement in a multi-file write.
        root, head = catalog.repository(self.root)
        from scripts import systura_maintain as maintain

        operation = {"name": "change", "arguments": {"id": "R1",
                     "title": "Find all records", "non-material": True}, "conflicts": []}
        proposed = maintain.proposal(root, head, operation)
        changed = [name for name in proposed.before
                   if proposed.before[name] != proposed.after[name]]
        self.assertGreater(len(changed), 1)
        journal = publish.journal_path(root)
        journal.write_text(json.dumps({
            name: {"before": publish.encode(proposed.before[name]),
                   "after": publish.encode(proposed.after[name])}
            for name in changed
        }))
        publish.atomic_write(root / changed[0], proposed.after[changed[0]])
        return proposed, changed[0]

    def test_interrupted_direct_proposal_can_be_rolled_back(self):
        self.write("notes.txt", "Staged note.\n")
        self.git("add", "notes.txt")
        self.write("notes.txt", "Working note.\n")
        initial = tree_state(self.root)
        head = self.git("rev-parse", "HEAD")
        proposed, _ = self.interrupted_change()
        result = self.recover_cli()
        self.assertEqual("recovery", result["effect"])
        recovered = result["recovered"]
        self.assertEqual(sorted(name for name in proposed.before
                                if proposed.before[name] != proposed.after[name]), recovered)
        self.assertEqual(initial, tree_state(self.root))
        self.assertEqual(head, self.git("rev-parse", "HEAD"))
        self.assertFalse(publish.journal_path(self.root).exists())

    def test_later_edit_blocks_all_rollback_and_preserves_journal(self):
        _, replaced = self.interrupted_change()
        self.write(replaced, self.read(replaced) + "\nLater external edit.\n")
        initial = tree_state(self.root)
        journal = publish.journal_path(self.root)
        journal_bytes = journal.read_bytes()
        result = self.recover_cli(code=2)
        self.assertEqual("unsafe-recovery", result["error"]["code"])
        self.assertEqual(initial, tree_state(self.root))
        self.assertEqual(journal_bytes, journal.read_bytes())
