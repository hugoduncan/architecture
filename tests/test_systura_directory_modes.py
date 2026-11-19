"""Real-Git scan-ancestor mode regressions for review R21."""

import json

from scripts import systura_publish as publish
from tests.systura_fixtures import PinRepository, git_in, tree_state


class DirectoryModes(PinRepository):
    def test_unsafe_directory_entries_refuse_reads_and_writes(self):
        baseline = self.git("rev-parse", "HEAD").strip()
        material = ("R1", "--material", "--reason", "continuing-requirement")
        blob = git_in(self.root, "hash-object", "-w", "--stdin", input="requirements").strip()
        cases = [(path, "120000") for path in (
            "systura", "systura/decisions", "systura/decisions/archived", "systura/decisions/ex",
            "systura/archived", "systura/legacy", "systura/legacy/requirements",
            "systura/decisions/ex/requirements", "systura/decisions/ex/qualities",
            "systura/decisions/ex/decisions", "systura/decisions/ex/qualities/archived")]
        cases += [(path, mode) for path in ("systura/decisions", "systura/decisions/ex/qualities")
                  for mode in ("100644", "100755", "160000")]
        for state in ("index", "head", "retained", "retained-only"):
            for path, mode in cases:
                with self.subTest(state=state, path=path, mode=mode):
                    preview = self.run_cli("preview-revision", *material)
                    saved = self.outside / "revision.json"
                    saved.write_text(json.dumps(preview))
                    scratch = self.outside / "scratch-index"
                    scratch.unlink(missing_ok=True)
                    env = {"GIT_INDEX_FILE": str(scratch)}

                    def scratch_git(*args):
                        return git_in(self.root, *args, extra_env=env).strip()

                    if state != "retained-only":
                        scratch_git("read-tree", baseline)
                        for tracked in scratch_git("ls-files").splitlines():
                            if tracked == path or tracked.startswith(path + "/"):
                                scratch_git("update-index", "--force-remove", tracked)
                    oid = baseline if mode == "160000" else blob
                    scratch_git("update-index", "--add", "--cacheinfo", f"{mode},{oid},{path}")
                    tree = scratch_git("write-tree")
                    parents = () if state == "retained-only" else ("-p", baseline)
                    bad_commit = self.git("commit-tree", tree, *parents, "-m", "unsafe directory").strip()
                    if state == "index":
                        self.git("read-tree", tree)
                    elif state == "head":
                        self.git("update-ref", "HEAD", bad_commit)
                        self.git("read-tree", tree)
                    elif state == "retained":
                        repaired = self.git("commit-tree", baseline + "^{tree}",
                                            "-p", bad_commit, "-m", "repair directory").strip()
                        self.git("update-ref", "HEAD", repaired)
                    else:
                        self.git("update-ref", "refs/heads/unsafe", bad_commit)
                    # Working paths stay real directories, including for HEAD/index.
                    before = tree_state(self.root)
                    index_bytes = (self.root / ".git/index").read_bytes()
                    commands = [("history", "R1"), ("preview-revision", *material),
                                ("apply-revision", "--preview", saved, "--token", preview["token"])]
                    if state in ("index", "head"):
                        commands += [("validate",), ("graph", "--state", "working")]
                    for args in commands:
                        response = self.run_cli(*args, code=2)
                        error = response["error"]
                        self.assertEqual("invalid-catalog", error["code"])
                        self.assertEqual("retained" if state.startswith("retained") else state,
                                         error["detail"]["input_state"])
                        self.assertEqual(path, error["detail"]["location"])
                        if state.startswith("retained"):
                            self.assertEqual(bad_commit, error["detail"]["commit"])
                        for key in ("nodes", "edges", "occurrences", "request"):
                            self.assertNotIn(key, response)
                        self.assertEqual(before, tree_state(self.root))
                        self.assertEqual(index_bytes, (self.root / ".git/index").read_bytes())
                        self.assertFalse(publish.journal_path(self.root).exists())
                    self.git("update-ref", "HEAD", baseline)
                    self.git("read-tree", baseline)
                    self.git("update-ref", "-d", "refs/heads/unsafe")
