#!/usr/bin/env python3

motif = "roygbv"

with open("input.txt") as f:
	pgm = f.readline()[:-1]

code = [motif.find(c) for c in pgm]

def go(fr, to):
    l = [0] * 6
    for d in range(1,7):
        i = (fr + d) % 6
        l[i] = d
    return l[to]

etat = 0
dist = 0
for c in code:
    d = go(etat, c)
    dist += d
    etat = c
print(dist)

for i in range(len(code)):
    w  = sorted([(x, go(etat, x)) for x in code[i:]], key=lambda x: -x[1])
    code[i:] = [x[0] for x in w]

etat = 0
dist = 0
for c in code:
    d = go(etat, c)
    dist += d
    etat = c
print(dist)
