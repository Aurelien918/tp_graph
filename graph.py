

# par exemple
graph_as_list = [
  ['a', 14, 'c'],
  ['a', 9, 'd'],
  ['a', 7, 'b'],
  ['a', 7, 'b'],
  ['b', 10, 'd']
]


# par exemple
import numpy as np
graph_as_matrix = (
    np.array([
        [0, 7,14, 9, 0, 0],
        [0, 0, 0,10,15, 0],
        [0, 0, 0, 2, 0, 9],
        [0, 0, 0, 0,11, 0],
        [0, 0, 0, 0, 0, 6],
        [0, 0, 0, 0, 0, 0]]),
    ['a', 'b', 'c', 'd', 'e', 'f'])

my_graph={'a':{'a':0, 'b':7, 'c':14, 'd':9, 'e':0, 'f': 0}, 'b':{'d':10, 'e':15}, 'c':{'d':2 , 'f':9}, 'd':{'e':11}, 'e':{'f':6}}
#et on met des 0 quand il n'y a pas d'arête liant les 2 sommets

import csv 
import graphviz
import json
from collections import defaultdict

def parse_graph(fichier):
    G = defaultdict(dict)
    with open(fichier, 'r') as f:
        for ligne in f:
            ligne = ligne.strip()
            if not ligne:                 
                continue
            a, b, w = ligne.split(',')
            w = int(w)
            G[a.strip()][b.strip()] = w
            G[b.strip()][a.strip()] = w   
    return G

G=parse_graph("data/graph.csv")

#print(parse_graph("data/graph.csv") == G)

with open("data/graph-2.json") as f:
    g2ref = json.load(f) 
#print(parse_graph("data/graph-2.csv"))

with open("data/graph-3.json") as f:
   g3ref = json.load(f) 
#print(g3ref == parse_graph("data/graph-3.csv"))

def number_vertices(graph):
    return len(graph)

# pour vérifier: doit retourner True
#print(number_vertices(G))
#print(number_vertices(g2ref))
#print(number_vertices(g3ref))
#print((   number_vertices(G) == 6
#and number_vertices(g2ref) == 6
#and number_vertices(g3ref) == 7))
    
#reach=parse_graph("data/reach.csv")
#try:
    #from IPython.display import display
    #from data.graphs import to_graphviz
    #with open("data/reach.json") as f:
       # reach = json.load(f)
    #display(to_graphviz(reach, "neato"))
#except Exception as exc:
    #print("graphical output not available, but no worries....")
    # print(f"{type(exc)}: {exc}")
# voilà ce qu'on doit trouver sur ce graphe comme sommets atteignables:

import pickle

#On peut faire une liste des sommets vus et si le sommet est déjà dans cette liste on ne le visite pas
#On s'arrête donc quand on a visité tous les sommets au moins une fois


def reachables(graph, s, vus=None):
    if vus is None:
        vus=set()
    vus.add(s)
    for v in graph[s]:
        if v not in vus:
            reachables(graph, v, vus)
    return vus

#import pickle

#with open("data/reach.pickle", 'rb') as f:
    #reach_reachables = pickle.load(f)


reach=parse_graph("data/reach.csv")

#for s in reach:
   # print(f"depuis {s} → {reachables(reach, s)}")

# pareil mais orienté test et pas debug
# on teste le résultat sur chaque sommet

#for vertex, expected_reachables in reach.items():
    #print(f"en partant de {vertex} → {expected_reachables == reachables(reach, vertex)}")

# pareil sur le graphe témoin du départ
# on énumère à la main les sommets à tester 
# et les résultats attendus

#G_expected_reachables = [
    #('a', {'a', 'b', 'c', 'd', 'e', 'f'}),
    #('b', {'b', 'd', 'e', 'f'}),
    #('c', {'c', 'd', 'e', 'f'}),
    #('d', {'d', 'e', 'f'}),
    #('e', {'e', 'f'}),
    #('f', {'f'}),
#]

# on vérifie pour chacun qu'on
# obtient bien le résultat attendu
#for (vertex, expected_reachables) in G_expected_reachables:
    #computed = reachables(G, vertex)
    #if computed != expected_reachables:
       # print(f"ERROR since {vertex}: found {computed} != {expected_reachables}")
   # else:
       # print(f"OK since {vertex} → {computed}")

#On va utiliser un dictionnaire pour la notion de marque
import math

def shortest_distance(graph,v1,v2):
    visited=set()
    distance={}
    distance[v1]=0
    edges={}
    while True:
        shortest_length=math.inf
        shortest_vertex=None
        for s, dist_s in distance.items():
            if s not in visited and dist_s<shortest_length:
                shortest_length=dist_s
                shortest_vertex=s
        if shortest_vertex==None:
            return None, []
        if shortest_vertex==v2:
            path=[v2]
            while path[-1]!=v1:
                path.append(edges[path[-1]])
            path.reverse()
            return shortest_length, path

            return shortest_length
        visited.add(shortest_vertex)
        for v,w in graph.get(shortest_vertex,{}).items():
            new_dist=shortest_length+w
            if new_dist<distance.get(v,math.inf):
                distance[v]=new_dist
                edges[v]=shortest_vertex
    return shortest_length

#print(shortest_distance(G, 'a', 'f') == 23)
#print(shortest_distance(G, 'a', 'e') == 20)
#print(shortest_distance(G, 'c', 'b') is None)
G2 = parse_graph('data/graph-2.csv')
#print(shortest_distance(G2, 'v1', 'v6'))
GD2 = parse_graph("data/dense-2.csv")
#assert shortest_distance(GD2, "1x1", "2x2") == 4
GD3 = parse_graph("data/dense-3.csv")
#assert shortest_distance(GD3, "1x1", "3x3") == 6
GD4 = parse_graph("data/dense-4.csv")
#assert shortest_distance(GD4, "1x1", "4x4") == 8

#TEST EXO 5
#print(shortest_distance(G, 'a', 'f'))
#print(shortest_distance(G, 'a', 'e'))
#print(shortest_distance(G2, 'v1', 'v6'))
#print(shortest_distance(GD2, '1x1', '2x2'))
#print(shortest_distance(GD3, '1x1', '3x3'))
#print(shortest_distance(GD4, '1x1', '4x4'))


