#!/usr/bin/env python3
"""Build or check Systura's derived relationship index (Python 3.10+)."""

import argparse
from dataclasses import dataclass
import os
from pathlib import Path
import re
import sys
import tempfile


KINDS = ("requirements", "qualities", "decisions")
RELATIONS = {
    "Addresses": "addresses",
    "Affects": "affects",
    "Depends on": "depends-on",
    "Replaces": "replaces",
    "Related to": "related-to",
}
EDGE = re.compile(r"- ([A-Za-z ]+): \[([^\s\[\]]+) — ([^\[\]\t]+)\]\(([^\s()?#]+)\)")
FENCE = re.compile(r"^ {0,3}(`{3,}|~{3,})")


@dataclass(frozen=True)
class Proposition:
    ident: str
    title: str
    kind: str
    path: Path


def fail(location, message):
    raise ValueError(f"{location}: {message}")


def load_propositions(root):
    """Read active/archived indexes and verify identity, location, and coverage."""
    records = {}
    paths = set()
    base = root / "systura"
    for archived in (False, True):
        directory = base / "archived" if archived else base
        for kind in KINDS:
            index = directory / f"{kind}-index.tsv"
            if not index.exists():
                continue
            for number, line in enumerate(index.read_text(encoding="utf-8").splitlines(), 1):
                location = f"{index}:{number}"
                fields = line.split("\t")
                if len(fields) != 4 or not all(fields):
                    fail(location, "expected four nonempty tab-separated fields")
                ident, entity, title, name = fields
                if re.fullmatch(r"[^\s\[\]]+", ident) is None:
                    fail(location, "invalid proposition ID")
                if ident in records:
                    fail(location, f"duplicate proposition ID {ident}")
                relative = Path(name)
                expected = ("systura", entity, kind) + (("archived",) if archived else ())
                if relative.is_absolute() or relative.parts[:-1] != expected:
                    fail(location, "definition path does not match entity/type/archive location")
                path = (root / relative).resolve()
                if not path.is_relative_to(root) or not path.is_file():
                    fail(location, f"missing or out-of-repository definition {name}")
                if path in paths:
                    fail(location, f"duplicate definition path {name}")
                if not relative.name.startswith(ident + "-") or relative.suffix != ".md":
                    fail(location, "definition filename must start with ID- and end with .md")
                lines = path.read_text(encoding="utf-8").splitlines()
                if not lines or lines[0] != f"# {ident} {title}":
                    fail(location, "definition heading does not match ID/title")
                records[ident] = Proposition(ident, title, kind, path)
                paths.add(path)
    discovered = set()
    for kind in KINDS:
        for pattern in (f"*/{kind}/*.md", f"*/{kind}/archived/*.md"):
            discovered.update(path.resolve() for path in base.glob(pattern))
    unindexed = discovered - paths
    if unindexed:
        fail(base, "unindexed definitions: " + ", ".join(str(p) for p in sorted(unindexed)))
    return records


def assertions(text, location):
    """Parse only the documented section; fenced examples elsewhere are inert."""
    active = False
    seen = False
    fence = None
    for number, line in enumerate(text.splitlines(), 1):
        here = f"{location}:{number}"
        if fence:
            if re.fullmatch(r" {0,3}" + re.escape(fence[0]) + "{" + str(len(fence)) + r",}\s*", line):
                fence = None
            continue
        match = FENCE.match(line)
        if match:
            if active:
                fail(here, "Relationships permits only assertion lines and blank lines")
            fence = match[1]
            continue
        if line == "## Relationships":
            if seen:
                fail(here, "duplicate Relationships section")
            seen = active = True
            continue
        if re.match(r"^#{1,2} ", line):
            active = False
        if not active or not line.strip():
            continue
        match = EDGE.fullmatch(line)
        if not match:
            fail(here, "malformed relationship; expected '- Label: [ID — Title](relative-path)'")
        label, target, title, link = match.groups()
        if label not in RELATIONS:
            fail(here, f"unsupported relationship label {label!r}")
        yield here, RELATIONS[label], target, title, link


def render_index(root):
    records = load_propositions(root)
    edges = set()
    for source in records.values():
        text = source.path.read_text(encoding="utf-8")
        for location, relation, target_id, title, link in assertions(text, source.path):
            target = records.get(target_id)
            if target is None:
                fail(location, f"unknown target ID {target_id}")
            if title != target.title:
                fail(location, f"target title does not match {target_id}")
            if Path(link).is_absolute() or (source.path.parent / link).resolve() != target.path:
                fail(location, f"target path does not match {target_id}")
            if relation == "addresses" and (source.kind != "decisions" or target.kind != "requirements"):
                fail(location, "Addresses must link a decision to a requirement")
            if relation == "affects" and target.kind != "qualities":
                fail(location, "Affects must target a quality")
            edge = (source.ident, relation, target_id)
            if edge in edges:
                fail(location, f"duplicate relationship {edge}")
            edges.add(edge)
    return "".join("\t".join(edge) + "\n" for edge in sorted(edges))


def run(root, operation):
    root = Path(root).resolve()
    content = render_index(root).encode("utf-8")
    output = root / "systura" / "relationships-index.tsv"
    if operation == "check":
        if not output.is_file() or output.read_bytes() != content:
            fail(output, "missing or stale relationship index; run build")
    else:
        # Validate everything before writing; replace atomically in the same directory.
        temporary = None
        try:
            with tempfile.NamedTemporaryFile(dir=output.parent, delete=False) as stream:
                temporary = Path(stream.name)
                stream.write(content)
            os.replace(temporary, output)
        finally:
            if temporary is not None:
                temporary.unlink(missing_ok=True)
    return len(content.splitlines())


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("operation", choices=("build", "check"))
    parser.add_argument("--root", type=Path, default=Path.cwd(), help="repository root (default: cwd)")
    args = parser.parse_args()
    try:
        count = run(args.root, args.operation)
    except (ValueError, OSError) as error:
        print(f"error: {error}", file=sys.stderr)
        return 1
    print(f"{args.operation}: {count} relationships validated")
    return 0


if __name__ == "__main__":
    sys.exit(main())
