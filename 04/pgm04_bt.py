#!/usr/bin/env python3
from itertools import product
from collections import Counter

letters = list("roygbv")

# bar est ce qui lu, potentiellement effacé avec ?
# instr est la chaine d'instruction répliquée

# function backtracking(state):
#     if state is a solution:
#         return state
#
#     for choice in all possible choices:
#         if choice is valid:
#             make choice
#             result = backtracking(state with choice)
#             if result is not failure:
#                 return result
#             undo choice
#     return failure

# state is tuple (i, col, m, adj)

def freq(s):
    return dict(Counter(s))

def is_choice_valid(instr, bar):
    if "?" in instr:
        raise Exception("? in instruction")
    instr = [instr[i % len(instr)] for i in range(len(bar))]
    for i, b in zip(instr, bar):
        if b != "?" and b != i:
            return False
    return True

def backtracking(i, instr, bar):
    print(i, instr, bar)
    if i >= len(bar):
        if is_choice_valid(instr, bar):
            return (i,

    if bar[i] == "?":
            continue
        instr.append(l)
        result = backtracking(i + 1, instr[:], bar)
        if result:
            return result
        instr = instr[:-1]
    return FalseV

# main
if __name__ == "__main__":
    with open("input.txt", 'r') as f:
        bar = "".join(line.strip() for line in f)
    bar = "o??v???y"
    res = backtracking(0, [], bar)
    print(res)
