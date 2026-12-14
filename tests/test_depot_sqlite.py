
import unittest
import os
import tempfile

from etudiant import Etudiant
from depot_sqlite import DepotSQLite


class TestDepotSQLite(unittest.TestCase):

    def setUp(self):
        self.fichier_temporaire = tempfile.NamedTemporaryFile(
            suffix=".db", delete=False
        )
        self.fichier_temporaire.close()

        self.depot = DepotSQLite(self.fichier_temporaire.name)

    def tearDown(self):
        os.remove(self.fichier_temporaire.name)

    def test_ajouter(self):
        identifiant = self.depot.ajouter(Etudiant("Mahmoud", 18))
        self.assertEqual(identifiant, 1)

    def test_lister(self):
        self.depot.ajouter(Etudiant("Mahmoud", 18))
        etudiants = self.depot.lister()

        self.assertEqual(len(etudiants), 1)
        self.assertEqual(etudiants[0]["nom"], "Mahmoud")

    def test_chercher(self):
        identifiant = self.depot.ajouter(Etudiant("Sara", 15))
        etudiant = self.depot.chercher(identifiant)

        self.assertEqual(etudiant["nom"], "Sara")
        self.assertEqual(etudiant["note"], 15)

    def test_chercher_inexistant(self):
        self.assertIsNone(self.depot.chercher(999))

    def test_modifier_note(self):
        identifiant = self.depot.ajouter(Etudiant("Ahmed", 12))

        resultat = self.depot.modifier_note(identifiant, 17)
        etudiant = self.depot.chercher(identifiant)

        self.assertTrue(resultat)
        self.assertEqual(etudiant["note"], 17)

    def test_supprimer(self):
        identifiant = self.depot.ajouter(Etudiant("Youssef", 14))

        resultat = self.depot.supprimer(identifiant)

        self.assertTrue(resultat)
        self.assertIsNone(self.depot.chercher(identifiant))

    def test_bilan(self):
        self.depot.ajouter(Etudiant("Ahmed", 15))
        self.depot.ajouter(Etudiant("Sara", 8))
        self.depot.ajouter(Etudiant("Youssef", 17))

        bilan = self.depot.bilan()

        self.assertEqual(bilan["total"], 3)
        self.assertEqual(bilan["moyenne"], 40 / 3)
        self.assertEqual(bilan["admis"], 2)


if __name__ == "__main__":
    unittest.main()
