#!/usr/bin/env python3

# on fait des paquets des caractères tous les 'size' sauf "?"
# si on a que des effectifs 0 ou 1, c'est gagné
# Exemple ry??ryg?r?? size 4 offset 0
# 0	1 2	3
# r	y ?	?
# r	y g	?
# r	? ?
# Exemple g?ry??ryg?r?? size 4 offset 2
# 0 1 2	3
# g ? r	y
# ? ? r	y
# g ? r	?
# ?

def min_num_instr(bar):
    # on teste tous les décalages initiaux via offset
    # on teste tous les pas via size
    for size in range(1, len(bar) + 1):
        if all(len(set(bar[offset::size]) - {"?"}) <= 1 for offset in range(size)):
            return size
    assert False

# main
if __name__ == "__main__":
    with open("input.txt", 'r') as f:
        bar = "".join(line.strip() for line in f)
    print(min_num_instr(bar))

