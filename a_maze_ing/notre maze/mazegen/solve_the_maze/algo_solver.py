#!/usr/bin/env python3
# ########################################################################### #
#   shebang: 1                                                                #
#                                                          :::      ::::::::  #
#   algo_solver.py                                       :+:      :+:    :+:  #
#                                                      +:+ +:+         +:+    #
#   By: raaron-v <raaron-v@student.42antananarivo.   +#+  +:+       +#+       #
#                                                  +#+#+#+#+#+   +#+          #
#   Created: 2026/06/11 17:19:18 by raaron-v            #+#    #+#            #
#   Updated: 2026/07/01 17:26:23 by raaron-v           ###   ########.fr      #
#                                                                             #
# ########################################################################### #

from ..generate_cellule.class_cell import Cell
from ..generate_cellule import get_cell
import random


# def solver_back(
#         all_cell: list[Cell], width: int, ENTRY_X: int, ENTRY_Y: int,
#         EXIT_X: int, EXIT_Y: int, OUTLINE_THICKNESS: int, CELL_SIZE: int
#         ) -> list[tuple[int, int]]:
#     stack = []
#     visited = set()

#     start_x = (ENTRY_X - OUTLINE_THICKNESS) // CELL_SIZE
#     start_y = (ENTRY_Y - OUTLINE_THICKNESS) // CELL_SIZE
#     end_x = (EXIT_X - OUTLINE_THICKNESS) // CELL_SIZE
#     end_y = (EXIT_Y - OUTLINE_THICKNESS) // CELL_SIZE

#     stack.append((start_x, start_y))
#     visited.add((start_x, start_y))

#     while stack:
#         x, y = stack[-1]

#         if (x, y) == (end_x, end_y):
#             return stack

#         current = get_cell(all_cell, x, y, width)
#         options = []

#         if current.wall[0] == 0 and (x, y - 1) not in visited:
#             options.append((x, y - 1))
#         if current.wall[1] == 0 and (x + 1, y) not in visited:
#             options.append((x + 1, y))
#         if current.wall[2] == 0 and (x, y + 1) not in visited:
#             options.append((x, y + 1))
#         if current.wall[3] == 0 and (x - 1, y) not in visited:
#             options.append((x - 1, y))

#         if options:
#             next_x, next_y = random.choice(options)
#             stack.append((next_x, next_y))
#             visited.add((next_x, next_y))

#         else:
#             stack.pop()

#     return stack


def solver_back(
    all_cell: list[Cell],
    width: int,
    ENTRY_X: int,
    ENTRY_Y: int,
    EXIT_X: int,
    EXIT_Y: int,
    OUTLINE_THICKNESS: int,
    CELL_SIZE: int
) -> list[tuple[int, int]]:

    stack = []
    visited = set()

    start_x = (ENTRY_X - OUTLINE_THICKNESS) // CELL_SIZE
    start_y = (ENTRY_Y - OUTLINE_THICKNESS) // CELL_SIZE
    end_x = (EXIT_X - OUTLINE_THICKNESS) // CELL_SIZE
    end_y = (EXIT_Y - OUTLINE_THICKNESS) // CELL_SIZE

    stack.append((start_x, start_y))
    visited.add((start_x, start_y))

    while stack:
        x, y = stack[-1]

        if (x, y) == (end_x, end_y):
            return stack

        current = get_cell(all_cell, x, y, width)

        options = []

        if current.wall[0] == 0 and (x, y - 1) not in visited:
            options.append((x, y - 1))

        if current.wall[1] == 0 and (x + 1, y) not in visited:
            options.append((x + 1, y))

        if current.wall[2] == 0 and (x, y + 1) not in visited:
            options.append((x, y + 1))

        if current.wall[3] == 0 and (x - 1, y) not in visited:
            options.append((x - 1, y))

        if options:
            next_cell = random.choice(options)
            stack.append(next_cell)
            visited.add(next_cell)
        else:
            stack.pop()

    return []


def solver_in_nesw(solver:list[tuple[int, int]]) -> list[str]:
    nesw = []
    for i in range(len(solver) - 1):
        # current = get_cell(all_cell, solver[i][0], solver[i][1], width)
        # j = i + 1
        # the_new = get_cell(all_cell, solver[j][0], solver[j][1], width)

        # il doit les modifier apres les verification
        # if current.wall[0] == 0 and the_new.wall[2] == 0: # Nord
        #     nesw.append("N")
        # elif current.wall[1] == 0 and the_new.wall[3] == 0: # EST
        #     nesw.append("E")
        # elif current.wall[2] == 0 and the_new.wall[0] == 0: # sud
        #     nesw.append("S")
        # elif current.wall[3] == 0 and the_new.wall[1] == 0: # ouest
        #     nesw.append("W")

        x = solver[i + 1][0] - solver[i][0]
        y = solver[i + 1][1] - solver[i][1]
        if x == 0 and y == -1:
            nesw.append("N")
        elif x == 1 and y == 0:
            nesw.append("E")
        elif x == 0 and y == 1:
            nesw.append("S")
        elif x == -1 and y == 0:
            nesw.append("W")
    return nesw
