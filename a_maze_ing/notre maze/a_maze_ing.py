#!/usr/bin/env python3
# ########################################################################### #
#   shebang: 1                                                                #
#                                                          :::      ::::::::  #
#   a_maze_ing.py                                        :+:      :+:    :+:  #
#                                                      +:+ +:+         +:+    #
#   By: raaron-v <raaron-v@student.42antananarivo.   +#+  +:+       +#+       #
#                                                  +#+#+#+#+#+   +#+          #
#   Created: 2026/05/15 13:29:11 by raaron-v            #+#    #+#            #
#   Updated: 2026/07/01 22:53:01 by raaron-v           ###   ########.fr      #
#                                                                             #
# ########################################################################### #

import sys
from mazegen import generated_maze_back, generated_maze_prim
from mazegen import create_all_cells, get_cell
from mazegen import isolated_cells
from mazegen import solver_back, solver_in_nesw
import random


CELL_SIZE = 20
OUTLINE_THICKNESS = 2
title = [

    " █████╗           ███╗   ███╗  █████╗ ███████╗███████╗          ██╗███╗   ██╗ ██████╗",
    "██╔══██╗          ████╗ ████║ ██╔══██╗╚══███╔╝██╔════╝          ██║████╗  ██║██╔════╝",
    "███████║  █████╗  ██╔████╔██║ ███████║  ███╔╝ █████╗    █████╗  ██║██╔██╗ ██║██║  ███╗",
    "██╔══██║  ╚════╝  ██║╚██╔╝██║ ██╔══██║ ███╔╝  ██╔══╝    ╚════╝  ██║██║╚██╗██║██║   ██║",
    "██║  ██║          ██║ ╚═╝ ██║ ██║  ██║███████╗███████╗          ██║██║ ╚████║╚██████╔╝",
    "╚═╝  ╚═╝          ╚═╝     ╚═╝ ╚═╝  ╚═╝╚══════╝╚══════╝          ╚═╝╚═╝  ╚═══╝ ╚═════╝",
    "",
    "",
    "                               ──『 TEAM OTAKU 』──",
    "                          mramaros      &&      raaron-v",
]


def read_config(the_file: str) -> list:
    """
    Lire le fichier de configuration et retourner les lignes (sans \n).
    Les lignes commentées (après '#') sont conservées ici mais le traitement
    ultérieur ignore la partie commentée.
    """
    config = []
    with open(the_file, 'r') as res:
        for line in res:
            config.append(line.rstrip("\n"))
    return config


def input_the_congif_maze(the_file: str) -> list:
    """
    Alias historique utilisé ailleurs —
    retourne les lignes du fichier de config.
    """

    return read_config(the_file)


def take_config(argv: str) -> dict:
    """
    Prendre les configurations à partir du fichier
    et les retourner dans un dictionnaire.

    Les lignes commentées (après '#') sont ignorées.
    Chaque ligne doit être au format "KEY=VALUE",
    sinon une exception est levée.
    """
    config = read_config(argv)
    true_config = []
    the_dict = {}
    for tmp in config:
        i = 0
        while i < len(tmp):
            if tmp[i] == "#":
                break
            i += 1
        true_config.append(tmp[:i])

    # enleve les chaine vide
    only_not_vide = []
    for ch in true_config:
        if len(ch) != 0:
            only_not_vide.append(ch)

    true_config = only_not_vide
    for tmp in true_config:
        occurence = 0
        for ch in tmp:
            if ch == "=":
                occurence += 1

        if occurence != 1:
            raise SyntaxError(
                "There is a small syntax error in your configuration file, "
                f"here {tmp}"
                )

    # Parse key/value pairs into the_dict
    for tmp in true_config:
        name, content = tmp.split("=", 1)
        the_dict[name] = content

    # verifie si ils sont bien synatax
    for one, two in the_dict.items():
        if len(one) == 0 or len(two) == 0:
            raise SyntaxError(
                f"that syntax key = '{one}' or/and value = '{two}'"
                " is incorrect."
                )

    return the_dict


if __name__ == "__main__":
    try:
        COLS = 0
        ROWS = 0
        list_color = [
            0xFF00FFFF,
            0xFFFFFF00,
            0xFF0000FF,
            0xFF87CEEB,
            0xFFFFA500
            ]
        color = random.choice(list_color)
        color_iso = random.choice(list_color)

        the_dict = take_config(sys.argv[1])

        if "WIDTH" in the_dict and "HEIGHT" in the_dict:
            WIDTH = int(the_dict["WIDTH"])
            HEIGHT = int(the_dict["HEIGHT"])
            COLS = WIDTH * CELL_SIZE + OUTLINE_THICKNESS
            ROWS = HEIGHT * CELL_SIZE + OUTLINE_THICKNESS
            if WIDTH < 9 or HEIGHT < 7:
                raise ValueError(
                    "The WIDTH or HEIGHT you provided is too small to create a maze."
                    "\n(Note: WIDTH >= 9 and HEIGHT >= 7)")
        else:
            raise ValueError(
                "The WIDTH or HEIGHT configurations do not exist.")

        if "ENTRY" in the_dict and "EXIT" in the_dict:
            tmp_ent_x, tmp_ent_y = the_dict["ENTRY"].split(",", 1)
            tmp_int_ent_x = int(tmp_ent_x)
            tmp_int_ent_y= int(tmp_ent_y)
            ENTRY_X = tmp_int_ent_x * CELL_SIZE + OUTLINE_THICKNESS
            ENTRY_Y = tmp_int_ent_y * CELL_SIZE + OUTLINE_THICKNESS

            tmp_exi_x, tmp_exi_y = the_dict["EXIT"].split(",", 1)
            tmp_int_exi_x = int(tmp_exi_x)
            tmp_int_exi_y= int(tmp_exi_y)
            EXIT_X = tmp_int_exi_x * CELL_SIZE + OUTLINE_THICKNESS
            EXIT_Y = tmp_int_exi_y * CELL_SIZE + OUTLINE_THICKNESS

            if (tmp_int_ent_x, tmp_int_ent_y) in isolated_cells(WIDTH, HEIGHT):
                raise ValueError(
                    "The ENTRY point is located in one of the isolated cells"
                    "\nThis action is impossible because the isolated cells "
                    "are and will always remain closed")
            if (tmp_int_exi_x, tmp_int_exi_y) in isolated_cells(WIDTH, HEIGHT):
                raise ValueError(
                    "The EXIT point is located in one of the isolated cells"
                    "\nThis action is impossible because the isolated cells "
                    "are and will always remain closed")
        else:
            raise ValueError(
                "The ENTRY or EXIT configurations do not exist.")

        if tmp_int_ent_x < 0 or tmp_int_ent_x >= WIDTH:
            raise ValueError(
                f"The x-coordinate of ENTRY that you provided = {tmp_int_ent_x} is outside the field (Matrix)."
                "\nNote:\n      x >= 0 and x < WIDTH")
        elif tmp_int_ent_y < 0 or tmp_int_ent_y >= WIDTH:
            raise ValueError(
                f"The x-coordinate of ENTRY that you provided = {tmp_int_ent_y} is outside the field (Matrix)."
                "\nNote:\n      y >= 0 and y < WIDTH")

        if tmp_int_exi_x < 0 or tmp_int_exi_x >= WIDTH:
            raise ValueError(
                f"The x-coordinate of EXIT that you provided = {tmp_int_exi_x} is outside the field (Matrix)"
                "\nNote:\n      x >= 0 and x < WIDTH")
        elif tmp_int_exi_y < 0 or tmp_int_exi_y >= WIDTH:
            raise ValueError(
                f"The x-coordinate of EXIT that you provided = {tmp_int_exi_y} is outside the field (Matrix)."
                "\nNote:\n      y >= 0 and y < WIDTH")

        if "Algo" in the_dict:
            Algo = the_dict["Algo"]
        else:
            raise ValueError("algorithm to use not defined (1 or 2)")

        if "Animation" in the_dict:
            Animation = the_dict["Animation"]
        else:
            raise ValueError("animation to use not defined (1 or 2)")

        all_cell = create_all_cells(WIDTH, HEIGHT)

        isolated = set()
        isolated: set = isolated_cells(WIDTH, HEIGHT)

        if Algo == "1":
            save_for_anime = generated_maze_back(all_cell, isolated,
                                                 WIDTH, HEIGHT)
        elif Algo == "2":
            save_for_anime = generated_maze_prim(all_cell, isolated,
                                                  WIDTH, HEIGHT)
        else:
            raise ValueError("This algorithm (or this algorithm reference) does not exist.")

        solver = solver_back(all_cell, WIDTH, ENTRY_X, ENTRY_Y,
                             EXIT_X, EXIT_Y, OUTLINE_THICKNESS,
                             CELL_SIZE)
        solver_size = len(solver)
        nesw = solver_in_nesw(solver)

        after_lines = []
        for y in range(HEIGHT):
            line = ""
            for x in range(WIDTH):
                line += get_cell(all_cell, x, y, WIDTH).hex_char()
            after_lines.append(line)

        try:
            '''
            La, il ecrit le resultat dans un fichier de sortie "OUTPUT_FILE".
            Si une exception se produit lors de l'écriture du fichier, elle est ignorée.
            '''
            with open(the_dict["OUTPUT_FILE"], "w") as out:
                for string in after_lines:
                    out.write(string + "\n")
                out.write("\n")
                out.write(tmp_ent_x + "," + tmp_ent_y + "\n")
                out.write(tmp_exi_x + "," + tmp_exi_y + "\n")
                for cha in nesw:
                    out.write(cha)
                out.write("\n")
        except Exception:
            pass
        # Try to open an MLX window showing the maze (optional)
        try:
            print("\n")
            for char in title:
                print(char)
            from mazegen import maze_mlx, anime

            my_window = maze_mlx(COLS, ROWS)
            already_printed = [False]
            my_window.mlx.mlx_loop_hook(
                my_window.mlx_ptr,
                lambda d: anime(
                    save_for_anime,
                    solver,
                    solver_size,
                    my_window,
                    all_cell,
                    isolated,
                    color,
                    color_iso,
                    list_color,
                    WIDTH,
                    HEIGHT,
                    ENTRY_X,
                    ENTRY_Y,
                    EXIT_X,
                    EXIT_Y,
                    COLS,
                    ROWS,
                    already_printed,
                    Animation),
                None
                )

            my_window.mlx.mlx_hook(
                    my_window.win,
                    33,
                    0,
                    lambda e: my_window.mlx.mlx_loop_exit(my_window.mlx_ptr),
                    None
                )
            my_window.mlx.mlx_loop(my_window.mlx_ptr)
        except Exception as e:
            print(f"MLX renderer not started: {e}")

    except ValueError as e:
        print(f"[WARNING] ValueError: {e}")
    except TypeError as e:
        print(f"[WARNING] A TypeError: {e}")
    except IndexError as e:
        print(f"[WARNING] A IndexError: {e}")
    except KeyError as e:
        print(f"[WARNING] A KeyError: {e}")
    except Exception as e:
        print(f"An error (Exception) has occurred:")
        print(e)
