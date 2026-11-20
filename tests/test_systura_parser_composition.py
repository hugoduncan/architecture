"""Capability parsers compose without executing repository operations."""
import unittest

from scripts import systura_cli as cli
from scripts import systura_review as review
from scripts import systura_maintain as maintain
from scripts import systura_relationships as relationships


class ParserCompositionTests(unittest.TestCase):
    def parse(self, group, words):
        parser = cli.parser('composition', 'Parser composition contract')
        groups = cli.decisions_parser(parser).add_subparsers(dest='group', required=True)
        modules = {'review': review, 'maintain': maintain, 'relationships': relationships}
        for name, module in modules.items():
            module.register_commands(groups.add_parser(name))
        args = parser.parse_args(['decisions', group, *words])
        if group != 'relationships':
            args = modules[group].validate_arguments(args)
        return args

    def test_defaults_and_handler_selectors(self):
        for group, words, field, value, defaults in (
            ('review', ['current', 'R1'], 'command', 'current', {'state': 'head'}),
            ('review', ['status', '--all'], 'command', 'status', {'state': 'working'}),
            ('review', ['revision', 'R1', '--non-material'], 'command', 'revision', {'apply': False}),
            ('maintain', ['reindex', '--non-material'], 'operation', 'reindex', {'apply': False}),
            ('maintain', ['recover', '--apply'], 'operation', 'recover', {'apply': True}),
            ('relationships', ['check'], 'command', 'check', {'state': 'working'}),
            ('relationships', ['build'], 'command', 'build', {'apply': False}),
        ):
            with self.subTest(group=group, words=words):
                args = self.parse(group, words)
                self.assertEqual(group, args.group)
                self.assertEqual(value, getattr(args, field))
                for key, expected in defaults.items():
                    self.assertEqual(expected, getattr(args, key))

    def test_semantic_rejections_survive_composition(self):
        cases = {
            'review': [
                ['status'], ['status', 'R1', '--all'],
                ['revision', 'R1', '--material'],
                ['revision', 'R1', '--non-material', '--reason', 'complete-unknown'],
                ['resolve', 'R1@1', '--commit', 'short'],
                ['pin', 'D1', 'depends-on', 'R1', '--revision', '1',
                 '--source-classification', 'non-material'],
                ['pin', 'D1', 'depends-on', 'R1', '--revision', '1',
                 '--affirm-reconciled', '--source-classification', 'prepared-material'],
            ],
            'maintain': [['recover'], ['reindex'], ['change', 'R1', '--non-material'],
                         ['change', 'R1', '--title', 'New']],
            'relationships': [['check', '--apply'], ['build', '--state', 'head']],
        }
        for group, inputs in cases.items():
            for words in inputs:
                with self.subTest(group=group, words=words), self.assertRaises(cli.Usage):
                    self.parse(group, words)
