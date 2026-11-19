"""Read-only checks for task 020's repository migration and preservation boundary."""

import json
from pathlib import Path
import re
import subprocess
import sys
import unittest

TASK = Path(__file__).resolve().parent
ROOT = TASK.parents[2]
sys.path.insert(0, str(ROOT))
from scripts import systura_catalog as catalog

BASELINE = json.loads((TASK / 'baseline.json').read_text())


class MigrationTests(unittest.TestCase):
    def test_indexed_identity_and_pins(self):
        current = catalog.parse_catalog(catalog.working_snapshot(ROOT))
        old = catalog.parse_catalog(catalog.commit_snapshot(ROOT, BASELINE['head']))
        self.assertEqual({"D36", "D37", "D38"}, current.records.keys() - old.records.keys())
        self.assertTrue(old.records.keys() <= current.records.keys())
        for ident, before in old.records.items():
            after = current.records[ident]
            with self.subTest(id=ident):
                self.assertEqual(before.title, after.title)
                self.assertEqual(before.type, after.type)
                self.assertEqual(before.revision + (1 if ident in {"D1", "D2"} else 0), after.revision)
                self.assertEqual("retired" if ident in {"D1", "D2"} else before.lifecycle,
                                 after.lifecycle)
                self.assertEqual(
                    'systura-decisions-protocol' if before.model == 'systura' else before.model,
                    after.model,
                )
                self.assertTrue(after.path.startswith('systura/decisions/'))
        old_edges = {(e.source, e.kind, e.target, e.pin) for e in old.edges}
        current_old_edges = {(e.source, e.kind, e.target, e.pin) for e in current.edges
                             if e.source in old.records}
        self.assertEqual(old_edges, current_old_edges)
        self.assertEqual(current.tsv(), (ROOT / 'systura/decisions/relationships-index.tsv').read_bytes())

    def test_retained_exact_content_and_pending(self):
        before = BASELINE["records"]["R5"]
        retained = json.loads(subprocess.check_output([
            sys.executable, str(ROOT / "scripts/systura_review.py"), "--root", str(ROOT),
            "resolve", "R5@1", "--commit", BASELINE["head"], "--content"]))
        self.assertEqual(1, len(retained["occurrences"]))
        occurrence = retained["occurrences"][0]
        self.assertEqual(before["model"], occurrence["metadata"]["model"])
        self.assertEqual(before["path"], occurrence["metadata"]["location"])
        original = subprocess.check_output(["git", "-C", str(ROOT), "show",
                                            BASELINE["head"] + ":" + before["path"]])
        self.assertEqual(original, occurrence["content"].encode("utf-8"))
        current = json.loads(subprocess.check_output([
            sys.executable, str(ROOT / "scripts/systura_review.py"), "--root", str(ROOT),
            "current", "R5", "--state", "working"]))
        self.assertEqual("systura-decisions-protocol", current["node"]["model"])
        self.assertEqual("R5@1", current["committed_reference"])
        # Pending before the migration commit; after a later commit the same
        # check still verifies canonical current metadata and retained content.
        if current["head"] == BASELINE["head"]:
            self.assertTrue(current["node"]["pending"])

    def test_exact_json_evidence(self):
        for before, after in BASELINE['moves'].items():
            if not (before.startswith('systura/') and before.endswith(('.json', '.jsonl'))):
                continue
            with self.subTest(path=after):
                original = subprocess.check_output(
                    ['git', '-C', str(ROOT), 'show', BASELINE['head'] + ':' + before])
                self.assertEqual(original, (ROOT / after).read_bytes())

    def test_protocol_packaging(self):
        protocol = ROOT / 'systura-decisions-protocol.md'
        self.assertEqual(protocol.read_bytes(),
                         (ROOT / 'skills/systura/systura-decisions-protocol.md').read_bytes())
        link = ROOT / 'skills/systura/systura-decisions-protocol'
        self.assertTrue(link.is_symlink())
        self.assertEqual((ROOT / 'systura-decisions-protocol').resolve(), link.resolve(strict=True))
        self.assertFalse((ROOT / 'systura.md').exists())
        self.assertFalse((ROOT / 'systura-protocol').exists())
        self.assertFalse((ROOT / 'systura/entities').exists())

    def test_definition_links(self):
        current = catalog.parse_catalog(catalog.working_snapshot(ROOT))
        for record in current.records.values():
            # Typed relationships are already strictly parsed above. These checks
            # cover supporting navigation too, excluding fenced/inline examples.
            fence = None
            for line in record.body.decode().splitlines():
                marker = re.match(r'^ {0,3}(`{3,}|~{3,})', line)
                if marker:
                    fence = None if fence == marker[1][0] else marker[1][0]
                    continue
                if fence or line.startswith(('    ', '\t')):
                    continue
                for span in re.split(r'(`+[^`]*`+)', line)[::2]:
                    for target in re.findall(r'\[[^\]]*\]\(([^\s()]+)\)', span):
                        if ':' in target or target.startswith(('#', '/')):
                            continue
                        with self.subTest(source=record.path, target=target):
                            self.assertTrue((ROOT / record.path).parent.joinpath(
                                target.partition('#')[0]).exists())


if __name__ == '__main__':
    unittest.main()
