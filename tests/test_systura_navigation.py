"""Pure navigation rewrite cases; no repository setup."""

import unittest
from scripts.systura_navigation import rewrite


class NavigationTests(unittest.TestCase):
    def test_fenced_inline_code_and_historical_references_are_preserved(self):
        text = ('[A — A](A-record.md)\n`[A — A](A-record.md)`\n'
                '```markdown\n[A — A](A-record.md)\n```\nA@abcdef\n')
        changed = rewrite(text, 'docs/B.md', 'docs/B.md', {'docs/A-record.md': 'docs/archived/A-record.md'},
                          {'docs/A-record.md': ('A', 'New')})
        self.assertTrue(changed.startswith('[A — New](archived/A-record.md)'))
        self.assertIn('`[A — A](A-record.md)`', changed)
        self.assertIn('```markdown\n[A — A](A-record.md)\n```', changed)
        self.assertTrue(changed.endswith('A@abcdef\n'))


    def test_escaped_delimiters_preserve_literals_and_even_runs_allow_links(self):
        for count in range(5):
            with self.subTest(backslashes=count):
                prefix = '\\' * count
                text = prefix + '[A](A.md)'
                expected = text if count % 2 else prefix + '[A](new.md)'
                self.assertEqual(expected, rewrite(text, 'docs/B.md', 'docs/B.md',
                                                  {'docs/A.md': 'docs/new.md'}, {}))
        text = r'\![A](A.md)'
        self.assertEqual(r'\![A](new.md)', rewrite(
            text, 'docs/B.md', 'docs/B.md', {'docs/A.md': 'docs/new.md'}, {}))
        for text in (r'!\[A](A.md)', r'\[A](%41.md?view=1)',
                     r'\[a]: %41.md?view=1', r'\<img src="A.md">'):
            with self.subTest(literal=text):
                self.assertEqual(text, rewrite(text, 'docs/B.md', 'docs/archived/B.md',
                                              {'docs/A.md': 'docs/new.md'}, {}))


    def test_escaped_backticks_do_not_hide_navigation(self):
        for count in range(5):
            with self.subTest(backslashes=count):
                prefix = '\\' * count
                text = prefix + '`[A](A.md)\\`'
                expected = text.replace('A.md', 'new.md') if count % 2 else text
                self.assertEqual(expected, rewrite(
                    text, 'docs/B.md', 'docs/B.md', {'docs/A.md': 'docs/new.md'}, {}))
        cases = (
            (r'\`[A](A.md)\`', r'\`[A](new.md)\`'),
            (r'`code\` [A](A.md) \`', r'`code\` [A](new.md) \`'),
            (r'\``[A](A.md)`', r'\``[A](A.md)`'),
            (r'``[A](A.md)\`` [A](A.md)', r'``[A](A.md)\`` [A](new.md)'),
        )
        for text, expected in cases:
            with self.subTest(text=text):
                self.assertEqual(expected, rewrite(
                    text, 'docs/B.md', 'docs/B.md', {'docs/A.md': 'docs/new.md'}, {}))


    def test_container_examples_in_code_and_unaffected_html_are_preserved(self):
        examples = ('<a title="[A](A.md)">example</a>',
                    '![alt [A](A.md)](image.png)',
                    '[outer [A](A.md)](other.md)')
        for example in examples:
            with self.subTest(example=example):
                text = f'`{example}`\n\n```markdown\n{example}\n```\n[A](A.md)\n'
                self.assertEqual(text.replace('\n[A](A.md)', '\n[A](new.md)'),
                                 rewrite(text, 'docs/B.md', 'docs/B.md',
                                         {'docs/A.md': 'docs/new.md'}, {}))
        text = '<a title="[Other](other.md)">example</a> [A](A.md)\n'
        self.assertEqual(text.replace('[A](A.md)', '[A](new.md)'),
                         rewrite(text, 'docs/B.md', 'docs/B.md',
                                 {'docs/A.md': 'docs/new.md'}, {}))


    def test_equivalent_paths_preserve_external_links_and_code_examples(self):
        examples = ('![A](./A.md)', '[a]: nested/../A.md',
                    '<a href="./A.md">A</a>')
        for example in examples:
            with self.subTest(example=example):
                text = f'`{example}`\n\n```markdown\n{example}\n```\n'
                text += ('![A](https://example.org/docs/./A.md)\n'
                         '<a href="//example.org/docs/./A.md">A</a>\n'
                         '[remote]: https://example.org/docs/../docs/A.md\n'
                         '[A](nested/../A.md#subject)\n')
                self.assertEqual(text.replace('[A](nested/../A.md#subject)',
                                              '[A](new.md#subject)'),
                                 rewrite(text, 'docs/B.md', 'docs/B.md',
                                         {'docs/A.md': 'docs/new.md'}, {}))
        with self.assertRaisesRegex(ValueError, 'outside supported'):
            rewrite('![A](nested/../A.md)', 'docs/B.md', 'docs/B.md',
                    {}, {'docs/A.md': ('A', 'New')})


    def test_encoded_query_external_urls_and_code_are_preserved(self):
        for path in ('%41.md', './A.md?view=1'):
            with self.subTest(path=path):
                examples = (f'![A]({path})\n[a]: {path}\n'
                            f'<a href="{path}">A</a>')
                text = (f'`{examples}`\n\n```markdown\n{examples}\n```\n'
                        f'![A](https://example.org/{path})\n'
                        f'[remote]: https://example.org/{path}\n'
                        f'<a href="//example.org/{path}">A</a>\n'
                        '[A](A.md)\n')
                self.assertEqual(text.replace('[A](A.md)', '[A](new.md)'),
                                 rewrite(text, 'docs/B.md', 'docs/B.md',
                                         {'docs/A.md': 'docs/new.md'}, {}))


    def test_only_navigation_destinations_are_validated(self):
        text = ('Is this ready? Coverage is 100%. Use \\* for a literal asterisk.\n'
                '[Ready? 100%](other.md)\n'
                '<span title="Ready? 100%">Text</span>\n'
                '[a]: other.md "Ready? 100%"\n'
                '![Ready? 100%](other.md)\n'
                '[A](A.md)\n')
        self.assertEqual(text.replace('[A](A.md)', '[A](new.md)'),
                         rewrite(text, 'docs/B.md', 'docs/B.md',
                                 {'docs/A.md': 'docs/new.md'}, {}))


    def test_reference_container_prefixes_are_detected_without_parsing_prose(self):
        for prefix in ('> ', '>> ', '- ', '+ ', '* ', '1. ', '2) ', '> - ', '- > ', '  > 1. '):
            with self.subTest(prefix=prefix):
                text = prefix + '[a]: ./A.md\n'
                with self.assertRaisesRegex(ValueError, 'outside supported'):
                    rewrite(text, 'docs/B.md', 'docs/B.md',
                            {'docs/A.md': 'docs/new.md'}, {})
                with self.assertRaisesRegex(ValueError, 'unsupported navigation'):
                    rewrite(text, 'docs/B.md', 'docs/archived/B.md', {}, {})
        text = 'Prose > [a]: A.md\nEscaped \\> [a]: A.md\n'
        self.assertEqual(text, rewrite(text, 'docs/B.md', 'docs/B.md',
                                       {'docs/A.md': 'docs/new.md'}, {}))


    def test_title_repair_rejects_affected_unsupported_container(self):
        with self.assertRaisesRegex(ValueError, 'outside supported'):
            rewrite('<span title="[A — Old](A.md)">example</span> [A — Old](A.md)',
                    'docs/B.md', 'docs/B.md', {}, {'docs/A.md': ('A', 'New')})


    def test_version_pinned_markdown_citation_is_not_retargeted(self):
        text = '[A@abcdef](A-record.md)\n[A](A-record.md)\n'
        actual = rewrite(text, 'docs/B.md', 'docs/B.md',
                         {'docs/A-record.md': 'docs/archived/A-record.md'}, {})
        self.assertTrue(actual.startswith('[A@abcdef](A-record.md)'))
        self.assertIn('[A](archived/A-record.md)', actual)


    def test_pinned_labels_keep_number_while_title_and_path_are_repaired(self):
        moves = {'docs/A-record.md': 'docs/archived/A-record.md'}
        titles = {'docs/A-record.md': ('A', 'New')}
        text = ('- Depends on: [A@3 — Old](A-record.md)\n'
                '- Depends on: [A — Old](A-record.md)\n'
                '[A@3](A-record.md) and [Custom](A-record.md#x)\n'
                '[AB@3 — Old](A-record.md)\n')
        actual = rewrite(text, 'docs/B.md', 'docs/B.md', moves, titles)
        self.assertEqual('- Depends on: [A@3 — New](archived/A-record.md)\n'
                         '- Depends on: [A — New](archived/A-record.md)\n'
                         '[A@3](A-record.md) and [Custom](archived/A-record.md#x)\n'
                         '[AB@3 — Old](archived/A-record.md)\n', actual)


    def test_archived_source_pins_survive_target_rename(self):
        actual = rewrite('- Depends on: [A@2 — Old](../A-record.md)\n',
                         'docs/archived/B.md', 'docs/archived/B.md',
                         {'docs/A-record.md': 'docs/A-renamed.md'},
                         {'docs/A-record.md': ('A', 'New')})
        self.assertEqual('- Depends on: [A@2 — New](../A-renamed.md)\n', actual)


    def test_multibacktick_code_and_external_fragment_links_stay_literal(self):
        text = '``literal ` [U](U-record.md)``\n[Web](https://example.com) [Section](#subject)\n'
        actual = rewrite(text, 'docs/A.md', 'docs/archived/A.md', {'docs/A.md': 'docs/archived/A.md'}, {})
        self.assertEqual(text, actual)


    def test_unsupported_local_destinations_fail_instead_of_changing_meaning(self):
        for destination in ('U-record.md?view=1', '%55-record.md', 'U%2drecord.md'):
            with self.subTest(destination=destination), self.assertRaisesRegex(ValueError, 'unsupported relative'):
                rewrite(f'[U]({destination})\n', 'docs/A.md', 'docs/archived/A.md',
                        {'docs/A.md': 'docs/archived/A.md'}, {})


    def test_unmatched_runs_and_multiline_code_spans_preserve_examples(self):
        for text in ('`` unmatched `literal [U](U-record.md)`\n',
                     '`literal\n[U](U-record.md)\n`\n',
                     '``literal `\n[U](U-record.md)``\n'):
            with self.subTest(text=text):
                self.assertEqual(text, rewrite(text, 'docs/A.md', 'docs/archived/A.md',
                                              {'docs/A.md': 'docs/archived/A.md'}, {}))


    def test_backticks_cannot_hide_links_across_paragraph_boundaries(self):
        text = '`unmatched opener\n\n[U](U-record.md)\n\nunmatched closer`\n'
        actual = rewrite(text, 'docs/A.md', 'docs/archived/A.md',
                         {'docs/A.md': 'docs/archived/A.md'}, {})
        self.assertIn('[U](../U-record.md)', actual)



if __name__ == "__main__":
    unittest.main()
