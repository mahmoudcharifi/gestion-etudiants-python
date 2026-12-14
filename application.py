
from etudiant import Etudiant
from depot_sqlite import DepotSQLite


# Initialisation de la base de données
depot = DepotSQLite("data/etudiants.db")


def afficher_menu():
    print("\n===== GESTION DES ETUDIANTS =====")
    print("1. Ajouter un étudiant")
    print("2. Afficher tous les étudiants")
    print("3. Rechercher un étudiant")
    print("4. Modifier la note d'un étudiant")
    print("5. Supprimer un étudiant")
    print("6. Afficher le bilan")
    print("0. Quitter")


def ajouter_etudiant():
    try:
        nom = input("Nom de l'étudiant : ")
        note = float(input("Note de l'étudiant : "))

        etudiant = Etudiant(nom, note)
        identifiant = depot.ajouter(etudiant)

        print(f"Étudiant ajouté avec succès. ID : {identifiant}")

    except (ValueError, TypeError) as erreur:
        print("Erreur :", erreur)


def afficher_etudiants():
    etudiants = depot.lister()

    if not etudiants:
        print("Aucun étudiant enregistré.")
        return

    for etudiant in etudiants:
        statut = "Admis" if etudiant["note"] >= 10 else "Non admis"

        print(
            f"ID : {etudiant['id']} | "
            f"Nom : {etudiant['nom']} | "
            f"Note : {etudiant['note']}/20 | "
            f"Statut : {statut}"
        )


def rechercher_etudiant():
    try:
        identifiant = int(input("ID de l'étudiant : "))
        etudiant = depot.chercher(identifiant)

        if etudiant is None:
            print("Étudiant introuvable.")
        else:
            print(etudiant)

    except ValueError:
        print("ID invalide.")


def modifier_etudiant():
    try:
        identifiant = int(input("ID de l'étudiant : "))
        note = float(input("Nouvelle note : "))

        resultat = depot.modifier_note(identifiant, note)

        if resultat:
            print("Note modifiée avec succès.")
        else:
            print("Étudiant introuvable.")

    except (ValueError, TypeError) as erreur:
        print("Erreur :", erreur)


def supprimer_etudiant():
    try:
        identifiant = int(input("ID de l'étudiant à supprimer : "))

        resultat = depot.supprimer(identifiant)

        if resultat:
            print("Étudiant supprimé avec succès.")
        else:
            print("Étudiant introuvable.")

    except ValueError:
        print("ID invalide.")


def afficher_bilan():
    bilan = depot.bilan()

    print("\n===== BILAN =====")
    print("Nombre d'étudiants :", bilan["total"])
    print("Moyenne générale :", round(bilan["moyenne"], 2))
    print("Nombre d'admis :", bilan["admis"])


def main():
    while True:
        afficher_menu()

        choix = input("Votre choix : ")

        if choix == "1":
            ajouter_etudiant()
        elif choix == "2":
            afficher_etudiants()
        elif choix == "3":
            rechercher_etudiant()
        elif choix == "4":
            modifier_etudiant()
        elif choix == "5":
            supprimer_etudiant()
        elif choix == "6":
            afficher_bilan()
        elif choix == "0":
            print("Au revoir !")
            break
        else:
            print("Choix invalide.")


if __name__ == "__main__":
    main()
