#!/usr/bin/env python3
from fractions import Fraction
import re


def resoudre_avec_gauss(donnees, cible="X"):
    equations_x = []
    equations_y = []
    variables = set()

    # 1. Traduire chaque instruction en équation linéaire : {var: coeff} = constante
    for ligne in donnees.strip().splitlines():
        ligne = ligne.strip()
        if not ligne:
            continue

        # "A is at 123,456" -> 1*A = 123 (et 1*A = 456 pour Y)
        if m := re.match(r"^([A-Z]+) is at (-?\d+),(-?\d+)$", ligne):
            nom, x, y = m.groups()
            variables.add(nom)
            equations_x.append(({nom: Fraction(1)}, Fraction(int(x))))
            equations_y.append(({nom: Fraction(1)}, Fraction(int(y))))

        # "Y is dx,dy from A" -> 1*Y - 1*A = dx
        elif m := re.match(
            r"^([A-Z]+) is ([+-]?\d+),([+-]?\d+) from ([A-Z]+)$", ligne
        ):
            y_nom, dx, dy, a_nom = m.groups()
            variables.update([y_nom, a_nom])
            if y_nom != a_nom:
                equations_x.append(
                    ({y_nom: Fraction(1), a_nom: Fraction(-1)}, Fraction(int(dx)))
                )
                equations_y.append(
                    ({y_nom: Fraction(1), a_nom: Fraction(-1)}, Fraction(int(dy)))
                )

        # "Z is between A and B" -> 2*Z - 1*A - 1*B = 0
        elif m := re.match(r"^([A-Z]+) is between ([A-Z]+) and ([A-Z]+)$", ligne):
            z_nom, a_nom, b_nom = m.groups()
            variables.update([z_nom, a_nom, b_nom])
            coeffs = {}
            for v, c in [(z_nom, 2), (a_nom, -1), (b_nom, -1)]:
                coeffs[v] = coeffs.get(v, Fraction(0)) + Fraction(c)
            # Nettoyer les coefficients nuls éventuels (ex: si Z == A)
            coeffs = {k: v for k, v in coeffs.items() if v != 0}
            if coeffs:
                equations_x.append((coeffs.copy(), Fraction(0)))
                equations_y.append((coeffs.copy(), Fraction(0)))

    if cible not in variables:
        raise ValueError(f"La variable '{cible}' n'apparaît dans aucune règle.")

    # Place la cible en tout premier (colonne 0) pour faciliter l'extraction
    liste_vars = [cible] + sorted(v for v in variables if v != cible)
    index_vars = {v: i for i, v in enumerate(liste_vars)}
    nb_vars = len(liste_vars)

    # 2. Fonction d'élimination de Gauss-Jordan (gère les systèmes sur-déterminés et variables libres)
    def resoudre_axe(equations):
        matrice = []
        for coeffs, const in equations:
            ligne = [Fraction(0)] * (nb_vars + 1)
            for v, val in coeffs.items():
                ligne[index_vars[v]] = val
            ligne[-1] = const
            matrice.append(ligne)

        ligne_pivot = 0
        for col in range(nb_vars):
            # Trouver un pivot non nul dans la colonne courante
            pivot = None
            for r in range(ligne_pivot, len(matrice)):
                if matrice[r][col] != 0:
                    pivot = r
                    break

            if pivot is None:
                continue  # Variable libre (comme G et H déconnectés), on passe à la suite

            # Échanger les lignes et normaliser la ligne du pivot à 1
            matrice[ligne_pivot], matrice[pivot] = (
                matrice[pivot],
                matrice[ligne_pivot],
            )
            diviseur = matrice[ligne_pivot][col]
            matrice[ligne_pivot] = [x / diviseur for x in matrice[ligne_pivot]]

            # Éliminer cette variable dans toutes les autres lignes
            for r in range(len(matrice)):
                if r != ligne_pivot and matrice[r][col] != 0:
                    facteur = matrice[r][col]
                    matrice[r] = [
                        matrice[r][c] - facteur * matrice[ligne_pivot][c]
                        for c in range(nb_vars + 1)
                    ]

            ligne_pivot += 1

        # Vérifier si la colonne 0 (notre cible) est complètement résolue
        # (Uniquement le 1 en position [0][0] et des 0 sur le reste de la ligne 0)
        if matrice and matrice[0][0] == 1 and all(
            matrice[0][c] == 0 for c in range(1, nb_vars)
        ):
            return int(matrice[0][-1])

        raise ValueError(
            f"Le système est sous-déterminé pour la cible '{cible}'."
        )

    res_x = resoudre_axe(equations_x)
    res_y = resoudre_axe(equations_y)
    return f"{res_x},{res_y}"


# --- Test avec un système couplé impossible à résoudre pas-à-pas ---
test_couple = """
A is at 10,20
B is between A and C
C is between B and D
D is +30,+60 from A
G is +0,-0 from H
"""
# Ici B et C dépendent l'un de l'autre (2B - C = 10 et 2C - B = 40 -> B=20, C=30)
print(f"Test système couplé (B) : {resoudre_avec_gauss(test_couple, cible='B')}")

# --- Utilisation avec votre fichier d'entrée ---
with open("input.txt", "r") as f:
    print(f"Coordonnées de X : {resoudre_avec_gauss(f.read(), cible='X')}")

