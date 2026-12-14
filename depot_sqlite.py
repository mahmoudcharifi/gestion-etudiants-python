
import sqlite3
from etudiant import Etudiant


class DepotSQLite:

    def __init__(self, chemin):
        self.chemin = chemin

        with sqlite3.connect(self.chemin) as connexion:
            connexion.execute("""
                CREATE TABLE IF NOT EXISTS etudiants (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    nom TEXT NOT NULL,
                    note REAL NOT NULL CHECK (note BETWEEN 0 AND 20)
                )
            """)

    def ajouter(self, etudiant):
        with sqlite3.connect(self.chemin) as connexion:
            curseur = connexion.execute(
                "INSERT INTO etudiants (nom, note) VALUES (?, ?)",
                (etudiant.nom, etudiant.note)
            )
            return curseur.lastrowid

    def lister(self):
        with sqlite3.connect(self.chemin) as connexion:
            lignes = connexion.execute(
                "SELECT id, nom, note FROM etudiants ORDER BY id"
            ).fetchall()

        return [
            {"id": ligne[0], "nom": ligne[1], "note": ligne[2]}
            for ligne in lignes
        ]

    def chercher(self, identifiant):
        with sqlite3.connect(self.chemin) as connexion:
            ligne = connexion.execute(
                "SELECT id, nom, note FROM etudiants WHERE id = ?",
                (identifiant,)
            ).fetchone()

        if ligne is None:
            return None

        return {
            "id": ligne[0],
            "nom": ligne[1],
            "note": ligne[2]
        }

    def modifier_note(self, identifiant, note):
        Etudiant("Validation", note)

        with sqlite3.connect(self.chemin) as connexion:
            curseur = connexion.execute(
                "UPDATE etudiants SET note = ? WHERE id = ?",
                (float(note), identifiant)
            )
            return curseur.rowcount > 0

    def supprimer(self, identifiant):
        with sqlite3.connect(self.chemin) as connexion:
            curseur = connexion.execute(
                "DELETE FROM etudiants WHERE id = ?",
                (identifiant,)
            )
            return curseur.rowcount > 0

    def bilan(self):
        with sqlite3.connect(self.chemin) as connexion:
            resultat = connexion.execute("""
                SELECT
                    COUNT(*),
                    AVG(note),
                    SUM(CASE WHEN note >= 10 THEN 1 ELSE 0 END)
                FROM etudiants
            """).fetchone()

        return {
            "total": resultat[0],
            "moyenne": resultat[1] or 0,
            "admis": resultat[2] or 0
        }
