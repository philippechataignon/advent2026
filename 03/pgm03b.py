#!/usr/bin/env python3

import re

def lire_grille(fichier):
    """Lit la grille depuis un fichier texte."""
    grille = []
    with open(fichier, 'r') as f:
        for ligne in f:
            ligne = ligne.strip()
            if ligne:
                grille.append(list(ligne))
    return grille

def trouver_carres(grille):
    """
    Trouve tous les carrés (rotations incluses) dont les 4 sommets sont '#'.
    Retourne une liste de tuples (sommets, cote_carré).
    """
    lignes = len(grille)
    colonnes = len(grille[0]) if lignes > 0 else 0
    carrés = set()  # (sommets triés, cote²) pour dédoublonner

    for r in range(lignes):
        for c in range(colonnes):
            if grille[r][c] != '#':
                continue
            # Parcourir tous les vecteurs de côté (a, b)
            for a in range(-(colonnes - 1), colonnes):
                for b in range(-(lignes - 1), lignes):
                    if a == 0 and b == 0:
                        continue
                    # Éviter les doublons : imposer que le vecteur
                    # pointe vers la "moitié supérieure" (a > 0 ou a==0 et b > 0)
                    if a < 0 or (a == 0 and b < 0):
                        continue

                    # Les 4 sommets
                    p1 = (r, c)
                    p2 = (r + a, c + b)
                    p3 = (r + a - b, c + b + a)
                    p4 = (r - b, c + a)

                    sommets = [p1, p2, p3, p4]

                    # Vérifier que tous les sommets sont dans la grille et remplis
                    valide = True
                    for (rr, cc) in sommets:
                        if rr < 0 or rr >= lignes or cc < 0 or cc >= colonnes:
                            valide = False
                            break
                        if grille[rr][cc] != '#':
                            valide = False
                            break

                    if valide:
                        # Clé normalisée (sommets triés) pour dédoublonner
                        clé = tuple(sorted(sommets))
                        cote2 = a * a + b * b
                        carrés.add((clé, cote2))

    return [(sommets, c2) for (sommets, c2) in carrés]

def afficher(grille, carrés):
    print(f"\nGrille ({len(grille)}×{len(grille[0]) if grille else 0}) :")
    for ligne in grille:
        print("  " + " ".join(ligne))
    print(f"\nCarrés trouvés : {len(carrés)}\n")

# --- Programme principal ---
if __name__ == "__main__":
    fichier = "input.txt"
    grille = lire_grille(fichier)
    carrés = trouver_carres(grille)
    afficher(grille, carrés)
