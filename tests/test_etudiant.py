
import unittest
from etudiant import Etudiant


class TestEtudiant(unittest.TestCase):

    def test_creation_etudiant(self):
        e = Etudiant("Ahmed", 15)
        self.assertEqual(e.nom, "Ahmed")
        self.assertEqual(e.note, 15.0)

    def test_etudiant_admis(self):
        e = Etudiant("Sara", 12)
        self.assertTrue(e.admis)

    def test_etudiant_non_admis(self):
        e = Etudiant("Youssef", 8)
        self.assertFalse(e.admis)

    def test_nom_vide(self):
        with self.assertRaises(ValueError):
            Etudiant("", 12)

    def test_note_invalide(self):
        with self.assertRaises(ValueError):
            Etudiant("Ahmed", 25)


if __name__ == "__main__":
    unittest.main()
