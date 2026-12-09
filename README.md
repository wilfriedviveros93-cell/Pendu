# Jeu du pendu

Un jeu du pendu en français, en deux versions :

- `pendu.py` : la version terminal ;
- `main.py` : la version graphique (Kivy), qui donne l'application Android (APK) et se lance aussi sur PC.

La liste des mots et les dessins sont dans `pendu.py` et servent aux deux versions.

L'ordinateur choisit un mot au hasard. À toi de le deviner en proposant une lettre à la fois, avant que le pendu soit complet (6 erreurs maximum).

## Prérequis

- Python 3.6 ou plus récent (aucune bibliothèque supplémentaire n'est nécessaire)

Pour vérifier si Python est installé, tape dans un terminal :

```bash
python3 --version
```

Sous Windows, la commande est souvent `python` ou `py` au lieu de `python3`.

## Lancer le jeu

1. Ouvre un terminal dans le dossier qui contient `pendu.py`.
2. Lance :

```bash
python3 pendu.py
```

(sous Windows : `python pendu.py` ou `py pendu.py`)

Si tu as récupéré le projet depuis GitHub :

```bash
git clone https://github.com/<ton-compte>/<ton-depot>.git
cd <ton-depot>
python3 pendu.py
```

## Comment jouer

- Le mot à trouver s'affiche sous forme de tirets : `_ _ _ _ _`.
- Tape une lettre (sans accent) puis appuie sur Entrée.
- Une bonne lettre apparaît à toutes ses places dans le mot.
- Une mauvaise lettre ajoute un morceau au dessin du pendu.
- Les lettres déjà proposées sont affichées pour éviter les doublons.
- Tu gagnes si tu trouves le mot avant 6 erreurs, sinon tu perds et le mot est révélé.
- À la fin de chaque partie, tape `o` pour rejouer ou `n` pour quitter.
- `Ctrl+C` permet de quitter à tout moment.

## Ajouter des mots

La liste des mots se trouve au début de `pendu.py`, dans la variable `MOTS`. Ajoute tes mots en minuscules et sans accents. Ils apparaîtront dans les deux versions.

## Version graphique sur PC

```bash
pip install kivy
python3 main.py
```

Touche les lettres du clavier affiché à l'écran : vert si la lettre est dans le mot, rouge sinon. Le bouton « Rejouer » apparaît à la fin de la partie.

## Obtenir l'APK Android avec GitHub

L'APK est fabriqué automatiquement par GitHub Actions (fichier `.github/workflows/build-apk.yml`), grâce à Buildozer. Rien à installer sur ton ordinateur.

1. Crée un dépôt sur GitHub et envoie-y tous les fichiers du projet, y compris le dossier caché `.github` (sur la branche `main`).
2. Chaque envoi sur `main` lance la construction. Tu peux aussi la lancer à la main : onglet **Actions** → **Construire l'APK** → **Run workflow**.
3. Attends la fin (la première fois, compte 20 à 40 minutes ; les suivantes sont plus rapides grâce au cache).
4. Ouvre l'exécution terminée (coche verte) et télécharge **pendu-apk** en bas de la page, dans la section *Artifacts*. C'est un `.zip` qui contient l'APK.
5. Copie l'APK sur ton téléphone et ouvre-le. Android demandera d'autoriser l'installation d'applications de sources inconnues.

Il s'agit d'un APK de test (« debug »), parfait pour l'installer sur ton téléphone, mais pas pour le Play Store, qui demande un APK signé.

En cas d'échec, ouvre l'étape « Construire l'APK » dans l'onglet Actions : les dernières lignes du journal indiquent l'erreur.
