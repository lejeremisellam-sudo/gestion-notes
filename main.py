"""Gestionnaire de notes : programme principal (menu en ligne de commande)."""

import notes

FICHIER = "classe.json"

MENU = """
===== Gestionnaire de notes =====
1. Ajouter un étudiant
2. Supprimer un étudiant
3. Ajouter une note
4. Afficher les étudiants et leurs moyennes
5. Statistiques de la classe
6. Sauvegarder
0. Quitter
"""


def demander_note():
    """Demande une note à l'utilisateur jusqu'à obtenir un nombre valide."""
    while True:
        saisie = input("Note (sur 20) : ").replace(",", ".")
        try:
            return float(saisie)
        except ValueError:
            print("Veuillez entrer un nombre (ex : 14.5).")


def afficher_classe(classe):
    if not classe:
        print("Aucun étudiant pour l'instant.")
        return
    for nom, liste in sorted(classe.items()):
        moy = notes.moyenne(liste)
        texte_moy = f"{moy}/20" if moy is not None else "pas de note"
        print(f"- {nom} : {liste} -> moyenne {texte_moy}")


def afficher_statistiques(classe):
    moy = notes.moyenne_classe(classe)
    if moy is None:
        print("Pas encore de notes.")
        return
    nom, meilleure = notes.meilleur_etudiant(classe)
    print(f"Moyenne de la classe : {moy}/20")
    print(f"Meilleur étudiant : {nom} ({meilleure}/20)")
    print("Classement :")
    for rang, (n, m) in enumerate(notes.classement(classe), start=1):
        print(f"  {rang}. {n} - {m}/20")


def main():
    classe = notes.charger(FICHIER)
    print(f"{len(classe)} étudiant(s) chargé(s).")
    while True:
        print(MENU)
        choix = input("Votre choix : ").strip()
        try:
            if choix == "1":
                nom = input("Nom de l'étudiant : ")
                if notes.ajouter_etudiant(classe, nom):
                    print("Étudiant ajouté.")
                else:
                    print("Cet étudiant existe déjà.")
            elif choix == "2":
                nom = input("Nom de l'étudiant : ").strip()
                print("Étudiant supprimé." if notes.supprimer_etudiant(classe, nom)
                      else "Étudiant introuvable.")
            elif choix == "3":
                nom = input("Nom de l'étudiant : ").strip()
                notes.ajouter_note(classe, nom, demander_note())
                print("Note ajoutée.")
            elif choix == "4":
                afficher_classe(classe)
            elif choix == "5":
                afficher_statistiques(classe)
            elif choix == "6":
                notes.sauvegarder(classe, FICHIER)
                print(f"Classe enregistrée dans {FICHIER}.")
            elif choix == "0":
                notes.sauvegarder(classe, FICHIER)
                print("Données enregistrées. Au revoir !")
                break
            else:
                print("Choix invalide.")
        except (KeyError, ValueError) as erreur:
            print(f"Erreur : {erreur.args[0]}")


if __name__ == "__main__":
    main()
