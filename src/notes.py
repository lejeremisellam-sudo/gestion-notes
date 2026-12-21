"""Fonctions de gestion des étudiants et de leurs notes."""

import json
import os


def ajouter_etudiant(classe, nom):
    """Ajoute un étudiant (sans note) à la classe. Renvoie False s'il existe déjà."""
    nom = nom.strip()
    if not nom:
        raise ValueError("Le nom ne peut pas être vide.")
    if nom in classe:
        return False
    classe[nom] = []
    return True


def supprimer_etudiant(classe, nom):
    """Supprime un étudiant. Renvoie False s'il n'existe pas."""
    if nom not in classe:
        return False
    del classe[nom]
    return True


def ajouter_note(classe, nom, note):
    """Ajoute une note sur 20 à un étudiant existant."""
    if nom not in classe:
        raise KeyError(f"L'étudiant « {nom} » n'existe pas.")
    if not 0 <= note <= 20:
        raise ValueError("La note doit être comprise entre 0 et 20.")
    classe[nom].append(note)


def moyenne(notes):
    """Moyenne d'une liste de notes (None si la liste est vide)."""
    if not notes:
        return None
    return round(sum(notes) / len(notes), 2)


def moyenne_classe(classe):
    """Moyenne des moyennes des étudiants qui ont au moins une note."""
    moyennes = [moyenne(n) for n in classe.values() if n]
    return moyenne(moyennes)


def meilleur_etudiant(classe):
    """Renvoie (nom, moyenne) de l'étudiant ayant la meilleure moyenne."""
    notes_valides = {nom: moyenne(n) for nom, n in classe.items() if n}
    if not notes_valides:
        return None
    nom = max(notes_valides, key=notes_valides.get)
    return nom, notes_valides[nom]


def classement(classe):
    """Liste des (nom, moyenne) triée de la meilleure à la moins bonne moyenne."""
    resultats = [(nom, moyenne(n)) for nom, n in classe.items() if n]
    return sorted(resultats, key=lambda r: r[1], reverse=True)


def sauvegarder(classe, chemin):
    """Enregistre la classe dans un fichier JSON."""
    with open(chemin, "w", encoding="utf-8") as f:
        json.dump(classe, f, ensure_ascii=False, indent=2)


def charger(chemin):
    """Charge la classe depuis un fichier JSON (classe vide si le fichier n'existe pas)."""
    if not os.path.exists(chemin):
        return {}
    with open(chemin, encoding="utf-8") as f:
        return json.load(f)
