"""Fonctions de gestion des étudiants et de leurs notes."""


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
