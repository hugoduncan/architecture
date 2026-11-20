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
                result = subprocess.run([sys.executable, scripts / f"systura_{entry}.py",
                                         "--root", self.root, *arguments],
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
from scripts import systura_cli as cli, systura_review as review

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
raise SystemExit(review.main(["--root", sys.argv[1], "revision", "R1",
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
                                [sys.executable, str(script), "--root", str(self.root), *arguments],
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
            [sys.executable, str(MAINTAIN), "--root", str(self.root), "reindex", "--non-material"],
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
    def apply_current(self, compute):
        # Use real proposal builders and preserve unrelated working and staged bytes.
        self.write("notes.txt", "Staged note.\n")
        self.git("add", "notes.txt")
        self.write("notes.txt", "Unstaged note.\n")
        head = self.git("rev-parse", "HEAD")
        index = tree_state(self.root)[1]
        proposed = compute()
        operation = proposed.request["operation"]
        scope = operation["name"].removeprefix("preview-")
        arguments = operation["arguments"]
        if scope == "pin":
            command = ["pin", arguments["source"], arguments["kind"], arguments["target"],
                       "--revision", str(arguments["revision"]), "--affirm-reconciled",
                       "--source-classification", arguments["source-classification"]]
        elif scope == "init-marker":
            command = [scope, arguments["id"], "--path", arguments["path"]]
        else:
            command = [scope]
            if "id" in arguments:
                command.append(arguments["id"])
            for key in ("title", "path"):
                if key in arguments:
                    command.extend(["--" + key, arguments[key]])
            if arguments.get("non-material"):
                command.append("--non-material")
        entry = "review" if scope in ("pin", "init-marker") else (
            "relationships" if scope == "build" else "maintain")
        script = Path(__file__).resolve().parents[1] / "scripts" / f"systura_{entry}.py"

        def invoke(*extra):
            process = subprocess.run([sys.executable, script, "--root", self.root,
                                      *command, *extra], capture_output=True, text=True)
            self.assertEqual(0, process.returncode, process.stdout + process.stderr)
            return json.loads(process.stdout)

        state = tree_state(self.root)
        preview = invoke()
        self.assertEqual(state, tree_state(self.root))
        written = invoke("--apply")
        for result, effect in ((preview, "preview"), (written, "write")):
            self.assertEqual(effect, result["effect"])
            self.assertEqual(effect == "write", result["applied"])
            self.assertEqual(scope, result["scope"])
            self.assertEqual({**proposed.request["operation"], "name": scope},
                             result["operation"])
            self.assertEqual([item["path"] for item in proposed.request["proposal"]],
                             result["changed"])
            self.assertEqual(publish.diffs(proposed.before, proposed.after), result["diffs"])
            self.assertNotIn("request", result)
            self.assertNotIn("token", result)
        self.assertEqual(head, self.git("rev-parse", "HEAD"))
        self.assertEqual(index, tree_state(self.root)[1])
        self.assertEqual("Unstaged note.\n", self.read("notes.txt"))
        self.assertFalse(publish.journal_path(self.root).exists())
        return proposed

    def test_pin_proposal_publishes_without_saved_request(self):
        from tests.systura_fixtures import D1

        root, head = catalog.repository(self.root)
        arguments = authoring.pin_arguments("D1", "depends-on", "D2", 1, "non-material")
        self.apply_current(lambda: authoring.pin_proposal(root, head, arguments, []))
        self.assertIn("[D2@1", self.read(D1))
        self.assertIn("Revision: 1", self.read(D1))

    def test_init_proposal_publishes_definition_and_indexes(self):
        path = "systura/decisions/example/requirements/R5-new.md"
        self.write(path, "# R5 New\n\nDraft.\n")
        root, head = catalog.repository(self.root)
        arguments = authoring.init_arguments("R5", path)
        self.apply_current(lambda: authoring.init_proposal(root, head, arguments, []))
        self.assertIn("Revision: 1", self.read(path))
        self.assertIn(path, self.read("systura/decisions/requirements-index.tsv"))

    def test_maintenance_proposals_publish_navigation_and_lifecycle(self):
        from scripts import systura_maintain as maintain

        root, head = catalog.repository(self.root)
        operations = (
            ("change", {"id": "R1", "title": "Find all records", "non-material": True}),
            ("retire", {"id": "R1"}),
            ("restore", {"id": "R1"}),
            ("reindex", {"non-material": True}),
        )
        for name, arguments in operations:
            with self.subTest(operation=name):
                operation = {"name": name, "arguments": arguments, "conflicts": []}
                self.apply_current(lambda: maintain.proposal(root, head, operation))
                selected = catalog.parse_catalog(catalog.working_snapshot(root))
                self.assertEqual("retired" if name == "retire" else "active",
                                 selected.records["R1"].lifecycle)
                self.assertEqual("Find all records", selected.records["R1"].title)
                self.assertEqual(selected.tsv(), (root / catalog.RELATIONSHIP_INDEX).read_bytes())
                # A subsequent lifecycle change requires a committed transition.
                if name != "reindex":
                    self.commit()
                root, head = catalog.repository(self.root)

    def test_relationship_build_repairs_drift_without_saved_request(self):
        from scripts import systura_relationships as relationships

        self.write(catalog.RELATIONSHIP_INDEX, "")
        root, head = catalog.repository(self.root)
        operation = {"name": "build", "arguments": {}, "conflicts": []}
        before = tree_state(self.root)
        preview = relationships.proposal(root, head, operation)
        self.assertEqual(before, tree_state(self.root))
        self.assertNotEqual(preview.before, preview.after)
        applied = self.apply_current(lambda: relationships.proposal(root, head, operation))
        selected = catalog.parse_catalog(catalog.working_snapshot(root))
        self.assertEqual(selected.tsv(), (root / catalog.RELATIONSHIP_INDEX).read_bytes())
        self.assertEqual([catalog.RELATIONSHIP_INDEX],
                         [item["path"] for item in applied.request["proposal"]])


class DirectRecoveryTests(PinRepository):
    def recover_cli(self, *, code=0):
        script = Path(__file__).resolve().parents[1] / "scripts/systura_maintain.py"
        result = subprocess.run(
            [sys.executable, str(script), "--root", str(self.root), "recover", "--apply"],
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
