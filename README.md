
# Gestion des étudiants

## Description
Application de gestion des étudiants développée en Python avec SQLite.

Ce projet permet de gérer les informations des étudiants,
leurs notes et leurs résultats.

## Technologies utilisées
- Python 3
- SQLite
- Bibliothèque sqlite3
- Unittest pour les tests automatiques
- Git et GitHub

## Architecture du projet

```text
gestion-etudiants/
│
├── etudiant.py
├── depot_sqlite.py
├── application.py
│
├── data/
│   └── etudiants.db
│
├── tests/
│   ├── test_etudiant.py
│   └── test_depot_sqlite.py
│
├── .gitignore
└── README.md
```

## Fonctionnalités

- Ajouter un étudiant.
- Afficher la liste des étudiants.
- Rechercher un étudiant par identifiant.
- Modifier la note d'un étudiant.
- Supprimer un étudiant.
- Afficher le bilan général :
  - Nombre total d'étudiants.
  - Moyenne générale.
  - Nombre d'étudiants admis.

## Règles de gestion

- Le nom est obligatoire.
- La note doit être comprise entre 0 et 20.
- Un étudiant est admis si sa note est supérieure ou égale à 10.

## Installation

Cloner le projet :

```bash
git clone https://github.com/mahmoudcharifi/gestion-etudiants-python.git
```

Accéder au dossier :

```bash
cd gestion-etudiants-python
```

Créer l'environnement virtuel :

```bash
python3 -m venv .venv
```

Activer l'environnement sur macOS :

```bash
source .venv/bin/activate
```

## Exécution

```bash
python application.py
```

## Tests

```bash
python -m unittest discover -s tests -v
```

## Auteur

Mahmoud Charifi
