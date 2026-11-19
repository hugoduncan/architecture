"""Task 019 case-A/C capture. Run from the repository root before migration.

Uses real Git and the existing fixture builder. The bundle retains identical
fixture commits for later comparisons; repository in results is the original path.
Do not regenerate the baseline after changing the tool contract.
"""
import hashlib
import json
import os
from pathlib import Path
import subprocess
import sys
import tempfile

ROOT = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(ROOT))
from tests.systura_fixtures import Repo, tree_state

OUT = Path(__file__).parent / "baseline"


def save(name, value):
    (OUT / name).write_text(json.dumps(value, indent=2, sort_keys=True) + "\n")


def storage(root):
    files, index = tree_state(root)
    return {"files": {p: {"sha256": hashlib.sha256(b).hexdigest(),
                          "content": b.decode()} for p, b in sorted(files.items())},
            "staging": index}


def main():
    if OUT.exists():
        raise SystemExit("Baseline already exists; do not overwrite migration evidence")
    OUT.mkdir()
    os.environ.update(GIT_AUTHOR_DATE="2026-11-19T12:00:00Z",
                      GIT_COMMITTER_DATE="2026-11-19T12:00:00Z")
    with tempfile.TemporaryDirectory() as temporary:
        repo = Repo(Path(temporary) / "catalog")
        records = {"R1": {"entity": "alpha", "body": "Entity: alpha\n\nOriginal."},
                   "R9": {"entity": "beta", "archived": True},
                   "D1": {"entity": "beta", "kind": "decisions",
                          "links": [("Addresses", "R1@1", "R1")]}}
        first = repo.commit("original", records)
        records["R1"]["body"] = "Entity: alpha\n\nRetained clarification."
        second = repo.commit("non-material clarification", records)
        repo.git("bundle", "create", str(OUT / "catalog.bundle"), "--all")
        commands = [["current", "R1", "--state", "working"],
                    ["find", "", "--state", "working"],
                    ["node", "R1", "--content", "--state", "working"],
                    ["graph", "--state", "working"],
                    ["history", "R1", "--content"],
                    ["resolve", "R1@1", "--content"],
                    ["resolve", "R1@1", "--commit", first, "--content"]]
        for state in ("clean", "pending"):
            if state == "pending":
                records["R1"]["body"] += "\nPending note."
                repo.write(records)
            before = storage(repo.root)
            results = [repo.cli(*command) for command in commands]
            assert before == storage(repo.root), "Reads changed files or staging"
            assert results[0]["pending"] == ([] if state == "clean" else ["R1"])
            save(state + ".json", {"commands": commands, "results": results,
                                    "storage": before})
        save("fixture.json", {"commits": [first, second], "repository": str(repo.root),
                              "tool_commit": subprocess.check_output(
                                  ["git", "rev-parse", "HEAD"], cwd=ROOT, text=True).strip()})
    paths = subprocess.check_output(["git", "ls-files", "systura"], cwd=ROOT,
                                    text=True).splitlines()
    save("repository.json", {"files": paths, "indexes": {
        p: (ROOT / p).read_text() for p in paths
        if p.endswith("-index.tsv")}, "archived_sha256": {
        p: hashlib.sha256((ROOT / p).read_bytes()).hexdigest() for p in paths
        if "/archived/" in p and p.endswith(".md")},
        "staging": subprocess.check_output(["git", "ls-files", "-s", "systura"],
                                            cwd=ROOT, text=True)})


if __name__ == "__main__":
    main()
