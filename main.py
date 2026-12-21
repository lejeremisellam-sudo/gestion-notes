"""Gestionnaire de notes : programme principal (menu en ligne de commande)."""

import notes

MENU = """
===== Gestionnaire de notes =====
1. Ajouter un étudiant
2. Supprimer un étudiant
3. Ajouter une note
4. Afficher les étudiants
0. Quitter
"""


def afficher_classe(classe):
    if not classe:
        print("Aucun étudiant pour l'instant.")
        return
    for nom, liste in sorted(classe.items()):
        print(f"- {nom} : {liste}")


def main():
    classe = {}
    while True:
        print(MENU)
        choix = input("Votre choix : ").strip()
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
            note = float(input("Note (sur 20) : "))
            notes.ajouter_note(classe, nom, note)
            print("Note ajoutée.")
        elif choix == "4":
            afficher_classe(classe)
        elif choix == "0":
            print("Au revoir !")
            break
        else:
            print("Choix invalide.")


if __name__ == "__main__":
    main()
