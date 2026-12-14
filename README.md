# PyxelPush - Akatsuki

## Composition du groupe
* Aydin Emreh
* Nomane Maoulida
* Thomas Tasset Maccarone

## Description du projet
PyxelPush est un jeu de Sokoban codé en Python avec la librairie Pyxel. Le but est simple : on dirige un personnage qui doit pousser toutes les caisses sur les cibles avec le moins de coups possibles. Le jeu contient 3 niveaux qui s'enchainent du plus facile au plus dur.

## Mode d'emploi pour installer et lancer le jeu
1. Il faut avoir Python et la librairie Pyxel installés sur l'ordinateur. Si Pyxel n'est pas installé, il faut taper cette commande dans le terminal :
```bash
pip install pyxel
```
2. Vérifier que le fichier Python (`sokoban.py`) et les 3 fichiers des niveaux (`niveau1.txt`, `niveau2.txt`, `niveau3.txt`) sont bien dans le même dossier.
3. Lancer le jeu avec la commande :
```bash
python sokoban.py
```

## Les commandes
* **Flèches directionnelles (haut, bas, gauche, droite)** : se déplacer d'une case et pousser une caisse si la case derrière est libre.
* **R** : recommencer le niveau en cours (les coups de ce niveau repartent à 0).
* **Échap** : quitter le jeu.
* **Espace, Entrée ou une flèche** : passer directement l'écran "Niveau réussi" pour aller au niveau suivant.

## Les symboles et les couleurs du jeu
Les niveaux sont lus depuis des fichiers `.txt` avec ces symboles :
* `#` : Mur (carré noir avec contour rouge)
* ` ` (espace) : Sol libre (fond noir)
* `.` : Cible (cercle blanc)
* `$` : Caisse (carré jaune)
* `*` : Caisse posée sur une cible (carré orange)
* `@` : Joueur (cercle violet avec contour blanc)
* `+` : Joueur posé sur une cible

## Représentation interne choisie pour les niveaux
Pour représenter les niveaux en mémoire dans la classe `Sokoban`, on a séparé ce qui ne bouge pas de ce qui bouge :
* **`self.grille_statique`** : c'est une liste de listes (un tableau 2D) qui garde uniquement le décor fixe (les murs `#`, le sol et les cibles `.`).
* **`self.cibles` et `self.caisses`** : ce sont deux ensembles (`set`) qui rangent les coordonnées `(x, y)` de toutes les cibles et de toutes les caisses.
* **`self.joueur`** : c'est une paire de coordonnées `(x, y)` pour la position du personnage.

**Pourquoi ce choix ?**
Séparer les caisses des cibles évite d'effacer une cible quand une caisse passe dessus. En plus, pour savoir si on a gagné le niveau, il suffit juste de vérifier si `self.caisses == self.cibles` (si toutes les caisses sont sur les cibles).
