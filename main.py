import pyxel

TILE_SIZE = 16
LARGEUR_GRILLE = 10
HAUTEUR_GRILLE = 8
HAUTEUR_HUD = 27

COULEUR_FOND = 0
COULEUR_MUR = 0
COULEUR_BORD_MUR = 8
COULEUR_SOL = 0
COULEUR_CIBLE = 7
COULEUR_CAISSE = 10
COULEUR_CAISSE_OK = 9
COULEUR_JOUEUR = 2
COULEUR_TEXTE = 7

ETAT_JEU = 0
ETAT_TRANSITION = 1
ETAT_FIN = 2

class Sokoban:
    def __init__(self):
        largeur_fenetre = LARGEUR_GRILLE * TILE_SIZE
        hauteur_fenetre = HAUTEUR_GRILLE * TILE_SIZE + HAUTEUR_HUD
        pyxel.init(largeur_fenetre, hauteur_fenetre, title="PyxelPush - Akatsuki", fps=30)
        self.fichiers_niveaux = ["niveau1.txt", "niveau2.txt", "niveau3.txt"]
        self.niveau_actuel = 0
        self.etat = ETAT_JEU
        self.timer_transition = 0
        self.coups = 0
        self.coups_totaux = 0
        self.grille_statique = []
        self.cibles = set()
        self.caisses = set()
        self.joueur = (0, 0)
        self.charger_niveau(self.fichiers_niveaux[self.niveau_actuel])
        pyxel.run(self.update, self.draw)

    def charger_niveau(self, chemin):
        self.coups = 0
        self.grille_statique = []
        self.cibles = set()
        self.caisses = set()
        self.joueur = (0, 0)
        with open(chemin, "r", encoding="utf-8") as fichier:
            lignes = fichier.read().splitlines()
        for y, ligne in enumerate(lignes):
            ligne_statique = []
            for x, caractere in enumerate(ligne):
                if caractere == "#":
                    ligne_statique.append("#")
                elif caractere == ".":
                    ligne_statique.append(".")
                    self.cibles.add((x, y))
                elif caractere == "$":
                    ligne_statique.append(" ")
                    self.caisses.add((x, y))
                elif caractere == "*":
                    ligne_statique.append(".")
                    self.cibles.add((x, y))
                    self.caisses.add((x, y))
                elif caractere == "@":
                    ligne_statique.append(" ")
                    self.joueur = (x, y)
                elif caractere == "+":
                    ligne_statique.append(".")
                    self.cibles.add((x, y))
                    self.joueur = (x, y)
                else:
                    ligne_statique.append(" ")
            self.grille_statique.append(ligne_statique)

    def deplacer(self, dx, dy):
        nx, ny = self.joueur[0] + dx, self.joueur[1] + dy
        if self.grille_statique[ny][nx] == "#":
            return
        if (nx, ny) in self.caisses:
            nnx, nny = nx + dx, ny + dy
            if self.grille_statique[nny][nnx] == "#" or (nnx, nny) in self.caisses:
                return
            self.caisses.remove((nx, ny))
            self.caisses.add((nnx, nny))
        self.joueur = (nx, ny)
        self.coups += 1
        self.coups_totaux += 1
        if self.caisses == self.cibles:
            if self.niveau_actuel + 1 < len(self.fichiers_niveaux):
                self.etat = ETAT_TRANSITION
                self.timer_transition = 60
            else:
                self.etat = ETAT_FIN

    def passer_niveau_suivant(self):
        self.niveau_actuel += 1
        self.charger_niveau(self.fichiers_niveaux[self.niveau_actuel])
        self.etat = ETAT_JEU

    def update(self):
        if pyxel.btnp(pyxel.KEY_ESCAPE):
            pyxel.quit()
        if self.etat == ETAT_JEU:
            if pyxel.btnp(pyxel.KEY_R):
                self.coups_totaux -= self.coups
                self.charger_niveau(self.fichiers_niveaux[self.niveau_actuel])
            if pyxel.btnp(pyxel.KEY_UP):
                self.deplacer(0, -1)
            elif pyxel.btnp(pyxel.KEY_DOWN):
                self.deplacer(0, 1)
            elif pyxel.btnp(pyxel.KEY_LEFT):
                self.deplacer(-1, 0)
            elif pyxel.btnp(pyxel.KEY_RIGHT):
                self.deplacer(1, 0)
        elif self.etat == ETAT_TRANSITION:
            self.timer_transition -= 1
            touche_pressee = (
                pyxel.btnp(pyxel.KEY_SPACE)
                or pyxel.btnp(pyxel.KEY_RETURN)
                or pyxel.btnp(pyxel.KEY_UP)
                or pyxel.btnp(pyxel.KEY_DOWN)
                or pyxel.btnp(pyxel.KEY_LEFT)
                or pyxel.btnp(pyxel.KEY_RIGHT)
            )
            if self.timer_transition <= 0 or touche_pressee:
                self.passer_niveau_suivant()
        elif self.etat == ETAT_FIN:
            if pyxel.btnp(pyxel.KEY_R):
                self.niveau_actuel = 0
                self.coups_totaux = 0
                self.charger_niveau(self.fichiers_niveaux[0])
                self.etat = ETAT_JEU

    def draw_grille(self):
        for y, ligne in enumerate(self.grille_statique):
            for x, case in enumerate(ligne):
                px, py = x * TILE_SIZE, y * TILE_SIZE
                if case == "#":
                    pyxel.rect(px, py, TILE_SIZE, TILE_SIZE, COULEUR_MUR)
                    pyxel.rectb(px, py, TILE_SIZE, TILE_SIZE, COULEUR_BORD_MUR)
                else:
                    pyxel.rect(px, py, TILE_SIZE, TILE_SIZE, COULEUR_SOL)
                    if case == ".":
                        centre_x = px + TILE_SIZE // 2
                        centre_y = py + TILE_SIZE // 2
                        pyxel.circ(centre_x, centre_y, 4, COULEUR_CIBLE)
                        pyxel.circ(centre_x, centre_y, 2, COULEUR_TEXTE)
        for cx, cy in self.caisses:
            px, py = cx * TILE_SIZE, cy * TILE_SIZE
            if (cx, cy) in self.cibles:
                pyxel.rect(px + 2, py + 2, TILE_SIZE - 4, TILE_SIZE - 4, COULEUR_CAISSE_OK)
                pyxel.rectb(px + 2, py + 2, TILE_SIZE - 4, TILE_SIZE - 4, COULEUR_CIBLE)
            else:
                pyxel.rect(px + 2, py + 2, TILE_SIZE - 4, TILE_SIZE - 4, COULEUR_CAISSE)
                pyxel.rectb(px + 2, py + 2, TILE_SIZE - 4, TILE_SIZE - 4, COULEUR_TEXTE)
        jx, jy = self.joueur
        centre_x = jx * TILE_SIZE + TILE_SIZE // 2
        centre_y = jy * TILE_SIZE + TILE_SIZE // 2
        pyxel.circ(centre_x, centre_y, 5, COULEUR_JOUEUR)
        pyxel.circb(centre_x, centre_y, 5, COULEUR_CIBLE)

    def draw_hud(self):
        y_hud = HAUTEUR_GRILLE * TILE_SIZE
        pyxel.rect(0, y_hud, LARGEUR_GRILLE * TILE_SIZE, HAUTEUR_HUD, COULEUR_FOND)
        pyxel.line(0, y_hud, LARGEUR_GRILLE * TILE_SIZE, y_hud, COULEUR_CIBLE)
        info_niveau = f"Niv:{self.niveau_actuel + 1}/{len(self.fichiers_niveaux)}"
        info_coups = f"Coups:{self.coups}"
        pyxel.text(4, y_hud + 4, f"{info_niveau}  {info_coups}", COULEUR_TEXTE)
        pyxel.text(4, y_hud + 16, "Fleches:Bouger R:Reset", COULEUR_CIBLE)

    def draw(self):
        pyxel.cls(COULEUR_FOND)
        if self.etat == ETAT_JEU:
            self.draw_grille()
            self.draw_hud()
        elif self.etat == ETAT_TRANSITION:
            self.draw_grille()
            self.draw_hud()
            pyxel.rect(16, 48, 128, 32, COULEUR_FOND)
            pyxel.rectb(16, 48, 128, 32, COULEUR_CIBLE)
            pyxel.text(38, 56, "NIVEAU REUSSI !", COULEUR_TEXTE)
            pyxel.text(28, 68, "Suite automatique...", COULEUR_CIBLE)
        elif self.etat == ETAT_FIN:
            pyxel.text(32, 40, "FELICITATIONS !", COULEUR_CIBLE)
            pyxel.text(22, 60, "Tous les niveaux finis", COULEUR_TEXTE)
            pyxel.text(34, 80, f"Total coups : {self.coups_totaux}", COULEUR_TEXTE)
            pyxel.text(22, 110, "R: Rejouer  ESC: Quitter", COULEUR_CIBLE)

Sokoban()
