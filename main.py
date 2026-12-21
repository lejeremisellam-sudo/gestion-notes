"""Gestionnaire de notes : programme principal (menu en ligne de commande)."""

MENU = """
===== Gestionnaire de notes =====
0. Quitter
"""


def main():
    while True:
        print(MENU)
        choix = input("Votre choix : ").strip()
        if choix == "0":
            print("Au revoir !")
            break
        else:
            print("Choix invalide.")


if __name__ == "__main__":
    main()
