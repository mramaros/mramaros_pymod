#!/usr/bin/env python3
# ########################################################################### #
#   shebang: 1                                                                #
#                                                          :::      ::::::::  #
#   renderer.py                                          :+:      :+:    :+:  #
#                                                      +:+ +:+         +:+    #
#   By: raaron-v <raaron-v@student.42antananarivo.   +#+  +:+       +#+       #
#                                                  +#+#+#+#+#+   +#+          #
#   Created: 2026/06/12 10:52:50 by raaron-v            #+#    #+#            #
#   Updated: 2026/06/12 14:48:31 by raaron-v           ###   ########.fr      #
#                                                                             #
# ########################################################################### #

from .generate_cellule.class_cell import Cell
from mlx import Mlx
from .generate_cellule.generate_cellule import get_cell

class maze_mlx:
    def __init__(self, COLS: int, ROWS: int) -> None:
        self.COLS = COLS
        self.ROWS = ROWS
        self.mlx = Mlx()
        self.mlx_ptr = self.mlx.mlx_init()
        self.win = self.mlx.mlx_new_window(self.mlx_ptr, COLS + 30, ROWS + 80, "A-Maze-ing")
        self.img = self.mlx.mlx_new_image(self.mlx_ptr, COLS, ROWS)

        self.data, self.bpp, self.sl, self.fmt = self.mlx.mlx_get_data_addr(self.img)

    def put_pixel(self, x: int, y: int, color: int) -> None:
        if 0 <= x < self.COLS and 0 <= y < self.ROWS:
            offset = y * self.sl + x * (self.bpp // 8) # offset = position du pixel (x, y) en mémoire
            self.data[offset:offset + 4] = color.to_bytes(4, 'little')

    def draw_line_h(self, x0: int, y0: int, length: int, color: int, thickness=1) -> None:
        for t in range(thickness):
            for dx in range(length):
                self.put_pixel(x0 + dx, y0 + t, color)

    def draw_line_v(self, x0: int, y0: int, length: int, color: int, thickness=1) -> None:
        for t in range(thickness):
            for dy in range(length):
                self.put_pixel(x0 + t, y0 + dy, color)

    def color_entry_and_exit(self, ENTRY_X: int, ENTRY_Y: int, EXIT_X: int, EXIT_Y: int):
        from a_maze_ing import CELL_SIZE, OUTLINE_THICKNESS
        for x in range(ENTRY_X, ENTRY_X + CELL_SIZE - OUTLINE_THICKNESS):
            for y in range(ENTRY_Y, ENTRY_Y + CELL_SIZE - OUTLINE_THICKNESS):
                self.put_pixel(x, y, 0xFF00FF00)
        for x in range(EXIT_X,EXIT_X + CELL_SIZE - OUTLINE_THICKNESS): # sans outline il colore derrier le murs
            for y in range(EXIT_Y, EXIT_Y + CELL_SIZE - OUTLINE_THICKNESS):
                self.put_pixel(x, y, 0xFFFF0000)

    def color_content_solver(self, all_cell: list[Cell], WIDTH: int, his_x: int, his_y:int, index: int, solver: list[tuple[int, int]], color: int):
        from a_maze_ing import CELL_SIZE, OUTLINE_THICKNESS
        cm = 5
        cm = cm // 2

        tmp_x = his_x * CELL_SIZE + OUTLINE_THICKNESS
        tmp_y = his_y * CELL_SIZE + OUTLINE_THICKNESS

        center_x = tmp_x + (CELL_SIZE - OUTLINE_THICKNESS) // 2
        center_y = tmp_y + (CELL_SIZE - OUTLINE_THICKNESS) // 2

        # des point
        for dx in range(-1, 2):
            for dy in range(-1, 2):
                self.put_pixel(center_x + dx, center_y + dy, color)

        if index < len(solver) - 1:
            next_x, next_y = solver[index + 1]

            next_center_x = next_x * CELL_SIZE + OUTLINE_THICKNESS + (CELL_SIZE - OUTLINE_THICKNESS) // 2
            next_center_y = next_y * CELL_SIZE + OUTLINE_THICKNESS + (CELL_SIZE - OUTLINE_THICKNESS) // 2

            if center_x == next_center_x:  # vertical
                y1 = min(center_y, next_center_y)
                y2 = max(center_y, next_center_y)

                for x in range(center_x - cm, cm + center_x):
                    for y in range(y1, y2 + 1):
                        self.put_pixel(x, y, color)

            else:  # horizontal
                x1 = min(center_x, next_center_x)
                x2 = max(center_x, next_center_x)

                for x in range(x1, x2 + 1):
                    for y in range(center_y - cm, cm + center_y):
                        self.put_pixel(x, y, color)
        # else:
        #     if get_cell(all_cell, his_x, his_y, WIDTH).wall[0] == 0:
        #     if get_cell(all_cell, his_x, his_y, WIDTH).wall[1] == 0:
        #     if get_cell(all_cell, his_x, his_y, WIDTH).wall[2] == 0:
        #     if get_cell(all_cell, his_x, his_y, WIDTH).wall[3] == 0:

    def color_isoler(self, isoler: list[tuple[int, int]], cell_iso: tuple[int, int], color: int):
        from a_maze_ing import CELL_SIZE, OUTLINE_THICKNESS
        iso_x, iso_y = cell_iso
        px = iso_x * CELL_SIZE + OUTLINE_THICKNESS
        py = iso_y * CELL_SIZE + OUTLINE_THICKNESS
        for x in range(px, px + CELL_SIZE - OUTLINE_THICKNESS):
            for y in range(py, py + CELL_SIZE - OUTLINE_THICKNESS):
                self.put_pixel(x, y, color)

        # espace entre deux isoler voisins → blanc aussi
        if (iso_x + 1, iso_y) in isoler: # droit
            for dy in range(CELL_SIZE - OUTLINE_THICKNESS):
                for t in range(OUTLINE_THICKNESS + 1):
                    self.put_pixel(px + CELL_SIZE - OUTLINE_THICKNESS + t, py + dy, color)

        if (iso_x - 1, iso_y) in isoler: # gauche
            for dy in range(CELL_SIZE - OUTLINE_THICKNESS):
                for t in range(OUTLINE_THICKNESS + 1):
                    self.put_pixel(px - t, py + dy, color)

        if (iso_x, iso_y + 1) in isoler: # bas
            for dx in range(CELL_SIZE - OUTLINE_THICKNESS):
                for t in range(OUTLINE_THICKNESS + 1):
                    self.put_pixel(px + dx, py + CELL_SIZE - OUTLINE_THICKNESS + t, color)

        if (iso_x, iso_y - 1) in isoler: # haut
            for dx in range(CELL_SIZE - OUTLINE_THICKNESS):
                for t in range(OUTLINE_THICKNESS + 1):
                    self.put_pixel(px + dx, py - t, color)

    # def clear_img(self):
    #     black = 0x00000000
    #     for i in range(len(self.data)):
    #         self.data[i] = 0

    def clear_img(self):
        black = 0xFF000000
        for y in range(self.ROWS):
            for x in range(self.COLS):
                self.put_pixel(x, y, black)

    def render(
        self,
        all_cell: list[Cell],
        color: int,
        ) -> None:
        from a_maze_ing import CELL_SIZE, OUTLINE_THICKNESS
        for c in all_cell:

            x0 = c.x * CELL_SIZE
            y0 = c.y * CELL_SIZE

            if c.wall[0]:
                self.draw_line_h(x0, y0, CELL_SIZE + OUTLINE_THICKNESS, color, OUTLINE_THICKNESS)
            if c.wall[1]:
                self.draw_line_v(x0 + CELL_SIZE, y0, CELL_SIZE + OUTLINE_THICKNESS, color, OUTLINE_THICKNESS)
            if c.wall[2]:
                self.draw_line_h(x0, y0 + CELL_SIZE, CELL_SIZE + OUTLINE_THICKNESS, color, OUTLINE_THICKNESS)
            if c.wall[3]:
                self.draw_line_v(x0, y0, CELL_SIZE + OUTLINE_THICKNESS, color, OUTLINE_THICKNESS)

        self.mlx.mlx_put_image_to_window(self.mlx_ptr, self.win, self.img, 15, 15)


    def draw_cell(
        self,
        cell: Cell,
        color: int,
        ) -> None:
        from a_maze_ing import CELL_SIZE, OUTLINE_THICKNESS
        x0 = cell.x * CELL_SIZE
        y0 = cell.y * CELL_SIZE

        if cell.wall[0]:
            self.draw_line_h(x0, y0, CELL_SIZE + OUTLINE_THICKNESS, color, OUTLINE_THICKNESS)
        if cell.wall[1]:
            self.draw_line_v(x0 + CELL_SIZE, y0, CELL_SIZE + OUTLINE_THICKNESS, color, OUTLINE_THICKNESS)
        if cell.wall[2]:
            self.draw_line_h(x0, y0 + CELL_SIZE, CELL_SIZE + OUTLINE_THICKNESS, color, OUTLINE_THICKNESS)
        if cell.wall[3]:
            self.draw_line_v(x0, y0, CELL_SIZE + OUTLINE_THICKNESS, color, OUTLINE_THICKNESS)
