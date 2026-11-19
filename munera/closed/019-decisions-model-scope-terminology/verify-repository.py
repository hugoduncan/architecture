"""Check case-C repository storage against the frozen task-019 baseline.

Run from any directory. This read-only check permits only the manifest's
VIEW-D7 retirement, VIEW-D30 addition, and maintained result-reference files.
"""

import hashlib
import json
from pathlib import Path
import subprocess
import unittest


TASK = Path(__file__).resolve().parent
ROOT = TASK.parents[2]
BASELINE = json.loads((TASK / "baseline/repository.json").read_text())
OLD = "systura/systura-viewer/decisions/VIEW-D7-invoke-a-same-checkout-cli-through-bounded-subprocesses.md"
RETIRED = OLD.replace("/decisions/", "/decisions/archived/")
NEW = "systura/systura-viewer/decisions/VIEW-D30-use-the-systura-2-same-checkout-cli-contract.md"
REFERENCE = "systura/systura-cli/result-contract"


def git(*args):
    return subprocess.check_output(["git", "-C", str(ROOT), *args])


class RepositoryPreservationTests(unittest.TestCase):
    def test_file_inventory_and_preexisting_archives(self):
        expected = (set(BASELINE["files"]) - {OLD}) | {
            RETIRED, NEW, REFERENCE + ".md",
            *(REFERENCE + "/" + name + ".md" for name in
              ("compatibility", "envelope", "operations", "records")),
        }
        self.assertEqual(expected, set(git("ls-files", "systura").decode().splitlines()))
        for path, digest in BASELINE["archived_sha256"].items():
            with self.subTest(path=path):
                self.assertEqual(digest, hashlib.sha256((ROOT / path).read_bytes()).hexdigest())

    def test_exact_indexes_with_only_reviewed_lifecycle_changes(self):
        for path, original in BASELINE["indexes"].items():
            expected = original.splitlines()
            if path == "systura/decisions-index.tsv":
                expected = [row for row in expected if not row.startswith("VIEW-D7\t")]
                expected.append("VIEW-D30\tsystura-viewer\tUse the systura/2 Same-checkout CLI Contract\t" + NEW)
            elif path == "systura/archived/decisions-index.tsv":
                expected.append("VIEW-D7\tsystura-viewer\tInvoke a Same-checkout CLI Through Bounded Subprocesses\t" + RETIRED)
            elif path == "systura/relationships-index.tsv":
                expected.extend("VIEW-D30\t" + edge for edge in (
                    "addresses\tVIEW-R15", "addresses\tVIEW-R16", "addresses\tVIEW-R19",
                    "related-to\tVIEW-D1", "replaces\tVIEW-D7"))
            with self.subTest(path=path):
                actual = (ROOT / path).read_bytes()
                self.assertEqual(("\n".join(sorted(expected)) + "\n").encode(), actual)
                if path != "systura/relationships-index.tsv":
                    for row in actual.decode().splitlines():
                        fields = row.split("\t")
                        self.assertEqual(4, len(fields))
                        self.assertTrue(all(fields))
                        self.assertEqual(fields[1], fields[3].split("/")[1])

    def test_retained_baseline_indexes_and_archives(self):
        commit = json.loads((TASK / "baseline/fixture.json").read_text())["tool_commit"]
        for path, content in BASELINE["indexes"].items():
            with self.subTest(path=path):
                self.assertEqual(content.encode(), git("show", commit + ":" + path))
        for path, digest in BASELINE["archived_sha256"].items():
            with self.subTest(path=path):
                self.assertEqual(digest, hashlib.sha256(git("show", commit + ":" + path)).hexdigest())


if __name__ == "__main__":
    unittest.main()
