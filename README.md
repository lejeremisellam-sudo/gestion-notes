# Gestionnaire de notes

Petit programme Python en ligne de commande pour gérer les étudiants d'une classe et leurs notes.

## Contexte

Projet réalisé dans le cadre du TP guidé GitHub du cours **Culture Numérique 3** (EPF).
L'objectif du TP est d'utiliser Git et GitHub pour sauvegarder, organiser et suivre l'évolution
d'un projet informatique tout au long de son développement. Chaque étape du développement
a fait l'objet d'un ou plusieurs commits.

## Objectifs

- Gérer une liste d'étudiants et leurs notes sur 20.
- Calculer automatiquement les moyennes et des statistiques sur la classe.
- Conserver les données entre deux utilisations du programme.
- Pratiquer le workflow Git : `git add`, `git commit`, `git push`, messages de commit explicites,
  petits commits réguliers.

## Fonctionnalités réalisées

- Ajout et suppression d'étudiants.
- Ajout de notes (vérification que la note est comprise entre 0 et 20).
- Affichage des étudiants avec leurs notes et leur moyenne.
- Statistiques : moyenne de la classe, meilleur étudiant, classement.
- Sauvegarde et chargement automatique des données dans un fichier `classe.json`.
- Gestion des erreurs de saisie (texte au lieu d'un nombre, étudiant inconnu, note hors limites).
- Tests unitaires du module `notes`.

## Technologies utilisées

- **Python 3** (aucune bibliothèque externe : `json`, `os`, `unittest`)
- **Git** pour la gestion de versions
- **GitHub** pour l'hébergement du dépôt

## Structure du projet

```
gestion-notes/
├── main.py         # programme principal (menu)
├── notes.py        # fonctions de gestion des étudiants et des notes
├── test_notes.py   # tests unitaires
└── README.md
```

## Utilisation

```bash
python main.py
```

Lancer les tests :

```bash
python -m unittest -v
```
