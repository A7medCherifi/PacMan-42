from src.ui.player.player_ui import Player
from src.ui.maze.maze_ui import MazeUI
from src.ui.ghosts.ghost_ui import GhostUI
from src.core.maze.gum import Gum
from src.states import KeyState


class Game:
    def __init__(self, width, height, screen):
        self.screen = screen
        self.maze = MazeUI(width, height, screen)
        self.ghosts = GhostUI(self.maze.cell_space)
        self.grid = []
        self.gum = Gum(screen, self.maze)
        self.player = Player(self.maze, self.gum)
        self.max_level = 10
        self.current_level = 1

    def build_maze(self):
        if self.current_level == 1:
            self.maze.maze_resize(15, 15)
            self.player = Player(self.maze, self.gum)
            self.gum = Gum(self.screen, self.maze)
            count_gums = 50

        elif self.current_level == 2:
            self.maze.maze_resize(17, 17)
            self.player = Player(self.maze, self.gum)
            self.gum = Gum(self.screen, self.maze)
            count_gums = 70

        elif self.current_level >= 3:
            self.maze.maze_resize(17, 19)
            self.player = Player(self.maze, self.gum)
            self.gum = Gum(self.screen, self.maze)

            if self.current_level == 3:
                count_gums = 80
            elif self.current_level == 4:
                count_gums = 110
            elif self.current_level == 5:
                count_gums = 160
            elif self.current_level == 6:
                count_gums = 190
            elif self.current_level == 7:
                count_gums = 230
            elif self.current_level == 8:
                count_gums = 260
            elif self.current_level == 9:
                count_gums = 290
            elif self.current_level == 10:
                count_gums = 320

        self.maze.run_maze(with_grid=True)
        self.grid = self.maze.grid
        self.ghosts.add_ghosts(self.screen, self.maze.grid)
        self.gum.valid_cells(self.grid, count_gums)

    def pac_man(self, key_state, image_id):
        self.maze.run_maze()
        self.gum.putting_gums(self.grid)
        if not self.gum.still_gums or key_state == KeyState.LEVEL_UP:
            if self.current_level < self.max_level:
                self.current_level += 1
                self.build_maze()

            else:
                print("YOU WIN YaaaY!")
                self.current_level = 1
                return 1

        self.player.play_pac_man(key_state)
        pacman_position = self.player.get_pacman_position()
        pacman_pixel = (self.player.pacman_px_x, self.player.pacman_px_y)
        if key_state == KeyState.FREEZ:
            self.ghosts.move_ghosts(image_id, pacman_position, pacman_pixel, freez=True)
        elif key_state == KeyState.NO_FREEZ:    
            self.ghosts.move_ghosts(image_id, pacman_position, pacman_pixel, freez=False)
        else:
            self.ghosts.move_ghosts(image_id, pacman_position, pacman_pixel, freez=None)
        return 0
