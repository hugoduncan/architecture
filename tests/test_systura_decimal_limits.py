"""Real-Git numeric admission and JSON serialization boundaries."""

import json
import os
from tests.systura_fixtures import scoped_args

import subprocess
import sys

from scripts import systura_catalog as catalog, systura_publish as publish
from tests.systura_fixtures import SCRIPTS, RepoFixture, tree_state


class DecimalLimitTests(RepoFixture):
    def invoke(self, *args, code=2):
        before = tree_state(self.repo.root)
        head = self.repo.git("rev-parse", "HEAD")
        result = subprocess.run(
            [sys.executable, str(SCRIPTS / "systura.py"), '--root', str(self.repo.root), *scoped_args(args, group="review")],
            capture_output=True, text=True,
            env={**os.environ, 'PYTHONINTMAXSTRDIGITS': '640'})
        self.assertEqual(code, result.returncode, result.stdout + result.stderr)
        self.assertEqual('', result.stderr)
        payload = json.loads(result.stdout)
        self.assertEqual(before, tree_state(self.repo.root))
        self.assertEqual(head, self.repo.git("rev-parse", "HEAD"))
        self.assertFalse(publish.journal_path(self.repo.root).exists())
        if code == 2:
            self.assertEqual([], payload['pending'])
            self.assertFalse({'nodes', 'edges', 'node_count', 'occurrences', 'changed'} & payload.keys())
        return payload

    def test_reject_markers_pins_and_selectors_consistently(self):
        records = {'A': {}, 'B': {'links': [('Depends on', 'A@1', 'A')]}}
        self.repo.commit('baseline', records)
        for digits in (catalog.MAX_REVISION_DIGITS + 1, 4301):
            number = '9' * digits
            with self.subTest(digits=digits, boundary='marker'):
                self.repo.write({**records, 'A': {'revision': 'Revision: ' + number}})
                result = self.invoke('validate', '--state', 'working')
                self.assertEqual('invalid-catalog', result['error']['code'])
                self.assertEqual('A', result['error']['detail']['id'])
                self.assertEqual(3, result['error']['detail']['line'])
            with self.subTest(digits=digits, boundary='pin'):
                self.repo.write({'A': {}, 'B': {'links': [('Depends on', 'A@' + number, 'A')]}})
                result = self.invoke('graph', '--state', 'working')
                self.assertEqual('invalid-catalog', result['error']['code'])
                self.assertEqual('B', result['error']['detail']['source'])
                self.assertEqual('A', result['error']['detail']['target'])
                self.assertIn('location', result['error']['detail'])
            self.repo.write(records)
            with self.subTest(digits=digits, boundary='selector'):
                result = self.invoke('resolve', 'A@' + number)
                self.assertEqual('usage', result['error']['code'])
                self.assertEqual('A', result['error']['detail']['id'])
            for option in ('--revision', '--prepared-revision'):
                args = ['pin', 'B', 'depends-on', 'A', '--affirm-reconciled',
                        '--source-classification']
                if option == '--revision':
                    args += ['non-material', '--revision', number]
                else:
                    args += ['prepared-material', '--revision', '1',
                             '--prepared-revision', number]
                for mode in ((), ('--apply',)):
                    with self.subTest(digits=digits, boundary=option, mode=mode):
                        result = self.invoke(*args, *mode)
                        self.assertEqual('usage', result['error']['code'])
                        self.assertIn(
                            f'positive decimal revision of at most {catalog.MAX_REVISION_DIGITS} digits',
                            result['error']['message'])

    def test_maximum_round_trips_and_allocation_overflow_is_structured(self):
        number = '9' * catalog.MAX_REVISION_DIGITS
        self.repo.commit('maximum', {
            'A': {'revision': 'Revision: ' + number},
            'B': {'links': [('Depends on', 'A@' + number, 'A')]}})
        graph = self.invoke('graph', code=0)
        self.assertEqual(int(number), graph['nodes'][0]['revision'])
        self.assertEqual(int(number), graph['edges'][0]['pin'])
        resolved = self.invoke('resolve', 'A@' + number, code=0)
        self.assertEqual(int(number), resolved['revision'])
        self.assertTrue(resolved['occurrences'])
        for mode in ((), ('--apply',)):
            with self.subTest(mode=mode):
                result = self.invoke('revision', 'A', '--material', '--reason',
                                     'complete-unknown', *mode)
                self.assertEqual('invalid-catalog', result['error']['code'])
                self.assertEqual('A', result['error']['detail']['id'])
