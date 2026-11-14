from src.ui.player.player_ui import Player
from src.ui.maze.maze_ui import MazeUI
from src.ui.ghosts.ghost_ui import GhostUI
from src.core.maze.gum import Gum
from src.states import KeyState
from src.ui.live_ui import GameStats
from src.core import Parsing


class Game:
    def __init__(self, width, height, screen, config):
        self.screen = screen
        self.maze = MazeUI(width, height, screen)
        self.ghosts = GhostUI(self.maze.cell_space)
        self.grid = []
        self.gum = Gum(screen, self.maze)
        self.player = Player(self.maze, self.gum)
        self.parsing = Parsing(config).parse_config()
        self.game_stats = GameStats(self.maze, screen)
        self.max_level = 10
        self.current_level = 1
        self.lives = 3
        self.score = 0

    def build_maze(self):
        if self.current_level == 1:
            self.maze.maze_resize(15, 15, seed=self.parsing.seed)
            self.player = Player(self.maze, self.gum)
            self.gum = Gum(self.screen, self.maze)
            count_gums = 70

        elif self.current_level == 2:
            self.maze.maze_resize(17, 17)
            self.player = Player(self.maze, self.gum)
            self.gum = Gum(self.screen, self.maze)
            count_gums = 80

        elif self.current_level >= 3:
            self.maze.maze_resize(17, 19)
            self.player = Player(self.maze, self.gum)
            self.gum = Gum(self.screen, self.maze)

            if self.current_level == 3:
                count_gums = 100
            elif self.current_level == 4:
                count_gums = 140
            elif self.current_level == 5:
                count_gums = 160
            elif self.current_level == 6:
                count_gums = 190
            elif self.current_level == 7:
                count_gums = 225
            elif self.current_level == 8:
                count_gums = 250
            elif self.current_level == 9:
                count_gums = 280
            elif self.current_level == 10:
                count_gums = 300

        self.maze.run_maze(with_grid=True)
        self.grid = self.maze.grid
        self.ghosts.add_ghosts(self.screen, self.maze.grid)
        self.gum.valid_cells(self.grid, count_gums)

    def pac_man(self, key_state, image_id):
        self.maze.run_maze()
        #self.game_stats.get_start_score()
        self.gum.putting_gums(self.grid)
        print(self.score)
        if not self.gum.still_gums:
            print("g", self.player.lives) 
            # print("h")
            self.score += self.player.score
            if key_state == KeyState.LEVEL_UP:
                if self.current_level < self.max_level:
                    self.current_level += 1
                    self.build_maze()

        if self.player.lives == 0:
            print("YOU LOSE !")
            self.current_level = 1
            return -1

        elif self.current_level == 10:
            print("YOU WIN !")
            self.current_level = 1
            return 1
        

            # else:
            #     print("YOU WIN !")
            #     self.current_level = 1
            #     return 1
        # if self.player.is_pacman_death == True:
        #     self.lives -= 1
        #     print('h', self.lives)
        self.player.play_pac_man(key_state, self.ghosts.ghosts)
        self.game_stats.blitting_score_live(self.player.lives)
        pacman_position = self.player.get_pacman_position()
        pacman_pixel = (self.player.pacman_px_x, self.player.pacman_px_y)

        self.ghosts.move_ghosts(image_id, pacman_position, pacman_pixel)
        return 0
