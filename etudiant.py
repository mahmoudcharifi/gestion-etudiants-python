
class Etudiant:
    def __init__(self, nom, note):
        if not isinstance(nom, str):
            raise TypeError("Le nom doit être une chaîne de caractères.")

        if not nom.strip():
            raise ValueError("Le nom ne peut pas être vide.")

        self.nom = nom.strip()
        self.note = note

    @property
    def note(self):
        return self._note

    @note.setter
    def note(self, valeur):
        if isinstance(valeur, bool) or not isinstance(valeur, (int, float)):
            raise TypeError("La note doit être un nombre.")

        if not 0 <= valeur <= 20:
            raise ValueError("La note doit être comprise entre 0 et 20.")

        self._note = float(valeur)

    @property
    def admis(self):
        return self.note >= 10
