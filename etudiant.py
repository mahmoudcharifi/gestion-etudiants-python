
class Etudiant:
    def __init__(self, nom, note):

        # Validation du nom
        if not isinstance(nom, str):
            raise TypeError("Le nom doit être une chaîne de caractères.")

        if not nom.strip():
            raise ValueError("Le nom ne peut pas être vide.")

        # Validation de la note
        if isinstance(note, bool) or not isinstance(note, (int, float)):
            raise TypeError("La note doit être un nombre.")

        if not 0 <= note <= 20:
            raise ValueError("La note doit être comprise entre 0 et 20.")

        # Création des attributs
        self.nom = nom.strip()
        self.note = float(note)

    @property
    def admis(self):
        return self.note >= 10
