from src.ui.player.player_ui import Player
from src.ui.maze.maze_ui import MazeUI
from src.ui.ghosts.ghost_ui import GhostUI
from src.core.maze.gum import Gum


class Game:
    def __init__(self, width, height, screen):
        self.screen = screen
        self.maze = MazeUI(width, height, screen)
        self.ghosts = GhostUI(self.maze.cell_space)
        self.grid = []
        self.gum = Gum(screen, width, height)
        self.player = Player(self.maze, self.gum)

    def build_maze(self):
        self.maze.run_maze(with_grid=True)
        self.grid = self.maze.grid
        self.ghosts.add_ghosts(self.screen, self.maze.grid)
        self.gum.valid_cells(self.grid)

    def pac_man(self, key_state, image_id):
        self.maze.run_maze()
        self.gum.putting_gums(self.grid)
        self.player.play_pac_man(key_state)
        pacman_position = self.player.get_pacman_position()
        pacman_pixel = (self.player.pacman_px_x, self.player.pacman_px_y)
        self.ghosts.move_ghosts(image_id, pacman_position, pacman_pixel)