#!/usr/bin/env python3
# ########################################################################### #
#   shebang: 1                                                                #
#                                                          :::      ::::::::  #
#   the_animations.py                                    :+:      :+:    :+:  #
#                                                      +:+ +:+         +:+    #
#   By: raaron-v <raaron-v@student.42antananarivo.   +#+  +:+       +#+       #
#                                                  +#+#+#+#+#+   +#+          #
#   Created: 2026/06/11 17:29:28 by raaron-v            #+#    #+#            #
#   Updated: 2026/06/16 08:32:25 by raaron-v           ###   ########.fr      #
#                                                                             #
# ########################################################################### #

from .renderer import maze_mlx
from .generate_cellule.class_cell import Cell
from .generate_cellule.generate_cellule import get_cell
import random


def anime_solv(
        all_cell: list[Cell], the_window: maze_mlx,
        the_solv: list[tuple[int, int]], WIDTH: int, color: int
        ) -> None:

    nbr = 5
    index = 0
    if len(the_solv) > 0:
        tmp = the_solv[:nbr]
        the_solv[:] = the_solv[nbr:]

        for x, y in tmp:
            the_window.color_content_solver(all_cell, WIDTH, x, y, index, tmp,
                                            color)
            index += 1


def anime(
        the_anime: list[tuple[int, int]], solver: list[tuple[int, int]],
        solver_size: int, the_window: maze_mlx, all_cell: list[Cell],
        isoler: list[tuple[int, int]], color: int, color_iso: int,
        list_color: list[int], WIDTH: int, HEIGHT: int, ENTRY_X: int,
        ENTRY_Y: int, EXIT_X: int, EXIT_Y: int, COLS: int, ROWS: int,
        already_printed: list[bool]
        ) -> None:

    nbr = 5
    if len(the_anime) > 0:
        WHAO = the_anime[:nbr]
        the_anime[:] = the_anime[nbr:]
        for x, y in WHAO:
            the_window.draw_cell(get_cell(all_cell, x, y, WIDTH), color)
    else:
        if len(isoler) > 0:
            a_iso = isoler.pop(0)
            the_window.color_isoler(isoler, a_iso, color_iso)
            the_window.color_entry_and_exit(ENTRY_X, ENTRY_Y, EXIT_X, EXIT_Y)

        else:
            # ------------------------------- green and red

            initial_color = 0xFF00FF00
            target_color = 0xFFFF0000

            a1 = (initial_color >> 24) & 0xFF
            r1 = (initial_color >> 16) & 0xFF
            g1 = (initial_color >> 8) & 0xFF
            b1 = initial_color & 0xFF

            a2 = (target_color >> 24) & 0xFF
            r2 = (target_color >> 16) & 0xFF
            g2 = (target_color >> 8) & 0xFF
            b2 = target_color & 0xFF

            progress = 1 - (len(solver) / solver_size)
            t = progress  # 0 → 1

            r = int(r1 + (r2 - r1) * t)
            g = int(g1 + (g2 - g1) * t)
            b = int(b1 + (b2 - b1) * t)
            a = int(a1 + (a2 - a1) * t)

            color_iso = (a << 24) | (r << 16) | (g << 8) | b
            anime_solv(all_cell, the_window, solver, WIDTH, color_iso)

    the_window.mlx.mlx_put_image_to_window(
        the_window.mlx_ptr,
        the_window.win,
        the_window.img,
        15,
        15
    )

    if not already_printed[0]:
        already_printed[0] = True
        sms = "1: regen; 2: path; 3: color; 4: quit"
        the_window.mlx.mlx_string_put(the_window.mlx_ptr, the_window.win,
                                      COLS // 2 - (len(sms) * 5), ROWS + 35,
                                      0xFFFFFFFF, sms)
