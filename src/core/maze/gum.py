import pygame
import random
from typing import List

from src.core.maze.cell import Cell
from src.core.maze.maze_core import MazeCore
from src.paths import asset


class Gum:
    """Place and draw the pac-gums and super pac-gums on the maze."""

    def __init__(self, screen: pygame.Surface, maze: MazeCore) -> None:
        """Load the gum images and store the maze dimensions.

        Args:
            screen: The surface used for drawing.
            maze: The maze object, used for its width (w) and height (h).
        """
        self.gum_photo: pygame.Surface = pygame.image.load(
            asset("gum/pacgum_12.png")
        )
        self.super_gum_photo: pygame.Surface = pygame.image.load(
            asset("gum/superpacgum_24.png")
        )
        self.screen: pygame.Surface = screen
        self.rows: int = maze.h
        self.colomns: int = maze.w
        self.selected_cells: List[Cell] = []
        self.corner_cells: List[Cell] = []
        self.how_many_gums: int = 80
        self.still_gums: bool = False

    def putting_gums(self) -> None:
        """Draw the remaining gums and super gums on the screen."""
        self.still_gums = False
        for cell in self.selected_cells:
            if cell.has_gum:
                px_x, px_y = cell.center_item(12)
                self.screen.blit(self.gum_photo, (px_x, px_y))
                self.still_gums = True

        for ce in self.corner_cells:
            if ce.has_superpacgum:
                px_x, px_y = ce.center_item(26)
                self.screen.blit(self.super_gum_photo, (px_x, px_y))

    def valid_cells(self, grid: List[List[Cell]], count_gums: int) -> None:
        """Choose the cells that will hold gums and super gums.

        Args:
            grid: The 2D list of Cell objects of the maze.
            count_gums: The number of normal gums to place.
        """
        self.how_many_gums = count_gums
        valid_cells: List[Cell] = []
        corner_cells: List[Cell] = []
        for row in range(0, self.rows):
            for colomn in range(0, self.colomns):
                cell: Cell = grid[row][colomn]
                if (
                    (row == 0 and colomn == 0)
                    or (row == 0 and colomn == self.colomns - 1)
                    or (colomn == 0 and row == self.rows - 1)
                    or (colomn == self.colomns - 1 and row == self.rows - 1)
                ):
                    cell.has_superpacgum = True
                    corner_cells.append(cell)
                elif cell.is_42:
                    continue
                else:
                    valid_cells.append(cell)
        number_of_gums: int = self.how_many_gums
        self.corner_cells = corner_cells
        self.selected_cells = random.sample(valid_cells, number_of_gums)
        for row in range(0, self.rows):
            for colomn in range(0, self.colomns):
                cell = grid[row][colomn]

                if cell not in self.selected_cells or (
                    row == self.rows // 2 or colomn == self.colomns // 2
                ):
                    cell.has_gum = False
