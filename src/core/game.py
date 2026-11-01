
from src.ui.maze.player_ui import Player
from src.ui.maze.maze_ui import MazeUI

class Game:
    def __init__(self, width, height, screen):
        self.maze = MazeUI(width, height, screen)
        self.player = Player(self.maze)
        #self.ghost

    def pac_man(self, key_state):
        self.maze.run_maze()
        self.player.play_pac_man(key_state)