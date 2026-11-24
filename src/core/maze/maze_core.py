import pygame
from typing import Tuple, List
from pathlib import Path

from mazegenerator import MazeGenerator
from src.core.maze.cell import Cell
from src.paths import asset


class MazeCore(Cell):
    """Core maze logic: generation, size and position of the maze."""

    def __init__(self, width: int, height: int) -> None:
        """Generate a new maze with the given size.

        Args:
            width: Number of cells per row.
            height: Number of rows.
        """
        super().__init__()

        self.h: int = height
        self.w: int = width
        self.background_img: Path = asset("maze/maze_background.png")
        self.maze: List[List[int]] = MazeGenerator(size=(width, height)).maze

    def maze_resize(self, width: int, height: int, seed: int = 0) -> None:
        """Regenerate the maze with a new size and seed.

        Args:
            width: Number of cells per row.
            height: Number of rows.
            seed: Seed for the maze generator.
        """
        self.h = height
        self.w = width
        self.maze = MazeGenerator(size=(width, height), seed=seed).maze

    def _get_maze_size(self) -> Tuple[int, int]:
        """Get the maze size in pixels.

        Returns:
            tuple: The (width, height) of the whole maze in pixels.
        """
        width: int = (self.w * self.cell_size)
        height: int = (self.h * self.cell_size)
        return (width, height)

    def _get_start_maze_position(
        self, width: int, height: int
    ) -> Tuple[int, int]:
        """Get the start pixel of the maze so it is centered on screen.

        Args:
            width: Width of the maze in pixels.
            height: Height of the maze in pixels.

        Returns:
            tuple: The (x, y) pixel where the maze starts.
        """
        px_x: int = (1920 // 2) - width // 2 
        px_y: int = (1080 // 2) - height // 2

        return (px_x, px_y)

    def _load_game_background(self) -> pygame.Surface:
        """Load the game background image of the maze.

        Returns:
            background: The loaded background image.
        """
        background: pygame.Surface = pygame.image.load(self.background_img)
        return background
