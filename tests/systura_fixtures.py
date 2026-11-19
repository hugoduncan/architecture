"""Shared Systura test fixtures (task 012): builders and real-Git repositories.

Non-test module (not matched by `test_systura_*.py`): every test module imports
its fixtures from here, never from another test module, so each module runs
alone (`python3 -m unittest tests.test_systura_maintain`) or under discover.
All fixtures write numbered definitions (`Revision: N` below the heading).
"""

import json
import os
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile
import unittest

from scripts import systura_catalog as catalog


SCRIPTS = Path(__file__).resolve().parents[1] / "scripts"
REVIEW = SCRIPTS / "systura_review.py"
RELATIONSHIPS = SCRIPTS / "systura_relationships.py"
MAINTAIN = SCRIPTS / "systura_maintain.py"
INDEX = catalog.RELATIONSHIP_INDEX
GIT_IDENTITY = {"GIT_AUTHOR_NAME": "t", "GIT_AUTHOR_EMAIL": "t@t",
                "GIT_COMMITTER_NAME": "t", "GIT_COMMITTER_EMAIL": "t@t"}


def git_in(root, *args, extra_env=None, input=None):
    """Run git in ROOT with a fixed identity; return stdout."""
    env = {**os.environ, **GIT_IDENTITY, **(extra_env or {})}
    return subprocess.run(["git", *args], cwd=root, check=True, env=env, input=input,
                          capture_output=True, text=True).stdout


def tree_state(root):
    """Independent nonmutation oracle: exact bytes of every path outside `.git`
    (symlinks as link text, not followed) plus the Git index entries (`ls-files -s`)."""
    root = Path(root)
    files = {}
    for directory, dirs, names in os.walk(root):
        here = Path(directory)
        if here == root:
            dirs[:] = [d for d in dirs if d != ".git"]
        for name in dirs + names:
            path = here / name
            relative = path.relative_to(root).as_posix()
            if path.is_symlink():
                files[relative] = ("symlink", os.readlink(path))
            elif path.is_file():
                files[relative] = path.read_bytes()
    return files, git_in(root, "ls-files", "-s", extra_env={"GIT_OPTIONAL_LOCKS": "0"})


# ---------------------------------------------------------------------------
# In-memory catalog builder (pure parsing tests and small repositories)

def snapshot(files, symlinks=()):
    return catalog.Snapshot("working", {k: v.encode() for k, v in files.items()}, frozenset(symlinks))


class Model:
    """In-memory definition builder for pure parsing tests."""

    def __init__(self):
        self.files = {}

    def add(self, ident, kind, title, relations="", revision="Revision: 1", archived=False,
            model="example", body=None):
        sub = "/archived" if archived else ""
        path = f"systura/decisions/{model}/{kind}{sub}/{ident}-record.md"
        marker = f"\n{revision}\n" if revision is not None else ""
        text = body if body is not None else f"# {ident} {title}\n{marker}\n## Subject\n\nText.\n"
        if relations:
            text += "\n## Relationships\n\n" + relations
        self.files[path] = text
        index = f"systura/decisions/{'archived/' if archived else ''}{kind}-index.tsv"
        self.files[index] = self.files.get(index, "") + f"{ident}\t{model}\t{title}\t{path}\n"
        return path

    def parse(self, **kw):
        return catalog.parse_catalog(snapshot(self.files), **kw)


def link(label, token, title, kind, ident, up="../"):
    target = f"{ident}-record.md" if up is None else f"{up}{kind}/{ident}-record.md"
    return f"- {label}: [{token} — {title}]({target})\n"


def base():
    """R1, Q1 and D1 (Addresses R1@1, Affects Q1)."""
    model = Model()
    model.add("R1", "requirements", "Find records")
    model.add("Q1", "qualities", "Context usage")
    model.add("D1", "decisions", "Use index",
              link("Addresses", "R1@1", "Find records", "requirements", "R1")
              + link("Affects", "Q1", "Context usage", "qualities", "Q1"))
    return model


def write_model(root, model):
    for path, content in model.files.items():
        (root / path).parent.mkdir(parents=True, exist_ok=True)
        (root / path).write_text(content, encoding="utf-8")


# ---------------------------------------------------------------------------
# Record-spec repository (history/status/graph/conflicts families)

class Repo:
    """Temporary Git worktree with a small requirements/decisions catalog builder."""

    def __init__(self, root):
        self.root = Path(root)
        self.root.mkdir()
        self.git("init", "-q", "-b", "main")
        for key, value in (("user.name", "Systura test"), ("user.email", "t@example.invalid"),
                           ("commit.gpgsign", "false")):
            self.git("config", key, value)

    def git(self, *args, check=True):
        result = subprocess.run(["git", "-C", str(self.root), *args], capture_output=True, text=True)
        if check and result.returncode:
            raise AssertionError(result.stderr)
        return result.stdout.strip()

    def write(self, records):
        """records: {id: dict(kind, title, revision, archived, body, links, model)}; replaces
        the model. `model` defaults to `ex`."""
        shutil.rmtree(self.root / "systura", ignore_errors=True)
        rows = {}
        for ident, spec in records.items():
            kind = spec.get("kind", "requirements")
            archived = spec.get("archived", False)
            model = spec.get("model", "ex")
            path = f"systura/decisions/{model}/{kind}/{'archived/' if archived else ''}{ident}-record.md"
            marker = spec.get("revision", 1)
            text = f"# {ident} {spec.get('title', ident)}\n\n"
            if marker is not None:
                text += f"Revision: {marker}\n\n" if isinstance(marker, int) else f"{marker}\n\n"
            text += spec.get("body", "Text.") + "\n"
            if spec.get("links"):
                text += "\n## Relationships\n\n"
            for label, token, target in spec.get("links", ()):
                other = records[target]
                to = (f"systura/decisions/{other.get('model', 'ex')}/{other.get('kind', 'requirements')}/"
                      f"{'archived/' if other.get('archived') else ''}{target}-record.md")
                rel = os.path.relpath(to, os.path.dirname(path))
                text += f"- {label}: [{token} — {other.get('title', target)}]({rel})\n"
            self.put(path, text)
            index = f"systura/decisions/{'archived/' if archived else ''}{kind}-index.tsv"
            rows.setdefault(index, []).append(f"{ident}\t{model}\t{spec.get('title', ident)}\t{path}\n")
        for index, lines in rows.items():
            self.put(index, "".join(sorted(lines)))
        if not rows:
            self.put("systura/decisions/requirements-index.tsv", "")

    def put(self, path, text):
        target = self.root / path
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_text(text)

    def commit(self, message, records=None):
        if records is not None:
            self.write(records)
        self.git("add", "--all")
        self.git("commit", "-q", "--allow-empty", "-m", message)
        return self.git("rev-parse", "HEAD")

    def cli(self, *args, code=0):
        result = subprocess.run([sys.executable, str(REVIEW), "--root", str(self.root), *args],
                                capture_output=True, text=True, cwd=self.root.parent)
        payload = json.loads(result.stdout)
        if payload.get("format") != "systura/2":
            raise AssertionError(f"unsupported result format: {payload}")
        if result.returncode != code:
            raise AssertionError(f"exit {result.returncode}: {result.stdout}{result.stderr}")
        return payload


def numbered(**revisions):
    return {ident: {"revision": n} for ident, n in revisions.items()}


def chain(a=1, b=1, c=1, pin_b="A@1", pin_c="B@1", note="Text."):
    """C depends on B depends on A."""
    return {"A": {"revision": a},
            "B": {"revision": b, "links": [("Depends on", pin_b, "A")]},
            "C": {"revision": c, "body": note, "links": [("Depends on", pin_c, "B")]}}


class RepoFixture(unittest.TestCase):
    """`self.repo`: a fresh `Repo` per test."""

    def setUp(self):
        temporary = tempfile.TemporaryDirectory()
        self.addCleanup(temporary.cleanup)
        self.repo = Repo(Path(temporary.name) / "repo")


# ---------------------------------------------------------------------------
# Relationship-build repository: `base()` model with a stale relationship index

class BuildRepository(unittest.TestCase):
    def setUp(self):
        temporary = tempfile.TemporaryDirectory()
        self.addCleanup(temporary.cleanup)
        self.root = Path(temporary.name).resolve() / "repo"
        self.root.mkdir()
        self.outside = Path(temporary.name).resolve()
        self.git("init", "-q")
        write_model(self.root, base())
        (self.root / INDEX).write_text("stale\n")
        self.git("add", "-A")
        self.git("commit", "-qm", "model")

    def git(self, *args):
        return git_in(self.root, *args, extra_env={"GIT_OPTIONAL_LOCKS": "0"})

    def run_cli(self, script, *args, code=0):
        result = subprocess.run([sys.executable, script, "--root", self.root, *args],
                                capture_output=True, text=True)
        self.assertEqual(code, result.returncode, result.stdout + result.stderr)
        if result.stdout.strip().startswith("{"):
            payload = json.loads(result.stdout)
            self.assertEqual("systura/2", payload["format"])
            return payload
        return result

    def preview(self):
        result = self.run_cli(RELATIONSHIPS, "build")
        saved = self.outside / "build.json"
        saved.write_text(json.dumps(result))
        return result, saved

    def apply(self, saved, token, code=0):
        return self.run_cli(RELATIONSHIPS, "build", "--apply", "--preview", saved, "--token", token, code=code)


# ---------------------------------------------------------------------------
# Authoring repository: R1, D2 and D1 (Addresses R1, Depends on D2), all unpinned

D1 = "systura/decisions/example/decisions/D1-record.md"
D2 = "systura/decisions/example/decisions/D2-record.md"
R1 = "systura/decisions/example/requirements/R1-record.md"
CLEAN = ("D1", "depends-on", "D2", "--revision", "1", "--affirm-reconciled",
         "--source-classification", "non-material")


def pin_model():
    result = Model()
    result.add("R1", "requirements", "Find records")
    result.add("D2", "decisions", "Store")
    result.add("D1", "decisions", "Use index",
               link("Addresses", "R1", "Find records", "requirements", "R1")
               + link("Depends on", "D2", "Store", "decisions", "D2", up=None))
    return result


class PinRepository(unittest.TestCase):
    def setUp(self):
        temporary = tempfile.TemporaryDirectory()
        self.addCleanup(temporary.cleanup)
        self.outside = Path(temporary.name).resolve()
        self.root = self.outside / "repo"
        self.root.mkdir()
        self.git("init", "-q")
        built = pin_model()
        for path, content in built.files.items():
            self.write(path, content)
        self.write("systura/decisions/relationships-index.tsv", built.parse().tsv().decode())
        self.commit()

    def git(self, *args):
        return git_in(self.root, *args)

    def write(self, path, content):
        (self.root / path).parent.mkdir(parents=True, exist_ok=True)
        (self.root / path).write_text(content, encoding="utf-8")

    def read(self, path):
        return (self.root / path).read_text(encoding="utf-8")

    def commit(self):
        self.git("add", "-A")
        self.git("commit", "-qm", "model")

    def run_cli(self, *args, code=0):
        result = subprocess.run([sys.executable, REVIEW, "--root", self.root, *args],
                                capture_output=True, text=True)
        self.assertEqual(code, result.returncode, result.stdout + result.stderr)
        return json.loads(result.stdout)

    def preview(self, *args, code=0):
        result = self.run_cli("preview-pin", *args, code=code)
        saved = self.outside / "pin.json"
        saved.write_text(json.dumps(result))
        return result, saved

    def apply(self, saved, token, *extra, code=0):
        return self.run_cli(*extra, "apply-pin", "--preview", saved, "--token", token, code=code)

    def error(self, *args):
        return self.preview(*args, code=2)[0]["error"]

    def bump(self, path, old, new):
        self.write(path, self.read(path).replace(f"Revision: {old}", f"Revision: {new}"))


# ---------------------------------------------------------------------------
# Maintenance records repository: A <- B <- C dependency chain plus unrelated U

class RecordsFixture(unittest.TestCase):
    """Numbered records A, B (depends on A), C (depends on B) and U; `retired` archives."""

    def setUp(self):
        self.temporary = tempfile.TemporaryDirectory()
        self.addCleanup(self.temporary.cleanup)
        self.root = Path(self.temporary.name)
        self.git('init', '-q')
        self.git('config', 'user.name', 'Systura test')
        self.git('config', 'user.email', 'test@example.invalid')
        self.git('config', 'commit.gpgsign', 'false')
        self.records = {
            'A': {'body': 'Unknown: obligation.', 'depends': [], 'retired': False},
            'B': {'body': 'Reader.', 'depends': ['A'], 'retired': False},
            'C': {'body': 'Consumer.', 'depends': ['B'], 'retired': False},
            'U': {'body': 'Unrelated.', 'depends': [], 'retired': False},
        }
        self.write_records()
        self.initial = self.commit('Initial requirements')

    def git(self, *args, input=None):
        return subprocess.check_output(['git', '-C', str(self.root), *args],
                                       input=input, text=True, stderr=subprocess.PIPE).strip()

    def path(self, ident):
        archive = 'archived/' if self.records[ident]['retired'] else ''
        return f'systura/decisions/example/requirements/{archive}{ident}-record.md'

    def write_records(self):
        base_dir = self.root / 'systura/decisions'
        for path in base_dir.glob('example/requirements/**/*.md'):
            path.unlink()
        active, retired = [], []
        for ident, record in self.records.items():
            path = self.root / self.path(ident)
            path.parent.mkdir(parents=True, exist_ok=True)
            text = f"# {ident} {ident}\n\nRevision: 1\n\n{record['body']}\n"
            if record['depends']:
                text += '\n## Relationships\n\n'
                for target in record['depends']:
                    target_link = os.path.relpath(self.root / self.path(target), path.parent)
                    text += f'- Depends on: [{target} — {target}]({target_link})\n'
            path.write_text(text)
            row = f'{ident}\texample\t{ident}\t{self.path(ident)}\n'
            (retired if record['retired'] else active).append(row)
        base_dir.mkdir(exist_ok=True)
        (base_dir / 'requirements-index.tsv').write_text(''.join(active))
        (base_dir / 'archived').mkdir(exist_ok=True)
        (base_dir / 'archived' / 'requirements-index.tsv').write_text(''.join(retired))

    def commit(self, message):
        self.git('add', '--all')
        self.git('commit', '-qm', message)
        return self.git('rev-parse', 'HEAD')
