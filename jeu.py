
#pathlib sert ici à trouver niveau1.txt dans le même dossier que jeu.py, même si tu lances le programme depuis un autre dossier.
from pathlib import Path

MUR = "#"
CIBLE = "."
CAISSE = "$"
CAISSE_SUR_CIBLE = "*"
JOUEUR = "@"
JOUEUR_SUR_CIBLE = "+"


def charger_niveau(chemin):
    with open(chemin, "r", encoding="utf-8") as fichier:
        lignes = [ligne.strip() for ligne in fichier if ligne.strip()]
    return lignes


def trouver_elements(niveau):
    joueur = None
    caisses = set()
    cibles = set()

    for y, ligne in enumerate(niveau):
        for x, case in enumerate(ligne):
            if case in (JOUEUR, JOUEUR_SUR_CIBLE):
                joueur = (x, y)
            if case in (CAISSE, CAISSE_SUR_CIBLE):
                caisses.add((x, y))
            if case in (CIBLE, CAISSE_SUR_CIBLE, JOUEUR_SUR_CIBLE):
                cibles.add((x, y))

    if joueur is None:
        raise ValueError("Le niveau ne contient pas de joueur (@ ou +).")

    return joueur, caisses, cibles


def est_un_mur(niveau, x, y):
    # Une position hors de la carte est considérée comme un mur.
    if y < 0 or y >= len(niveau):
        return True
    if x < 0 or x >= len(niveau[y]):
        return True
    return niveau[y][x] == MUR


def deplacer_joueur(niveau, joueur, caisses, dx, dy):
    x, y = joueur
    prochaine_case = (x + dx, y + dy)
    nx, ny = prochaine_case

    if est_un_mur(niveau, nx, ny):
        return joueur, caisses, False

    nouvelles_caisses = set(caisses)

    if prochaine_case in caisses:
        case_derriere = (nx + dx, ny + dy)
        bx, by = case_derriere

        if est_un_mur(niveau, bx, by) or case_derriere in caisses:
            return joueur, caisses, False

        nouvelles_caisses.remove(prochaine_case)
        nouvelles_caisses.add(case_derriere)

    return prochaine_case, nouvelles_caisses, True


# Charge le fichier placé dans le même dossier que jeu.py
chemin_niveau = Path(__file__).with_name("niveau1.txt")
niveau = charger_niveau(chemin_niveau)

joueur, caisses, cibles = trouver_elements(niveau)

# Exemple : tenter un déplacement vers le haut
joueur, caisses, reussi = deplacer_joueur(
    niveau, joueur, caisses, 0, -1
)

print("Déplacement réussi :", reussi)
print("Position du joueur :", joueur)
print("Position des caisses :", caisses)


















"""


murs="#"
cible="."
caisse="$"
caisse_sur_cible="*"
joueur="@"
joueur_sur_cible="+"


def charger_niveau(chemin):
    with open(chemin, "r", encoding="utf-8") as fichier:
        lignes = [ligne.strip() for ligne in fichier if ligne.strip()]
    return lignes

niveau = charger_niveau("niveau1.txt")
print("\n".join(niveau))


def deplacer_joueur(niveau, joueur, caisses, dx, dy):
    # joueur : position (x, y)
    # caisses : ensemble de positions, par exemple {(3, 2), (5, 4)}
    # dx, dy : direction du déplacement

    x, y = joueur
    prochaine_case = (x + dx, y + dy)

    # La grille contient "#" pour les murs.
    if niveau[prochaine_case[1]][prochaine_case[0]] == "#":
        return joueur, caisses, False

    nouvelles_caisses = set(caisses)

    # Si une caisse bloque le passage, essayer de la pousser.
    if prochaine_case in caisses:
        case_derriere = (prochaine_case[0] + dx, prochaine_case[1] + dy)

        if niveau[case_derriere[1]][case_derriere[0]] == "#" or case_derriere in caisses:
            return joueur, caisses, False

        nouvelles_caisses.remove(prochaine_case)
        nouvelles_caisses.add(case_derriere)

    # Le déplacement a réussi.
    return prochaine_case, nouvelles_caisses, True


(0, -1)  # haut
(0, 1)   # bas
(-1, 0)  # gauche
(1, 0)   # droite
"""