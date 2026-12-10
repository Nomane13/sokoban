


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