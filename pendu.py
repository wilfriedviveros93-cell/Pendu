#!/usr/bin/env python3
"""Jeu du pendu en français, à jouer dans le terminal."""

import random

MOTS = [
    "maison", "jardin", "voiture", "fromage", "chocolat", "montagne",
    "riviere", "soleil", "papillon", "elephant", "girafe", "ordinateur",
    "bibliotheque", "parapluie", "chateau", "bateau", "avion", "musique",
    "guitare", "baguette", "croissant", "fenetre", "escalier", "lumiere",
    "tortue", "dragon", "pirate", "tresor", "citrouille", "hibou",
    "crayon", "cahier",
]

ERREURS_MAX = 6

DESSINS = [
    """
  +---+
  |   |
      |
      |
      |
      |
=========""",
    """
  +---+
  |   |
  O   |
      |
      |
      |
=========""",
    """
  +---+
  |   |
  O   |
  |   |
      |
      |
=========""",
    """
  +---+
  |   |
  O   |
 /|   |
      |
      |
=========""",
    """
  +---+
  |   |
  O   |
 /|\\  |
      |
      |
=========""",
    """
  +---+
  |   |
  O   |
 /|\\  |
 /    |
      |
=========""",
    """
  +---+
  |   |
  O   |
 /|\\  |
 / \\  |
      |
=========""",
]


def afficher_etat(mot, trouvees, proposees, erreurs):
    print(DESSINS[erreurs])
    print()
    print("Mot : " + " ".join(l if l in trouvees else "_" for l in mot))
    print(f"Erreurs : {erreurs}/{ERREURS_MAX}")
    lettres = ", ".join(sorted(proposees)) if proposees else "aucune"
    print(f"Lettres déjà proposées : {lettres}")
    print()


def demander_lettre(proposees):
    while True:
        saisie = input("Propose une lettre : ").strip().lower()
        if len(saisie) != 1 or not ("a" <= saisie <= "z"):
            print("Merci de taper une seule lettre, sans accent (a à z).")
        elif saisie in proposees:
            print(f"Tu as déjà proposé la lettre « {saisie} ».")
        else:
            return saisie


def jouer_partie():
    mot = random.choice(MOTS)
    trouvees = set()
    proposees = set()
    erreurs = 0

    while True:
        afficher_etat(mot, trouvees, proposees, erreurs)
        lettre = demander_lettre(proposees)
        proposees.add(lettre)

        if lettre in mot:
            trouvees.add(lettre)
            print(f"Bien vu, la lettre « {lettre} » est dans le mot !")
        else:
            erreurs += 1
            print(f"Raté, pas de « {lettre} » dans le mot.")

        if set(mot) <= trouvees:
            afficher_etat(mot, trouvees, proposees, erreurs)
            print(f"Bravo, tu as gagné ! Le mot était bien « {mot.upper()} ».")
            return
        if erreurs >= ERREURS_MAX:
            afficher_etat(mot, trouvees, proposees, erreurs)
            print(f"Perdu ! Le mot était « {mot.upper()} ».")
            return


def main():
    print("=== Bienvenue dans le jeu du pendu ! ===")
    try:
        while True:
            jouer_partie()
            reponse = input("\nVeux-tu rejouer ? (o/n) : ").strip().lower()
            if reponse not in ("o", "oui"):
                print("Merci d'avoir joué, à bientôt !")
                break
            print()
    except (KeyboardInterrupt, EOFError):
        print("\nPartie interrompue. À bientôt !")


if __name__ == "__main__":
    main()
