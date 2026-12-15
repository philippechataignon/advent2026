#!/usr/bin/env python3

from collections import deque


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
    graph = {}
    with open("input.txt", "r") as f:
        for l in f:
            l = l[:-1]
            l = l.split("-")
            k, l = int(l[0]), [int(x) for x in l[1].split(",")]
            for item in l:
                if k in graph:
                    graph[k].add(item)
                else:
                    graph[k] = {item}
                if item in graph:
                    graph[item].add(k)
                else:
                    graph[item] = {k}
    dist = [len(graph[k]) for k in graph]
    dist2 = [k for k in graph if len(graph[k]) == 2]
    # [98, 1145, 495, 1414]

    d = {}
    s = set()
    for coin in dist2:
        d[coin] = [k for k in graph if dist_bfs(graph, coin, k) == 40]
        if len(s) == 0:
            s = set(d[coin])
        else:
            s = s & set(d[coin])
    print(s)





