#!/usr/bin/env python3
import math
seed = "abcde"
start = 60
length = 8
seed = "nctkdbwv"
start = 1313
length = 16

rev = lambda x: x[::-1]

OFFSET = 100_000_000_000_000

# Calcul le début utile de la chaîne pour retrouver le "step" n
# Comme on ajoute n à chaque step, len = L + n(n+1)/2
# La chaine commence en L+n(n+1)/2 - n = L + n(n-1) / 2
# On cherche n | L + n(n+1) / 2 > d
# Equation n2 + n -2d >= 0 qui se résoud en
# n = (-1 + sqrt(1 + 8d)) / 2
# Vu la taille de OFFSET, on prend isqrt, racine entiere plus exacte sur grande valeur
# et on arrondit par excès (d'où le - 7 et + 1)
def source_of(pos, seed_len):
    d = pos - seed_len
    n = (math.isqrt(8 * d - 7) + 1) // 2
    end_pos = seed_len + n * (n + 1) // 2
    return n + (end_pos - pos)

def char_at(seed, pos):
    seed_len = len(seed)
    # on remonte dans le passé en allant chercher la "source"
    # jusqu'à la chaine de départ
    while pos > seed_len:
        pos = source_of(pos, seed_len)
    return seed[pos - 1]

def solve_part2(seed, start, length) -> str:
    real_start = start + OFFSET
    return "".join(char_at(seed, p) for p in range(real_start, real_start + length))

if __name__ == "__main__":
    print(solve_part2(seed, start, length))
