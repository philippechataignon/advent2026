#!/usr/bin/env python3
import re

def dist_bfs(graphe, depart, arrivee):
  if depart == arrivee:
    return 0

  file = deque([(depart, 0)])  # (nœud actuel, distance parcourue)
  visites = {depart}

  while file:
    noeud, dist = file.popleft()

    for voisin in graphe.get(noeud, []):
      if voisin == arrivee:
        return dist + 1
      if voisin not in visites:
        visites.add(voisin)
        file.append((voisin, dist + 1))
  return None

if __name__ == '__main__':
    g = {}
    m1 = re.compile(r'(.*) is at (\d*),(\d*)')
    m2 = re.compile(r'(.*) is ([+-]\d*),([+-]\d*) from (.*)')
    m3 = re.compile(r'(.*) is between (.*) and (.*)')
    with open("input.txt", "r") as f:
        lines = [line.strip() for line in f]
    for l in lines:
        if m := m1.search(l):
            k,x,y = m.group(1), int(m.group(2)), int(m.group(3))
            g[k] = (x, y)

    print("Step 1")
    while True:
        add = 0
        for l in lines:
            if m := m2.search(l):
                k,dx,dy,j = m.group(1), int(m.group(2)), int(m.group(3)), m.group(4)
                if j in g and not k in g:
                    g[k] = (g[j][0] + dx, g[j][1] + dy)
                    add += 1
            elif m := m3.search(l):
                k,j1,j2 = m.group(1), m.group(2), m.group(3)
                if j1 in g and j2 in g and not k in g:
                    g[k] = ((g[j1][0] + g[j2][0]) // 2, (g[j1][1] + g[j2][1]) // 2)
                    add += 1
        if add == 0:
            break

    print("Step 2")
    loop = 0
    while True:
        add = 0
        for l in lines:
            if m := m2.search(l):
                k,dx,dy,j = m.group(1), int(m.group(2)), int(m.group(3)), m.group(4)
                if j in g and not k in g:
                    print("F0", j, l)
                    g[k] = (g[j][0] + dx, g[j][1] + dy)
                    add += 1
                elif not j in g and k in g:
                    print("F1", j, l)
                    g[j] = (g[k][0] - dx, g[k][1] - dy)
                    add += 1
            if m := m3.search(l):
                k,j1,j2 = m.group(1), m.group(2), m.group(3)
                if j1 in g and j2 in g and not k in g:
                    print("M0", k, l)
                    g[k] = ((g[j1][0] + g[j2][0]) // 2, (g[j1][1] + g[j2][1]) // 2)
                    add += 1
                elif not j1 in g and j2 in g and k in g:
                    print("M1", j1, l)
                    g[j1] = (2 * g[k][0] - g[j2][0], 2 * g[k][1] - g[j2][1])
                    add += 1
                elif j1 in g and not j2 in g and k in g:
                    print("M2", j2, l)
                    g[j2] = (2 * g[k][0] - g[j1][0], 2 * g[k][1] - g[j1][1])
                    add += 1
        print("End of loop")
        loop += 1
        if add <= 0:
            break

    print(g["X"])
