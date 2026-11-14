#!/usr/bin/env python3
"""Resolve Git versions and record/report typed reviews (JSON output)."""

import argparse
import json
from pathlib import Path
import sys

try:
    from .systura_versions import Repository
    from . import systura_assessments as assessments
except ImportError:
    from systura_versions import Repository
    import systura_assessments as assessments


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--root', type=Path, default=Path.cwd())
    commands = parser.add_subparsers(dest='operation', required=True)
    resolve = commands.add_parser('resolve')
    resolve.add_argument('reference')
    resolve.add_argument('--content', action='store_true')
    current = commands.add_parser('current')
    current.add_argument('id')
    assess = commands.add_parser('assess')
    assess.add_argument('source')
    assess.add_argument('target')
    assess.add_argument('--relation', default='depends-on', help='depends-on (default) or addresses')
    assess.add_argument('--outcome', required=True)
    assess.add_argument('--note', required=True)
    commands.add_parser('history')
    commands.add_parser('check')
    commands.add_parser('report')
    args = parser.parse_args()
    try:
        repo = Repository(args.root)
        exit_code = 0
        if args.operation == 'resolve':
            result = repo.resolve(args.reference)
            if not args.content:
                result.pop('body')
        elif args.operation == 'current':
            result = repo.current(args.id)
            result.pop('body')
        elif args.operation == 'assess':
            result = assessments.record(repo, args.source, args.target, args.outcome, args.note, args.relation)
        elif args.operation == 'history':
            result = assessments.load(repo)
        elif args.operation == 'report':
            result = assessments.relation_report(repo)
        else:
            result = assessments.report(repo)
            exit_code = 0 if result['clean'] else 1
        print(json.dumps(result, indent=2, sort_keys=True))
        return exit_code
    except (ValueError, OSError, KeyError, TypeError) as error:
        print(json.dumps({'error': str(error)}, sort_keys=True), file=sys.stderr)
        return 2


if __name__ == '__main__':
    sys.exit(main())
