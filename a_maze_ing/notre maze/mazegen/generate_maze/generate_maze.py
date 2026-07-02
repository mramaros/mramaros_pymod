#!/usr/bin/env python3
# ########################################################################### #
#   shebang: 1                                                                #
#                                                          :::      ::::::::  #
#   generate_maze.py                                     :+:      :+:    :+:  #
#                                                      +:+ +:+         +:+    #
#   By: raaron-v <raaron-v@student.42antananarivo.   +#+  +:+       +#+       #
#                                                  +#+#+#+#+#+   +#+          #
#   Created: 2026/06/09 06:44:35 by mramaros            #+#    #+#            #
#   Updated: 2026/07/01 22:58:46 by raaron-v           ###   ########.fr      #
#                                                                             #
# ########################################################################### #

"""Module de génération de labyrinthe.
Contient les fonctions indépendantes de la logique d'affichage.
"""
import random
from typing import List, Tuple, Set
from mazegen.generate_cellule import Cell
from ..generate_cellule.generate_cellule import get_cell



def neighbors(WIDTH: int, HEIGHT: int, x: int, y: int) -> List[Tuple[int, int]]:
    '''
    Retourne une liste de coordonnées (x,y) des cellules voisines de (x,y) dans la grille.
    Les voisins sont dans les directions haut, bas, gauche, droite (pas de diagonales).
    '''
    n = []
    if x > 0:
        n.append((x - 1, y))
    if x < WIDTH - 1:
        n.append((x + 1, y))
    if y > 0:
        n.append((x, y - 1))
    if y < HEIGHT - 1:
        n.append((x, y + 1))
    return n



def generated_maze_back(all_cell: list[Cell], isoler: list[tuple[int, int]], WIDTH: int, HEIGHT: int) -> list[tuple[int, int]]:
    """Génère le labyrinthe en modifiant `all_cell` en place.

    `all_cell` doit être une liste linéaire de cellules indexée par y*WIDTH + x.
    `isolated` est un ensemble de coordonnées (x,y) à ne pas visiter.
    """
    stack = []
    visited = set()
    list_anime = []

    begin = (0, 0)
    stack.append(begin)
    visited.add(begin)
    list_anime.append(begin)

    while stack:
        x, y = stack[-1]
        current = get_cell(all_cell, x, y, WIDTH)

        options = []
        for next_x, next_y in neighbors(WIDTH, HEIGHT, x, y):
            if (next_x, next_y) not in isoler:
                if (next_x, next_y) not in visited:# or random.random() < 0.30:
                    options.append((next_x, next_y))

        if options:
            next_x, next_y = random.choice(options)
            the_next = get_cell(all_cell, next_x, next_y, WIDTH)

            if next_y == y - 1:
                current.wall[0] = 0
                the_next.wall[2] = 0

            elif next_x == x + 1:
                current.wall[1] = 0
                the_next.wall[3] = 0

            elif next_y == y + 1:
                current.wall[2] = 0
                the_next.wall[0] = 0

            elif next_x == x - 1:
                current.wall[3] = 0
                the_next.wall[1] = 0

            stack.append((next_x, next_y))
            visited.add((next_x, next_y))
            list_anime.append((next_x, next_y))

        else:
            stack.pop()

    return list_anime


def generated_maze_prim(all_cell: list[Cell], isoler: set[tuple[int, int]], WIDTH: int, HEIGHT: int) -> list[tuple[int, int]]:
    frontier = []
    visited = set()
    list_anime = []

    begin = (0, 0)
    visited.add(begin)
    list_anime.append(begin)
    for next_x, next_y in neighbors(WIDTH, HEIGHT , begin[0], begin[1]):
        frontier.append((begin[0], begin[1], next_x, next_y))

    while frontier:
        x1, y1, x2, y2 = random.choice(frontier)
        frontier.remove((x1, y1, x2, y2))

        if (x2, y2) not in visited and (x2, y2) not in isoler:
            visited.add((x2, y2))
            list_anime.append((x2, y2))

            current = get_cell(all_cell, x1, y1, WIDTH)
            new = get_cell(all_cell, x2, y2, WIDTH)

            if y2 == y1 - 1: # haut
                current.wall[0] = 0
                new.wall[2] = 0

            elif x2 == x1 + 1: # droite
                current.wall[1] = 0
                new.wall[3] = 0

            elif y2 == y1 + 1: # bas
                current.wall[2] = 0
                new.wall[0] = 0

            elif x2 == x1 - 1: # gauche
                current.wall[3] = 0
                new.wall[1] = 0

            for nx, ny in neighbors(WIDTH, HEIGHT , x2, y2):
                if (nx, ny) not in visited:
                    frontier.append((x2, y2, nx, ny))

    return list_anime
