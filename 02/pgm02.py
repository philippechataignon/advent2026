#!/usr/bin/env python3

motif = "roygbv"

# Compute elementary distance with a little trick
def go(fr, to):
    if to <= fr:
        to += 6
    return to - fr

# Compute total distance
def distance(code, etat = 0):
    dist = 0
    for c in code:
        dist += go(etat, c)
        etat = c
    return dist

with open("input.txt") as f:
	pgm = f.readline()[:-1]

# Put code in modulo 6, values from 0 to 5
code = [motif.find(c) for c in pgm]
print(distance(code))

# Sort code by distance
code  = sorted(code, key = lambda x: -go(0, x))
print(distance(code))
