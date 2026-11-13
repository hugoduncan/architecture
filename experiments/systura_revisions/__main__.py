"""Run with python3 -m experiments.systura_revisions; use only disposable roots."""

import argparse
import json
from pathlib import Path

from experiments.systura_revisions.model import assess, observe, report
from experiments.systura_revisions.storage import load, save_outputs


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('root', type=Path)
    parser.add_argument('--mode', choices=['documents', 'graph'], required=True)
    parser.add_argument('--assess', nargs=3, metavar=('SOURCE', 'TARGET', 'OUTCOME'))
    parser.add_argument('--note', default='')
    args = parser.parse_args()
    path = args.root / 'ledger.json'
    previous = json.loads(path.read_text()) if path.exists() else None
    ledger = observe(load(args.root, args.mode), previous)
    if args.assess:
        ledger = assess(ledger, *args.assess, args.note)
    save_outputs(args.root, ledger)
    print(json.dumps(report(ledger), indent=2))


if __name__ == '__main__':
    main()
