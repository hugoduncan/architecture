"""Invocation-local publication with real catalogs and Git; no mocks."""

from scripts import systura_authoring as authoring
from scripts import systura_catalog as catalog
from scripts import systura_publish as publish
from tests.systura_fixtures import R1, PinRepository, tree_state


class DirectPublicationTests(PinRepository):
    def proposal(self, material=True):
        root, head = catalog.repository(self.root)
        arguments = authoring.revision_arguments(
            "R1", material, "continuing-requirement" if material else None)
        return authoring.revision_proposal(root, head, arguments, [])

    def test_apply_uses_current_inputs_not_an_earlier_preview(self):
        earlier = self.proposal()
        self.write(R1, self.read(R1).replace("Text.", "Edited."))
        head = self.git("rev-parse", "HEAD")
        index = tree_state(self.root)[1]
        with publish.operation_lock(self.root):
            current = self.proposal()
            applied = publish.apply_proposal(self.root, current, self.proposal)
        self.assertNotEqual(earlier.request, applied.request)
        self.assertIn("Edited.", self.read(R1))
        self.assertIn("Revision: 2", self.read(R1))
        self.assertEqual(head, self.git("rev-parse", "HEAD"))
        self.assertEqual(index, tree_state(self.root)[1])
        self.assertFalse(publish.journal_path(self.root).exists())

    def test_changes_after_invocation_capture_refuse_even_for_no_op(self):
        for material in (True, False):
            with self.subTest(material=material):
                with publish.operation_lock(self.root):
                    proposed = self.proposal(material)
                    self.write(R1, self.read(R1) + "\nExternal edit.\n")
                    state = tree_state(self.root)
                    with self.assertRaises(catalog.CatalogError) as raised:
                        publish.apply_proposal(self.root, proposed,
                                               lambda: self.proposal(material))
                self.assertEqual("capture-race", raised.exception.code)
                self.assertEqual(state, tree_state(self.root))
                self.assertFalse(publish.journal_path(self.root).exists())

    def test_unfinished_journal_refuses_direct_publication(self):
        proposed = self.proposal()
        journal = publish.journal_path(self.root)
        journal.write_text("{}")
        state = tree_state(self.root)
        with publish.operation_lock(self.root):
            with self.assertRaises(catalog.CatalogError) as raised:
                publish.apply_proposal(self.root, proposed, self.proposal)
        self.assertEqual("recovery-required", raised.exception.code)
        self.assertEqual("{}", journal.read_text())
        self.assertEqual(state, tree_state(self.root))
