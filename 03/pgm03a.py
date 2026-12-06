#!/usr/bin/env python3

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
    Trouve tous les carrés dont les 4 sommets sont remplis (#).
    Un carré de côté k a ses sommets aux positions :
        (r, c), (r, c+k), (r+k, c), (r+k, c+k)
    """
    lignes = len(grille)
    colonnes = len(grille[0]) if lignes > 0 else 0
    carrés = []

    # Parcourir tous les coins supérieurs-gauches possibles
    for r in range(lignes):
        for c in range(colonnes):
            if grille[r][c] != '#':
                continue
            # Essayer tous les côtés possibles
            for k in range(1, min(lignes - r, colonnes - c)):
                # Vérifier les 4 sommets
                if (grille[r][c + k] == '#' and
                    grille[r + k][c] == '#' and
                    grille[r + k][c + k] == '#'):
                    carrés.append((r, c, k))

    return carrés

def afficher_carres(grille, carrés):
    """Affiche les carrés trouvés."""
    print(f"Carrés trouvés : {len(carrés)}\n")

# --- Programme principal ---
if __name__ == "__main__":
    fichier = "input.txt"
    grille = lire_grille(fichier)
    carrés = trouver_carres(grille)
    afficher_carres(grille, carrés)
