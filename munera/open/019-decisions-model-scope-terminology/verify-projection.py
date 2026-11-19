"""Replay frozen task-019 case A with real Git and the public CLI.

Run from any directory. Refuse to replace an existing replay path. Only the
result marker and structured grouping key are normalized; strings are literal.
"""
import json
from pathlib import Path
import shutil
import subprocess
import sys
import unittest

ROOT = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(ROOT))
from tests.systura_fixtures import git_in, tree_state

BASELINE = Path(__file__).parent / "baseline"


def load(name):
    return json.loads((BASELINE / name).read_text())


def migrated(value):
    if isinstance(value, list):
        return [migrated(item) for item in value]
    if isinstance(value, dict):
        result = {}
        for key, item in value.items():
            target = "model" if key == "entity" else key
            if target in result:
                raise ValueError("Baseline has conflicting grouping keys")
            result[target] = ("systura/2" if key == "format" and item == "systura/1"
                              else migrated(item))
        return result
    return value


class ProjectionPreservation(unittest.TestCase):
    def test_frozen_results_and_storage(self):
        fixture = load("fixture.json")
        root = Path(fixture["repository"])
        # Exclusive creation prevents overwriting another session's files.
        root.mkdir(parents=True, exist_ok=False)
        try:
            subprocess.run(["git", "clone", str(BASELINE / "catalog.bundle"), str(root)],
                           check=True, capture_output=True)
            for variant in ("clean", "pending"):
                baseline = load(variant + ".json")
                git_in(root, "reset", "--hard", fixture["commits"][-1])
                expected_files = {}
                for path, entry in baseline["storage"]["files"].items():
                    data = entry["content"].encode()
                    (root / path).write_bytes(data)
                    expected_files[path] = data
                expected_storage = (expected_files, baseline["storage"]["staging"])
                self.assertEqual(expected_storage, tree_state(root))
                for command, old in zip(baseline["commands"], baseline["results"], strict=True):
                    with self.subTest(variant=variant, command=command):
                        process = subprocess.run(
                            [sys.executable, str(ROOT / "scripts/systura_review.py"),
                             "--root", str(root), *command], capture_output=True, text=True)
                        self.assertEqual(0, process.returncode, process.stderr)
                        self.assertEqual(migrated(old), json.loads(process.stdout))
                        self.assertEqual(expected_storage, tree_state(root))
        finally:
            shutil.rmtree(root)


if __name__ == "__main__":
    unittest.main()
