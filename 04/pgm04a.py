#!/usr/bin/env python3
from itertools import product
from collections import Counter

def freq(s):
    return dict(Counter(s))

def dev(motif, length):
    return "".join([motif[i % len(motif)] for i in range(length)])

def compare(motif, chaine):
    if len(motif) != len(chaine):
        return False
    for m, c in zip(motif, chaine):
        if m != "?" and m != c:
            return False
    return True

def traite_elem(bar):
    lb = len(bar)
    for i in range(lb):
        motif = bar[0:i+1]
        if compare(bar, dev(motif, lb)):
            return motif

def traite_liste(bar_list):
    gen = [traite_elem(bar) for bar in bar_list]
    return sorted(gen, key = lambda x: len(x))[0]

def traite(motif):
    lm = len(motif)
    f = freq(motif)
    s = set(f)
    s.discard("?")
    # only ? in motif
    if f.get("?", -1) == lm:
        return "r"
    return traite_liste(expand(motif, list(s)))

def expand(s, chars="roygbv"):
    """Expand '?' in a string into all combinations of the given characters."""
    positions = [i for i, c in enumerate(s) if c == '?']
    num_q = len(positions)

    if num_q == 0:
        return [s]

    results = []
    # Generate all combinations of chars for the ? positions
    for combo in product(chars, repeat=num_q):
        # Rebuild the string, replacing ? one by one
        result = list(s)
        for i, pos in enumerate(positions):
            result[pos] = combo[i]
        results.append(''.join(result))
    return results

# main
somme = 0
with open("input.txt", 'r') as f:
    for ligne in f:
        ligne = ligne.strip()
        motif = traite(ligne)
        if motif is not None:
            print(ligne, motif, len(motif))
            somme += len(motif)
# 8157
print(somme)
