#!/usr/bin/env python3

def resoudre_carte_mere(grille_texte):
    # Conversion du texte en matrice 2D
    grille = [list(ligne.strip()) for ligne in grille_texte.strip().splitlines()]
    lignes = len(grille)
    cols = len(grille[0])

    # Définition des directions : (delta_ligne, delta_colonne)
    HAUT, BAS, GAUCHE, DROITE = (-1, 0), (1, 0), (0, -1), (0, 1)

    # Connexions associées à chaque type de piste
    connexions = {
        '|': {HAUT, BAS},
        '-': {GAUCHE, DROITE},
        'F': {BAS, DROITE},
        '7': {BAS, GAUCHE},
        'L': {HAUT, DROITE},
        'J': {HAUT, GAUCHE},
    }

    # Temps d'impression de base
    temps_base = {'|': 2, '-': 3, 'F': 5, '7': 7, 'L': 11, 'J': 13}

    # Boucle de déduction par propagation de contraintes
    changement = True
    while changement:
        changement = False
        for r in range(lignes):
            for c in range(cols):
                if grille[r][c] != '.':
                    continue

                doit_connecter = set()
                ne_peut_pas_connecter = set()

                # Vérification des 4 cases voisines
                voisins = [
                    (HAUT, r - 1, c, BAS),
                    (BAS, r + 1, c, HAUT),
                    (GAUCHE, r, c - 1, DROITE),
                    (DROITE, r, c + 1, GAUCHE),
                ]

                for direction, vr, vc, dir_opposee in voisins:
                    # Hors de la grille ou obstruction '#' -> connexion impossible
                    if (
                        not (0 <= vr < lignes and 0 <= vc < cols)
                        or grille[vr][vc] == '#'
                    ):
                        ne_peut_pas_connecter.add(direction)
                    else:
                        voisin = grille[vr][vc]
                        if voisin in connexions:
                            # Si le voisin pointe vers nous, on doit s'y connecter
                            if dir_opposee in connexions[voisin]:
                                doit_connecter.add(direction)
                            # Sinon, il nous bloque le passage
                            else:
                                ne_peut_pas_connecter.add(direction)

                # Recherche des formes compatibles avec ces contraintes
                formes_possibles = []
                for forme, dirs in connexions.items():
                    if doit_connecter.issubset(
                        dirs
                    ) and ne_peut_pas_connecter.isdisjoint(dirs):
                        formes_possibles.append(forme)

                # Si une seule forme est possible, on la valide !
                if len(formes_possibles) == 1:
                    grille[r][c] = formes_possibles[0]
                    changement = True

    # Calcul du temps d'impression total
    temps_total = 0
    for r in range(lignes):
        for c in range(cols):
            tuile = grille[r][c]
            if tuile in temps_base:
                facteur_position = 1 + r + (1000 * c)
                temps_total += temps_base[tuile] * facteur_position

    return temps_total, grille


# --- Test avec le grand exemple de l'énoncé ---
if __name__ == '__main__':
    exemple = """
    ..........
    .|.F..|...
    ..|....-..
    ...L.F-..J
    L...#...-.
    .....-...|
    ..7#L..|..
    |.........
    ..||..-.-.
    ..........
    """

    exemple = """
    ....
......<<
F...F.
L..7..
......
...#..

    resultat, grille_finale = resoudre_carte_mere(exemple)
    print(f"Temps total d'impression : {resultat} microsecondes")

