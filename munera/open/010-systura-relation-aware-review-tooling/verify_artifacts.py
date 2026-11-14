"""Verify task documentation and optional pre-pass live assessment byte manifest."""

import argparse
import hashlib
import json
from pathlib import Path
import re
from urllib.parse import unquote, urlsplit


ROOT = Path(__file__).resolve().parents[3]
TASK = Path(__file__).resolve().parent


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--assessment-baseline', type=Path)
    args = parser.parse_args()
    files = sorted({ROOT / 'systura.md', *ROOT.glob('systura/**/*.md'),
                    *ROOT.glob('systura-protocol/**/*.md'), *TASK.glob('*.md')})
    links = 0
    failures = []
    for path in files:
        text = path.read_text()
        if len(text.split()) >= 1000:
            failures.append(f'{path.relative_to(ROOT)}: at least 1,000 words')
        # Ignore code examples; validate local inline Markdown file destinations.
        text = re.sub(r'(?ms)^```[^\n]*\n.*?^```[^\n]*$', '', text)
        text = re.sub(r'`[^`\n]+`', '', text)
        for target in re.findall(r'\[[^\]\n]*\]\(([^)\s]+)\)', text):
            parsed = urlsplit(target.strip('<>'))
            if parsed.scheme or parsed.netloc or not parsed.path:
                continue
            links += 1
            if not (path.parent / unquote(parsed.path)).exists():
                failures.append(f'{path.relative_to(ROOT)}: missing {target}')
    print(f'{len(files)} Markdown files checked for <1,000 words; {links} local file links checked')
    if args.assessment_baseline:
        expected = json.loads(args.assessment_baseline.read_text())
        actual = {str(path.relative_to(ROOT)): hashlib.sha256(path.read_bytes()).hexdigest()
                  for path in (ROOT / 'systura/assessments').glob('*.json')}
        if actual != expected:
            failures.append('live assessment set or bytes changed')
        else:
            print(f'{len(actual)} live assessment JSON files byte-identical; no additions/deletions')
    if failures:
        raise SystemExit('\n'.join(failures))
    print('Artifact validation passed (file targets, not Markdown anchor semantics).')


if __name__ == '__main__':
    main()
