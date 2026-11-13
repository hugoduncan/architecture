"""Behavior tests using real temporary repository files; no mocks."""

from pathlib import Path
import subprocess
import sys
import tempfile
import unittest

from scripts.systura_relationships import assertions, render_index, run


SCRIPT = Path(__file__).resolve().parents[1] / "scripts" / "systura_relationships.py"


class RepositoryTests(unittest.TestCase):
    def setUp(self):
        self.temporary = tempfile.TemporaryDirectory()
        self.addCleanup(self.temporary.cleanup)
        self.root = Path(self.temporary.name).resolve()
        self.add("R1", "requirements", "Find records")
        self.add("Q1", "qualities", "Context usage")
        self.decision = self.add("D1", "decisions", "Use index", "\n## Relationships\n\n"
                                 "- Addresses: [R1 — Find records](../requirements/R1-record.md)\n"
                                 "- Affects: [Q1 — Context usage](../qualities/Q1-record.md)\n")
        self.output = self.root / "systura/relationships-index.tsv"

    def add(self, ident, kind, title, body="", archived=False):
        directory = self.root / "systura/example" / kind
        if archived:
            directory /= "archived"
        directory.mkdir(parents=True, exist_ok=True)
        path = directory / f"{ident}-record.md"
        path.write_text(f"# {ident} {title}\n{body}", encoding="utf-8")
        index_dir = self.root / "systura"
        if archived:
            index_dir /= "archived"
        index_dir.mkdir(exist_ok=True)
        with (index_dir / f"{kind}-index.tsv").open("a", encoding="utf-8") as stream:
            stream.write(f"{ident}\texample\t{title}\t{path.relative_to(self.root).as_posix()}\n")
        return path

    def change_decision(self, old, new):
        self.decision.write_text(self.decision.read_text(encoding="utf-8").replace(old, new), encoding="utf-8")

    def test_deterministic_index_supports_incoming_and_outgoing_discovery(self):
        expected = "D1\taddresses\tR1\nD1\taffects\tQ1\n"
        self.assertEqual(expected, render_index(self.root))
        run(self.root, "build")
        first = self.output.read_bytes()
        run(self.root, "build")
        self.assertEqual(first, self.output.read_bytes())
        edges = [line.split("\t") for line in expected.splitlines()]
        self.assertEqual([["D1", "addresses", "R1"]], [e for e in edges if e[2] == "R1"])
        self.assertEqual(2, len([e for e in edges if e[0] == "D1"]))
        self.assertEqual(2, run(self.root, "check"))

    def test_unknown_target_fails_without_replacing_index(self):
        run(self.root, "build")
        before = self.output.read_bytes()
        self.change_decision("[R1 —", "[R9 —")
        with self.assertRaisesRegex(ValueError, "unknown target ID R9"):
            run(self.root, "build")
        self.assertEqual(before, self.output.read_bytes())

    def test_incorrect_target_path_fails(self):
        self.change_decision("../requirements/R1-record.md", "../qualities/Q1-record.md")
        with self.assertRaisesRegex(ValueError, "target path does not match R1"):
            render_index(self.root)

    def test_incorrect_target_title_fails(self):
        self.change_decision("[R1 — Find records]", "[R1 — Wrong title]")
        with self.assertRaisesRegex(ValueError, "target title does not match R1"):
            render_index(self.root)

    def test_duplicate_edge_fails_but_different_relation_is_allowed(self):
        link = "- Related to: [R1 — Find records](../requirements/R1-record.md)\n"
        with self.decision.open("a", encoding="utf-8") as stream:
            stream.write(link)
        self.assertIn("D1\trelated-to\tR1\n", render_index(self.root))
        with self.decision.open("a", encoding="utf-8") as stream:
            stream.write(link)
        with self.assertRaisesRegex(ValueError, "duplicate relationship"):
            render_index(self.root)

    def test_relation_endpoint_types_are_checked(self):
        self.change_decision("- Addresses:", "- Affects:")
        with self.assertRaisesRegex(ValueError, "Affects must target a quality"):
            render_index(self.root)
        self.change_decision("- Affects: [R1", "- Addresses: [R1")
        self.change_decision("- Affects: [Q1", "- Addresses: [Q1")
        with self.assertRaisesRegex(ValueError, "Addresses must link a decision to a requirement"):
            render_index(self.root)

    def test_duplicate_ids_across_archive_are_rejected(self):
        self.add("R1", "requirements", "Old records", archived=True)
        with self.assertRaisesRegex(ValueError, "duplicate proposition ID R1"):
            render_index(self.root)

    def test_index_identity_and_path_are_checked(self):
        index = self.root / "systura/decisions-index.tsv"
        original = index.read_text(encoding="utf-8")
        for bad, message in (
            (original.replace("Use index", "Wrong title"), "heading does not match"),
            (original.replace("\texample\t", "\tother\t"), "path does not match"),
            (original.replace("D1-record.md", "D1-missing.md"), "missing or out-of-repository"),
            ("D1\texample\tUse index\n", "four nonempty"),
        ):
            with self.subTest(message=message):
                index.write_text(bad, encoding="utf-8")
                with self.assertRaisesRegex(ValueError, message):
                    render_index(self.root)
        index.write_text(original, encoding="utf-8")

    def test_unindexed_definition_is_rejected(self):
        orphan = self.decision.parent / "D2-orphan.md"
        orphan.write_text("# D2 Orphan\n", encoding="utf-8")
        with self.assertRaisesRegex(ValueError, "unindexed definitions"):
            render_index(self.root)

    def test_retirement_and_restoration_preserve_incoming_and_outgoing_edges(self):
        self.add("D2", "decisions", "New index", "\n## Relationships\n\n"
                 "- Replaces: [D1 — Use index](D1-record.md)\n")
        before = render_index(self.root)
        active_index = self.root / "systura/decisions-index.tsv"
        active_rows = active_index.read_text(encoding="utf-8")
        d1_row = active_rows.splitlines(keepends=True)[0]
        old_text = self.decision.read_text(encoding="utf-8")
        archived = self.decision.parent / "archived" / self.decision.name
        archived.parent.mkdir()
        self.decision.rename(archived)
        archived.write_text(old_text.replace("../requirements/", "../../requirements/")
                            .replace("../qualities/", "../../qualities/"), encoding="utf-8")
        active_index.write_text(active_rows.replace(d1_row, ""), encoding="utf-8")
        archive_index = self.root / "systura/archived/decisions-index.tsv"
        archive_index.parent.mkdir()
        archive_index.write_text(d1_row.replace("decisions/D1", "decisions/archived/D1"), encoding="utf-8")
        replacement = self.decision.parent / "D2-record.md"
        original_replacement = replacement.read_text(encoding="utf-8")
        replacement.write_text(original_replacement.replace("(D1-record.md)", "(archived/D1-record.md)"), encoding="utf-8")
        self.assertEqual(before, render_index(self.root))
        self.assertNotIn("D1\t", active_index.read_text(encoding="utf-8"))
        self.assertIn("D1\t", archive_index.read_text(encoding="utf-8"))
        archived.rename(self.decision)
        self.decision.write_text(old_text, encoding="utf-8")
        active_index.write_text(active_rows, encoding="utf-8")
        archive_index.write_text("", encoding="utf-8")
        replacement.write_text(original_replacement, encoding="utf-8")
        self.assertEqual(before, render_index(self.root))

    def test_empty_relationship_set_has_empty_output(self):
        self.decision.write_text("# D1 Use index\n", encoding="utf-8")
        self.assertEqual(0, run(self.root, "build"))
        self.assertEqual(b"", self.output.read_bytes())
        self.assertEqual(0, run(self.root, "check"))

    def test_cli_check_is_read_only_and_reports_missing_stale_and_invalid_sources(self):
        def cli(operation):
            return subprocess.run([sys.executable, str(SCRIPT), operation, "--root", str(self.root)],
                                  capture_output=True, text=True, check=False)

        missing = cli("check")
        self.assertEqual(1, missing.returncode)
        self.assertIn("missing or stale", missing.stderr)
        self.assertFalse(self.output.exists())
        self.assertEqual(0, cli("build").returncode)
        self.assertEqual(0, cli("check").returncode)
        self.output.write_text("stale\n", encoding="utf-8")
        self.assertEqual(1, cli("check").returncode)
        self.assertEqual("stale\n", self.output.read_text(encoding="utf-8"))
        self.change_decision("- Addresses:", "- Invented:")
        invalid = cli("build")
        self.assertEqual(1, invalid.returncode)
        self.assertIn("unsupported relationship label", invalid.stderr)
        self.assertEqual("stale\n", self.output.read_text(encoding="utf-8"))


class SyntaxTests(unittest.TestCase):
    def test_fenced_examples_and_prose_links_are_not_assertions(self):
        text = ("```markdown\n## Relationships\n- Invalid example\n```\n"
                "## Rationale\n[R9 — prose](missing.md)\n"
                "## Relationships\n- Depends on: [D2 — Other](D2.md)\n"
                "## Consequences\nExplanation outside section.\n")
        edges = list(assertions(text, "fixture"))
        self.assertEqual([("depends-on", "D2", "Other", "D2.md")], [e[1:] for e in edges])

    def test_malformed_sections_are_not_silently_ignored(self):
        for body, message in (
            ("- Unknown: [R1 — Title](R1.md)", "unsupported relationship"),
            ("- Addresses: R1", "malformed relationship"),
            ("- Addresses: [R1 — Title](R1.md#fragment)", "malformed relationship"),
            ("```\nexample\n```", "permits only assertion"),
            ("## Relationships", "duplicate Relationships section"),
        ):
            with self.subTest(body=body):
                with self.assertRaisesRegex(ValueError, message):
                    list(assertions("## Relationships\n" + body + "\n", "fixture"))


if __name__ == "__main__":
    unittest.main()
