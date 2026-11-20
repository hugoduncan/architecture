"""Shared JSON envelope and exit-code handling for Systura entry points (Python 3.10+).

Every non-help invocation prints exactly one JSON object on stdout; success
exits 0 and every tool-produced error exits 2 (systura/decisions/systura-cli/result-contract.md).
"""

import argparse
import json
from pathlib import Path
import sys

try:
    from . import systura_capture as capture
    from . import systura_catalog as catalog
    from . import systura_publish as publish
except ImportError:
    import systura_capture as capture
    import systura_catalog as catalog
    import systura_publish as publish


class Usage(Exception):
    pass


class Parser(argparse.ArgumentParser):
    def __init__(self, *args, **kwargs):
        # Only main's exact-token gate may select informational help. Registering
        # argparse's help action also accepts abbreviated and clustered flags.
        kwargs['add_help'] = False
        kwargs.setdefault('epilog', '-h, --help: show help before repository access.')
        super().__init__(*args, **kwargs)

    def error(self, message):
        raise Usage(message)


GLOBAL_OPTIONS = ("--root", "--known-conflict")


def parser(prog, doc):
    result = Parser(prog=prog, description=doc, formatter_class=argparse.RawDescriptionHelpFormatter)
    result.add_argument(GLOBAL_OPTIONS[0], type=Path, default=Path.cwd())
    result.add_argument(GLOBAL_OPTIONS[1], action="append", dest="known_conflict", metavar="FILE")
    return result


def decisions_parser(parser):
    """Require explicit protocol selection before parsing Decisions operations."""
    protocols = parser.add_subparsers(dest="protocol", required=True, parser_class=Parser)
    return protocols.add_parser("decisions", help="Decisions operations only")


def known_conflicts(args):
    """Absolute sorted --known-conflict paths, or None when the option was omitted."""
    if args.known_conflict is None:
        return None
    try:
        from . import systura_conflicts as conflicts
    except ImportError:
        import systura_conflicts as conflicts
    return conflicts.absolute(args.known_conflict)


def diagnostic_order(diagnostic):
    """Result-contract order: location, line, code, then edge (source, kind, target); null sorts as empty."""
    text = lambda key: diagnostic.get(key) or ""
    return (text("location"), diagnostic.get("line") or 0, text("code"),
            text("source"), text("kind"), text("target"))


def envelope(root=None, head=None, state=None, scope=None, effect="read", pending=(), diagnostics=()):
    return {"format": "systura/2", "repository": str(root) if root else None, "head": head,
            "state": state, "scope": scope, "effect": effect, "pending": list(pending),
            "diagnostics": list(diagnostics)}


def proposal_result(root, head, scope, compute, apply=False):
    """Compute an optional preview or direct write under the caller's lock.

    The callback captures the explicit operation inputs for this invocation.
    Capture data stays internal; neither mode exposes a saved request or token.
    """
    publish.refuse_journal(root)
    proposed = compute()
    pending, diagnostics = proposed.pending, proposed.diagnostics
    if apply:
        publish.apply_proposal(root, proposed, compute)
        _, catalogs, pending = capture.current_state(root, head)
        diagnostics = catalogs["working"].diagnostics
    result = envelope(root, head, "working", scope, "write" if apply else "preview",
                      pending, diagnostics)
    # The proposal capture can still use legacy names during dispatcher migration.
    # Result names describe the current interface, without changing captured inputs.
    operation = {**proposed.request["operation"], "name": scope}
    result.update(operation=operation, applied=apply,
                  changed=[item["path"] for item in proposed.request["proposal"]],
                  diffs=publish.diffs(proposed.before, proposed.after))
    return result


def error_result(context, code, message, detail=None, diagnostics=()):
    detail = {k: v for k, v in (detail or {}).items() if v is not None}
    state = detail.get("input_state")
    result = envelope(**{**context, "state": state if state else context.get("state")})
    result.update(pending=[], diagnostics=list(diagnostics),
                  error={"code": code, "message": message, "detail": detail})
    return result


def main(arguments, run, doc, argv=None):
    """Parse, lock, capture, and run one repository operation; errors exit 2.

    All capability groups share this boundary. Help/argument parsing need no lock.
    The lock covers reads, previews, writes, recovery and post-write validation,
    never human review between invocations. Model reads refuse unfinished journals.
    """
    argv = sys.argv[1:] if argv is None else argv
    options = argv[:argv.index("--")] if "--" in argv else argv
    if "-h" in options or "--help" in options:
        print(doc(argv) if callable(doc) else doc)
        return 0
    context = {}
    try:
        args = arguments(argv)
        root = catalog.worktree_root(args.root)
        context.update(root=root)
        with publish.operation_lock(root):
            _, head = catalog.repository(root)
            context.update(head=head)
            if getattr(args, "operation", None) != "recover":
                publish.refuse_journal(root)
            result, code = run(args, context), 0
    except Usage as error:
        result, code = error_result(context, "usage", str(error)), 2
    except catalog.CatalogError as error:
        result = error_result(context, error.code, str(error), error.detail, [error.diagnostic()])
        code = 2
    except (OSError, UnicodeDecodeError) as error:
        result, code = error_result(context, "invalid-catalog", str(error)), 2
    # The single diagnostic sort point for every entry point and error.
    result["diagnostics"] = sorted(result["diagnostics"], key=diagnostic_order)
    print(json.dumps(result, sort_keys=True))
    return code
