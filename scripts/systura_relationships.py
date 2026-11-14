#!/usr/bin/env python3
"""Check or preview Systura's derived relationship index (Python 3.10+).

  check [--state head|working]  require exact relationship-TSV equality (default working)
  build                         preview working relationship-index regeneration

Output is one JSON object on stdout; success exits 0, every error exits 2.
`build --apply --preview FILE --token TOK` publishes through the shared
publisher (task 012 S4) and is rejected until that publisher exists.
"""

import argparse
import hashlib
import json
from pathlib import Path
import sys

try:
    from . import systura_catalog as catalog
except ImportError:
    import systura_catalog as catalog


KINDS = catalog.KINDS


def assertions(text, location):
    """Legacy tuple view for pre-S2/S5 consumers; removed when they migrate."""
    for number, label, token, title, link in catalog.section_assertions(text.splitlines(), location):
        if label not in catalog.LABELS:
            raise ValueError(f"{location}:{number}: unsupported relationship label {label!r}")
        yield f"{location}:{number}", catalog.LABELS[label], token.rsplit("@", 1)[0] if "@" in token else token, title, link


class Usage(Exception):
    pass


class Parser(argparse.ArgumentParser):
    def error(self, message):
        raise Usage(message)


def arguments(argv):
    parser = Parser(prog="systura_relationships.py", description=__doc__,
                    formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--root", type=Path, default=Path.cwd())
    commands = parser.add_subparsers(dest="command", required=True, parser_class=Parser)
    check = commands.add_parser("check")
    check.add_argument("--state", choices=("head", "working"), default="working")
    build = commands.add_parser("build")
    build.add_argument("--apply", action="store_true")
    build.add_argument("--preview", type=Path)
    build.add_argument("--token")
    return parser.parse_args(argv)


def envelope(root=None, head=None, state=None, scope=None, effect="read", pending=(), diagnostics=()):
    return {"format": "systura/1", "repository": str(root) if root else None, "head": head,
            "state": state, "scope": scope, "effect": effect, "pending": list(pending),
            "diagnostics": list(diagnostics)}


def capture(root, head):
    """Validate HEAD, staged and working catalogs; return (catalogs, snapshots, pending)."""
    snapshots = {"head": catalog.commit_snapshot(root, head),
                 "index": catalog.index_snapshot(root),
                 "working": catalog.working_snapshot(root)}
    catalogs = {state: catalog.parse_catalog(snap) for state, snap in snapshots.items()}
    return catalogs, snapshots, catalog.pending(catalogs["head"], catalogs["index"], catalogs["working"])


def run(argv, context):
    args = arguments(argv)
    root, head = catalog.repository(args.root)
    context.update(root=root, head=head)
    catalogs, snapshots, pending = capture(root, head)
    if args.command == "check":
        selected, snapshot = catalogs[args.state], snapshots[args.state]
        expected = selected.tsv()
        actual = snapshot.files.get(catalog.RELATIONSHIP_INDEX)
        result = envelope(root, head, args.state, "relationship-index", "read", pending, selected.diagnostics)
        if actual != expected:
            raise catalog.CatalogError(
                "index-drift", f"{catalog.RELATIONSHIP_INDEX}: "
                + ("missing" if actual is None else "stale") + " relationship index; run build",
                location=catalog.RELATIONSHIP_INDEX, input_state=args.state)
        result["relationships"] = len(expected.splitlines())
        return result
    if args.apply or args.preview or args.token:
        raise Usage("build --apply requires the shared publisher (task 012 S4); not yet available")
    selected = catalogs["working"]
    content = selected.tsv()
    current = snapshots["working"].files.get(catalog.RELATIONSHIP_INDEX)
    result = envelope(root, head, "working", "build", "preview", pending, selected.diagnostics)
    result.update(changed=current != content, relationships=len(content.splitlines()),
                  content=content.decode("utf-8"),
                  content_sha256=hashlib.sha256(content).hexdigest())
    return result


def main(argv=None):
    argv = sys.argv[1:] if argv is None else argv
    if "-h" in argv or "--help" in argv:
        print(__doc__)
        return 0
    context = {}
    try:
        result, code = run(argv, context), 0
    except Usage as error:
        result, code = envelope(**context) | {"error": {"code": "usage", "message": str(error), "detail": {}}}, 2
    except catalog.CatalogError as error:
        detail = {k: v for k, v in error.detail.items() if v is not None}
        result = envelope(**context, state=detail.get("input_state")) | {
            "diagnostics": [error.diagnostic()],
            "error": {"code": error.code, "message": str(error), "detail": detail}}
        code = 2
    except (OSError, UnicodeDecodeError) as error:
        result, code = envelope(**context) | {"error": {"code": "invalid-catalog", "message": str(error), "detail": {}}}, 2
    print(json.dumps(result, sort_keys=True))
    return code


if __name__ == "__main__":
    sys.exit(main())
