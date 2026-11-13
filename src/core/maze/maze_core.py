from pathlib import Path
import pygame

from mazegenerator import MazeGenerator
from src.errors import MazeError
from src.core.maze.cell import Cell


class MazeCore(Cell):
    def __init__(self, width, height):
        super().__init__()

        self.h = height
        self.w = width
        self.background_img = 'assets/maze/maze_background.png'
        self.maze = MazeGenerator(size=(width, height)).maze

    def maze_resize(self, width, height, seed=0):
        self.h = height
        self.w = width
        self.maze = MazeGenerator(size=(width, height), seed=seed).maze

    def _get_maze_size(self):
        """Get the maze size in pixels"""
        width = self.w * self.cell_size    # Width of the whole maze in pixels
        height = self.h * self.cell_size   # Height of the whole maze in pixels
        return (width, height)

    def _get_start_maze_position(self, width, height):
        """Get the start pixel of the maze"""
        try:
            px_x = (1920 // 2) - width //2            # Start of the maze (Prosition X)
            px_y = (1080 // 2) - height // 2           # Start of the maze (Prosition Y)
        except ValueError:
            raise MazeError('Invalid width or height numbers!')

        return (px_x, px_y)

    def _get_pacman_size(self):
        """Get Pac-man size in Pixels"""
        pac_size = int(self.cell_space * 0.7)  # Pac-Man size to match the cell size
        return pac_size

    def _get_pacman_offset(self, pac_size):
        """Get the offset of Pac-man inside the cell"""
        offset: int = self.wall_size + (self.cell_space - pac_size) // 2   # Offeset of the pacman between walls
        return offset

    def _load_game_background(self):
        """Load the game background of the maze"""
        path = Path(self.background_img)
        if path.exists():
            background = pygame.image.load(path)
        else:
            raise MazeError('Invalid path of the Maze Background!')
        return background
