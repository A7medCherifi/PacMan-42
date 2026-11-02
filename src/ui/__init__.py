"""Everything related to the UI design""""""Everything you see on the screen.

What goes here:
- renderer.py: the window and the images (load, resize).
- menu.py: main menu, its buttons and hover.
- game_view.py: the game window (background, maze, Pac-Man, ghosts, HUD).
- pause_menu.py: pause menu (resume / back to main menu).
- end_screen.py: game over and victory screens + name input.

Rule: no game rules here. ui/ only draws what core/ says
and passes the keys / clicks to it.
"""

from src.ui.maze.maze_ui import MazeUI
from src.ui.ghosts.ghost_ui import GhostUI
from src.ui.player.player_ui import Player

__all__ = ['MazeUI', 'GhostUI', 'Player']
