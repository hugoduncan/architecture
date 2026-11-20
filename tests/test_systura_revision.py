"""Revision-marker authoring family (task 012 S4): real Git, subprocess CLI, no mocks.

Covers revision preview/direct apply with explicit materiality judgments,
allocation above every retained/staged/working number, the explicit
`--prepared-revision` acknowledgement (`prepared_revision_no_double_allocation`
revision leg) and allocation-scope known conflicts
(`known_conflict_identity_scope` revision leg).
"""

import json

from scripts import systura_publish as publish
from tests.systura_fixtures import D1, R1, PinRepository as Repository, git_in, tree_state


class Revision(Repository):
    def preview(self, *args, code=0):
        return self.run_cli("revision", *args, code=code)

    def apply(self, *args, code=0):
        return self.run_cli("revision", *args, "--apply", code=code)

    def assertError(self, args, code, reason=None, *extra):
        for mode in ((), ("--apply",)):
            with self.subTest(mode=mode):
                before = tree_state(self.root)
                head = self.git("rev-parse", "HEAD")
                result = self.run_cli(*extra, "revision", *args, *mode, code=2)
                self.assertEqual((code, reason),
                                 (result["error"]["code"], result["error"]["detail"].get("reason")), result)
                self.assertEqual(before, tree_state(self.root))
                self.assertEqual(head, self.git("rev-parse", "HEAD"))
                self.assertFalse(publish.journal_path(self.root).exists())


MATERIAL = ("R1", "--material", "--reason", "continuing-requirement")


class RoundTripTests(Revision):
    def test_material_preview_writes_nothing_and_apply_allocates_next_marker(self):
        original = self.read(R1)
        result = self.preview(*MATERIAL)
        self.assertEqual(("revision", "preview", [R1]), (result["scope"], result["effect"], result["changed"]))
        self.assertEqual({"id": "R1", "material": True, "reason": "continuing-requirement"},
                         result["operation"]["arguments"])
        self.assertEqual(original, self.read(R1))
        applied = self.apply(*MATERIAL)
        self.assertEqual(("revision", "write", True, ["R1"]),
                         (applied["scope"], applied["effect"], applied["applied"], applied["pending"]))
        self.assertEqual(original.replace("Revision: 1", "Revision: 2"), self.read(R1))
        self.assertFalse(publish.journal_path(self.root).exists())
        # Repeated application requires an explicit prepared-marker judgment.
        self.assertEqual("prepared-revision-required", self.apply(*MATERIAL, code=2)["error"]["code"])
        self.assertIn("Revision: 2", self.read(R1))

    def test_non_material_retains_committed_marker_as_no_op(self):
        self.write(R1, self.read(R1).replace("Text.", "Clarified."))
        result = self.preview("R1", "--non-material")
        self.assertEqual([], result["changed"])
        self.assertEqual([], self.apply("R1", "--non-material")["changed"])
        self.assertIn("Revision: 1", self.read(R1))

    def test_edit_after_preview_uses_current_source(self):
        self.preview(*MATERIAL)
        edited = self.read(R1).replace("Text.", "Edited.")
        self.write(R1, edited)
        self.apply(*MATERIAL)
        self.assertEqual(edited.replace("Revision: 1", "Revision: 2"), self.read(R1))

    def test_obsolete_apply_syntax_is_rejected_without_writes(self):
        saved = self.outside / "revision.json"
        saved.write_text(json.dumps(self.preview(*MATERIAL)))
        before = tree_state(self.root)
        error = self.run_cli("apply-revision", "--preview", saved, "--token", "obsolete",
                             code=2)["error"]
        self.assertEqual("usage", error["code"])
        self.assertEqual(before, tree_state(self.root))
        self.assertTrue(saved.exists())


class AllocationTests(Revision):
    def test_repeated_preparation_requires_explicit_prepared_number(self):
        result = self.preview(*MATERIAL)
        self.apply(*MATERIAL)
        self.assertError(MATERIAL, "prepared-revision-required")
        self.assertError(("R1", "--non-material"), "prepared-revision-required")
        again = self.preview(*MATERIAL, "--prepared-revision", "2")
        self.assertEqual([], again["changed"])
        self.assertEqual([], self.apply(*MATERIAL, "--prepared-revision", "2")["changed"])
        self.assertEqual([], self.preview("R1", "--non-material", "--prepared-revision", "2")["changed"])
        self.assertError((*MATERIAL, "--prepared-revision", "3"), "invalid-revision", "prepared")

    def test_allocates_above_other_retained_branch(self):
        self.git("checkout", "-qb", "other")
        self.bump(R1, 1, 2)
        self.commit()
        self.bump(R1, 2, 3)
        self.commit()
        self.git("checkout", "-q", "-")
        result = self.preview(*MATERIAL)
        self.apply(*MATERIAL)
        self.assertIn("Revision: 4", self.read(R1))
        self.assertEqual(4, self.run_cli("current", "R1", "--state", "working")["node"]["revision"])

    def test_allocation_on_other_ref_after_preview_uses_current_allocations(self):
        result = self.preview(*MATERIAL)
        self.assertEqual([R1], result["changed"])
        # Commit R1 at Revision: 2 on another ref without touching the worktree or index.
        blob = git_in(self.root, "hash-object", "-w", "--stdin",
                      input=self.read(R1).replace("Revision: 1", "Revision: 2"))
        scratch = self.outside / "scratch-index"
        env = {"GIT_INDEX_FILE": str(scratch)}
        git_in(self.root, "read-tree", "HEAD", extra_env=env)
        git_in(self.root, "update-index", "--cacheinfo", f"100644,{blob.strip()},{R1}", extra_env=env)
        tree = git_in(self.root, "write-tree", extra_env=env).strip()
        commit = git_in(self.root, "commit-tree", tree, "-p", "HEAD", "-m", "other").strip()
        git_in(self.root, "update-ref", "refs/heads/other", commit)
        self.apply(*MATERIAL)
        self.assertIn("Revision: 3", self.read(R1))

    def test_unavailable_current_blobs_refuse_reads_preview_and_apply(self):
        for state in ("head", "index"):
            with self.subTest(state=state):
                if state == "index":
                    self.write(R1, self.read(R1) + "\nStaged prose.\n")
                    self.git("add", R1)
                    # Keep the staged-only blob distinct from HEAD and working bytes.
                    self.write(R1, self.git("show", "HEAD:" + R1))
                result = self.preview(*MATERIAL)
                oid = self.git("rev-parse", ("HEAD:" if state == "head" else ":") + R1).strip()
                path = self.root / ".git" / "objects" / oid[:2] / oid[2:]
                original = path.read_bytes()
                before = tree_state(self.root)
                try:
                    path.unlink()
                    for args in (("history", "R1"), ("validate", "--state", "working"),
                                 ("revision", *MATERIAL),
                                 ("revision", *MATERIAL, "--apply")):
                        response = self.run_cli(*args, code=2)
                        error = response["error"]
                        self.assertEqual("history-unavailable", error["code"])
                        self.assertEqual(state, error["detail"]["input_state"])
                        self.assertEqual(R1, error["detail"]["location"])
                        self.assertEqual(before, tree_state(self.root))
                        self.assertFalse(publish.journal_path(self.root).exists())
                finally:
                    path.write_bytes(original)

    def test_unavailable_retained_objects_refuse_preview_and_apply(self):
        self.git("checkout", "-qb", "other")
        self.bump(R1, 1, 2)
        self.commit()
        commit = self.git("rev-parse", "HEAD").strip()
        self.git("tag", "-a", "retained", "-m", "retained allocation")
        tag = self.git("rev-parse", "refs/tags/retained").strip()
        self.git("checkout", "-q", "-")
        result = self.preview(*MATERIAL)
        before = tree_state(self.root)
        for kind, oid in (("commit", commit), ("tag", tag)):
            path = self.root / ".git" / "objects" / oid[:2] / oid[2:]
            original = path.read_bytes()
            for damage in ("missing", "corrupt"):
                with self.subTest(kind=kind, damage=damage):
                    try:
                        if damage == "missing":
                            path.unlink()
                        else:
                            path.write_bytes(b"corrupt object")
                        preview = self.run_cli("revision", *MATERIAL, code=2)
                        applied = self.apply(*MATERIAL, code=2)
                        for response in (preview, applied):
                            self.assertEqual("history-unavailable", response["error"]["code"])
                        self.assertEqual(before, tree_state(self.root))
                        self.assertFalse(publish.journal_path(self.root).exists())
                    finally:
                        path.write_bytes(original)

    def test_unavailable_independent_retained_trees_refuse_reads_and_writes(self):
        main = self.git("rev-parse", "HEAD").strip()
        self.bump(R1, 1, 2)
        self.git("add", ".")
        tree = self.git("write-tree").strip()
        # No parent: absence must not be accepted as an independent pre-model root.
        side = self.git("commit-tree", tree, "-m", "independent adoption").strip()
        self.git("update-ref", "refs/heads/side", side)
        subtree = self.git("rev-parse", side + ":systura").strip()
        self.git("reset", "--hard", main)
        result = self.preview(*MATERIAL)
        before = tree_state(self.root)
        path = self.root / ".git" / "objects" / subtree[:2] / subtree[2:]
        original = path.read_bytes()
        for damage in ("missing", "corrupt"):
            with self.subTest(damage=damage):
                try:
                    if damage == "missing":
                        path.unlink()
                    else:
                        path.write_bytes(b"corrupt tree")
                    for args in (("history", "R1"), ("revision", *MATERIAL),
                                 ("revision", *MATERIAL, "--apply")):
                        response = self.run_cli(*args, code=2)
                        self.assertEqual("history-unavailable", response["error"]["code"])
                        self.assertEqual(before, tree_state(self.root))
                        self.assertFalse(publish.journal_path(self.root).exists())
                finally:
                    path.write_bytes(original)

    def test_valid_non_commit_refs_do_not_block_allocation(self):
        blob = self.git("rev-parse", "HEAD:" + R1).strip()
        tree = self.git("rev-parse", "HEAD^{tree}").strip()
        for kind, oid in (("blob", blob), ("tree", tree)):
            self.git("update-ref", "refs/tags/" + kind, oid)
            self.git("tag", "-a", kind + "-annotated", oid, "-m", kind)
        result = self.preview(*MATERIAL)
        self.apply(*MATERIAL)
        self.assertIn("Revision: 2", self.read(R1))
        self.assertFalse(publish.journal_path(self.root).exists())

    def test_prepared_number_cannot_adopt_retained_allocation(self):
        self.git("checkout", "-qb", "other")
        self.bump(R1, 1, 2)
        self.commit()
        self.git("checkout", "-q", "-")
        self.bump(R1, 1, 2)
        self.assertError((*MATERIAL, "--prepared-revision", "2"), "invalid-revision", "prepared")

    def test_staged_marker_above_prepared_is_rejected(self):
        self.bump(R1, 1, 3)
        self.git("add", R1)
        self.bump(R1, 3, 2)
        self.assertError((*MATERIAL, "--prepared-revision", "2"), "invalid-revision", "prepared")


class JudgmentTests(Revision):
    def test_continuing_requirement_reason_only_for_requirements(self):
        self.assertError(("D1", "--material", "--reason", "continuing-requirement"), "invalid-revision", "reason")
        result = self.preview("D1", "--material", "--reason", "complete-unknown")
        self.assertEqual([D1], result["changed"])

    def test_uncommitted_and_unknown_ids(self):
        self.write("systura/decisions/example/decisions/D3-record.md", "# D3 New\n\nRevision: 1\n\nText.\n")
        index = self.root / "systura/decisions/decisions-index.tsv"
        index.write_text(index.read_text() + "D3\texample\tNew\tsystura/decisions/example/decisions/D3-record.md\n")
        before = tree_state(self.root)
        head = self.git("rev-parse", "HEAD")
        for mode in ((), ("--apply",)):
            with self.subTest(mode=mode):
                error = self.run_cli("revision", "D3", "--non-material", *mode,
                                     code=2)["error"]
                self.assertEqual(("invalid-revision", "uncommitted"),
                                 (error["code"], error["detail"]["reason"]))
                self.assertIn("init-marker or pinning rules", error["message"])
                self.assertNotIn("preview-init-marker", error["message"])
                self.assertEqual(before, tree_state(self.root))
                self.assertEqual(head, self.git("rev-parse", "HEAD"))
                self.assertFalse(publish.journal_path(self.root).exists())
        self.assertEqual("unknown-id", self.run_cli("revision", "D9", "--non-material",
                                                    code=2)["error"]["code"])

    def test_usage(self):
        for args in (("R1", "--material"), ("R1", "--non-material", "--reason", "complete-unknown"),
                     ("R1",), ("R1", "--material", "--non-material", "--reason", "complete-unknown"),
                     (*MATERIAL, "--prepared-revision", "0")):
            with self.subTest(args=args):
                self.assertEqual("usage", self.run_cli("revision", *args, code=2)["error"]["code"])

    def test_any_reported_conflict_for_id_blocks_allocation(self):
        conflict = self.outside / "conflicts.json"
        conflict.write_text(json.dumps({"format": "systura-conflicts/1", "conflicts": [
            {"id": "R1", "revision": 7, "note": "future collision"}]}))
        for mode in ((), ("--apply",)):
            with self.subTest(mode=mode):
                before = tree_state(self.root)
                head = self.git("rev-parse", "HEAD")
                error = self.run_cli("--known-conflict", conflict, "revision", *MATERIAL,
                                     *mode, code=2)["error"]
                self.assertEqual(("known-conflict", "R1", 7),
                                 (error["code"], error["detail"]["id"], error["detail"]["revision"]))
                self.assertEqual(before, tree_state(self.root))
                self.assertEqual(head, self.git("rev-parse", "HEAD"))
                self.assertFalse(publish.journal_path(self.root).exists())
        conflict.write_text(json.dumps({"format": "systura-conflicts/1", "conflicts": [
            {"id": "D1", "revision": 1, "note": "unrelated"}]}))
        ok = self.run_cli("--known-conflict", conflict, "revision", *MATERIAL)
        self.assertEqual([R1], ok["changed"])
