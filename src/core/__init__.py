"""Game logic: the rules of Pac-Man. Nothing is drawn here.

What goes here:
- config.py: read config.json, ignore comments, defaults, clean errors.
- maze.py: use the A-Maze-ing package and turn its maze into our grid.
- level.py: place pacgums, super-pacgums, ghosts and the player spawn.
- player.py: player position, movement, walls.
- ghost.py: ghost movement, chase and run away.
- game.py: score, lives, timer, levels, win / lose, pause.
- highscores.py: load and save the top 10.
- cheats.py: cheat mode.

Rule: never import pygame or anything from ui/ in this folder.
ui/ reads the values from here and draws them.
"""

from src.core.maze.maze_core import MazeCore
from src.core.maze.cell import Cell
from src.core.config.parsing import Parsing
from src.core.ghosts.ghost_core import GhostCore
from src.core.ghosts.ghost import Ghost

__all__ = [
    'Parsing',
    'Cell',
    'MazeCore',
    'GhostCore',
    'Ghost'
]
