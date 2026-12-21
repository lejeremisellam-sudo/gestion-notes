"""Tests unitaires du module notes (lancer avec : python -m unittest)."""

import os
import tempfile
import unittest

import notes


class TestNotes(unittest.TestCase):
    def setUp(self):
        self.classe = {"Alice": [12, 16], "Bob": [8, 10], "Chloé": []}

    def test_ajouter_etudiant(self):
        self.assertTrue(notes.ajouter_etudiant(self.classe, "David"))
        self.assertFalse(notes.ajouter_etudiant(self.classe, "Alice"))
        with self.assertRaises(ValueError):
            notes.ajouter_etudiant(self.classe, "   ")

    def test_supprimer_etudiant(self):
        self.assertTrue(notes.supprimer_etudiant(self.classe, "Bob"))
        self.assertFalse(notes.supprimer_etudiant(self.classe, "Bob"))

    def test_ajouter_note(self):
        notes.ajouter_note(self.classe, "Chloé", 15)
        self.assertEqual(self.classe["Chloé"], [15])
        with self.assertRaises(ValueError):
            notes.ajouter_note(self.classe, "Chloé", 25)
        with self.assertRaises(KeyError):
            notes.ajouter_note(self.classe, "Inconnu", 10)

    def test_moyennes(self):
        self.assertEqual(notes.moyenne([12, 16]), 14)
        self.assertIsNone(notes.moyenne([]))
        self.assertEqual(notes.moyenne_classe(self.classe), 11.5)

    def test_meilleur_et_classement(self):
        self.assertEqual(notes.meilleur_etudiant(self.classe), ("Alice", 14))
        self.assertEqual(notes.classement(self.classe), [("Alice", 14), ("Bob", 9)])
        self.assertIsNone(notes.meilleur_etudiant({"Zoé": []}))

    def test_sauvegarde_et_chargement(self):
        with tempfile.TemporaryDirectory() as dossier:
            chemin = os.path.join(dossier, "classe.json")
            notes.sauvegarder(self.classe, chemin)
            self.assertEqual(notes.charger(chemin), self.classe)
            self.assertEqual(notes.charger(os.path.join(dossier, "absent.json")), {})


if __name__ == "__main__":
    unittest.main()
