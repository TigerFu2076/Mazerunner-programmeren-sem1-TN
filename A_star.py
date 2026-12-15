# -*- coding: utf-8 -*-
"""
Created on Mon Dec  7 14:20:18 2026

@author: yarob
"""
# A* maze solve algoritm

""" 
Pseudo code A* algoritm 

functie way_out(maze, start):
    n = grootte van maze
    uitgang = open cel met rij of kolom 0 of n-1

    functie h(cel):
        return kleinste afstand van cel tot een uitgang

    g = {start: 0}  # kleinste afstand tot uitgang
    parent = {}  # cel waar je vandaan komt 
    heap = [(h(start), start)]          # (f, cel), priority list
    closed = lege verzameling

    zolang heap niet leeg is:
        (f, cel) = cel met laagste f uit heap halen
        
        als cel in closed:               # verouderde dubbele, overslaan
            doorgaan
        
        als cel in uitgangen:            # stoppen bij ERUIT halen
            pad = []
            zolang cel bestaat:
                pad.append(cel)
                cel = parent[cel] (of None bij start)
            return pad omgekeerd, als NumPy-array

        closed.toevoegen(cel)

        voor elke buur (boven, rechts, onder, links) van cel:
            als buur buiten maze ligt of een muur is: doorgaan
            als buur in closed: doorgaan
            g_nieuw = g[cel] + 1
            als buur niet in g of g_nieuw < g[buur]:
                g[buur] = g_nieuw
                parent[buur] = cel
                f_nieuw = g_nieuw + h(buur)
                buur met f_nieuw in heap zetten

    return None                          # geen route
"""

import heapq
import time
import numpy as np
import Legal_path_checker

from Legal_path_checker import legal_path
from maze_env import make_maze, plot_maze

# Vier richtingen: omhoog, rechts, omlaag, links 
MOVES = [(-1, 0), (0, 1), (1, 0), (0, -1)]


def find_exit(maze):
    """
    Zoekt de open cel op de rand van de maze. 
    Geeft (rij, kolom) terug.
    """
    
    n = maze.shape[0]
    for i in range(n):
        for (r, c) in ((0, i), (n - 1, i), (i, 0), (i, n - 1)):
            if not maze[r, c]:
                return (r, c)
    return None


def way_out(maze, start):
    """Vind het kortste pad van start naar de uitgang met A*.

    Geeft een np.array van vorm (k, 2) terug, of None als er geen route is.
    """
    n = maze.shape[0]
    grid = maze.tolist()  # lijst van lijsten is sneller dan maze[r, c] in NumPy 
    start = (int(start[0]), int(start[1]))
    exit_cell = find_exit(maze)
    if exit_cell is None:
        return None
    er, ec = exit_cell

    def h(r, c):
        """
        Vindt de kortste aftand voor elke cel tot de exit. 
        geeft een np.array
        """
        return abs(r - er) + abs(c - ec)

    g = {start: 0}          # kortste afstand vanaf de start
    parent = {start: None}  # voorganger, voor het terugvinden van het pad
    closed = set()          # cellen die definitief afgehandeld zijn
    heap = [(h(*start), start[0], start[1])]  # (f, rij, kolom)

    while heap:
        f, r, c = heapq.heappop(heap)
        cel = (r, c)

        if cel in closed:   # overslaan, al eerder gehad. 
            continue

        if cel == exit_cell:  # stoppen bij ERUIT halen, niet bij ontdekken
            pad = []
            while cel is not None:
                pad.append(cel)
                cel = parent[cel]
            pad.reverse()
            return np.array(pad)

        closed.add(cel)

        for dr, dc in MOVES:
            nr, nc = r + dr, c + dc
            # eerst grenzen controleren, dan pas de muur
            if nr < 0 or nr >= n or nc < 0 or nc >= n:
                continue
            if grid[nr][nc]:
                continue
            buur = (nr, nc)
            if buur in closed:
                continue
            g_nieuw = g[cel] + 1
            if buur not in g or g_nieuw < g[buur]: #loops 
                g[buur] = g_nieuw
                parent[buur] = cel
                heapq.heappush(heap, (g_nieuw + h(nr, nc), nr, nc))

    return None  # geen route





def test_many_mazes():
    
    totaal = 0
    for n in (7, 11, 21, 51, 101):
        for loop_p in (0.0, 0.1, 0.2):
            for seed in range(20):
                maze, start = make_maze(n=n, seed=seed, loop_probability=loop_p)
                path = way_out(maze, start)
                ok = legal_path(path, start, maze, n)
                assert ok, f"ongeldig pad (n={n}, p={loop_p}, seed={seed})"
                totaal += 1
    print(f"Alle {totaal} mazes goed: geldig pad")


def time_astar(sizes=(11, 2001), repeats=5):
    """Gemiddelde tijd van way_out per maze-grootte (maze eerst maken, dan timen)."""
    resultaten = []
    for n in sizes:
        tijden = []
        for seed in range(repeats):
            maze, start = make_maze(n=n, seed=seed)
            t0 = time.perf_counter()
            way_out(maze, start)
            tijden.append(time.perf_counter() - t0)
        gem = sum(tijden) / len(tijden)
        resultaten.append((n, gem))
        print(f"n = {n:4d}   gemiddeld {gem * 1000:9.3f} ms")
    return resultaten


if __name__ == "__main__":
    n = 7
    maze, start = make_maze(n=n, seed=12345)
    path = way_out(maze, start)
    print("Geldig:", legal_path(path, start, maze, n))
    plot_maze(maze, start, path=path)

    test_many_mazes()
    time_astar()
