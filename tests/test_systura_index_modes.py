"""Real-Git model-index mode regressions for review R20."""

import json

from scripts import systura_catalog as catalog
from scripts import systura_publish as publish
from tests.systura_fixtures import PinRepository, git_in, tree_state


class IndexModes(PinRepository):
    def test_symlink_indexes_refuse_current_and_retained_reads_and_writes(self):
        baseline = self.git("rev-parse", "HEAD").strip()
        material = ("R1", "--material", "--reason", "continuing-requirement")
        for state in ("index", "head", "retained", "retained-only"):
            for path in (*catalog.INDEXES, catalog.RELATIONSHIP_INDEX):
                with self.subTest(state=state, path=path):
                    preview = self.run_cli("preview-revision", *material)
                    saved = self.outside / "revision.json"
                    saved.write_text(json.dumps(preview))
                    target = self.root / path
                    original = target.read_bytes() if target.exists() else b""
                    target.parent.mkdir(parents=True, exist_ok=True)
                    target.unlink(missing_ok=True)
                    target.symlink_to("requirements-index.tsv")
                    self.git("add", path)
                    bad_commit = None
                    if state == "retained-only":
                        # Independent pre-adoption root containing only the symlink.
                        scratch = self.outside / "scratch-index"
                        scratch.unlink(missing_ok=True)
                        env = {"GIT_INDEX_FILE": str(scratch)}
                        oid = self.git("rev-parse", ":" + path).strip()
                        git_in(self.root, "update-index", "--add", "--cacheinfo",
                               f"120000,{oid},{path}", extra_env=env)
                        tree = git_in(self.root, "write-tree", extra_env=env).strip()
                        bad_commit = self.git("commit-tree", tree, "-m", "symlink-only root").strip()
                        self.git("update-ref", "refs/heads/unsafe", bad_commit)
                        self.git("reset", "--hard", baseline)
                    else:
                        if state != "index":
                            self.commit()
                            bad_commit = self.git("rev-parse", "HEAD").strip()
                        target.unlink()
                        target.write_bytes(original)
                        if state == "retained":
                            self.commit()
                    before = tree_state(self.root)
                    index_bytes = (self.root / ".git/index").read_bytes()
                    commands = [("history", "R1"), ("preview-revision", *material),
                                ("apply-revision", "--preview", saved, "--token", preview["token"])]
                    if state in ("head", "index"):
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
                    self.git("update-ref", "-d", "refs/heads/unsafe")
                    self.git("reset", "--hard", baseline)
                    self.git("clean", "-fd")

    def test_absent_optional_indexes_remain_supported(self):
        self.run_cli("validate")
        self.run_cli("history", "R1")
        self.run_cli("preview-revision", "R1", "--material", "--reason", "continuing-requirement")
