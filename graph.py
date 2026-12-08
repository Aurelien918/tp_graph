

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

def parse_graph(fichier):
    with open(fichier, 'r') as f:
        G={}
        for line in f.readlines():
            line=line.split(',')
            if line[0] not in G and line[1] not in G:
                G[line[0]]={}
                G[line[1]]={}
            G[line[0]][line[1]]=int(line[2])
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
    
