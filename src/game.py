from src.core.player.player import Player
from src.ui.maze.maze_ui import MazeUI
from src.ui.ghosts.ghost_ui import GhostUI
from src.core.maze.gum import Gum
from src.states import KeyState
from src.core.gamestats.gamestats import GameStats
from src.core import Parsing
from typing import Any, List
from src.core.maze.cell import Cell
import time
import pygame


class Game:
    def __init__(self, screen: pygame.Surface, config: Any) -> None:
        self.screen = screen
        self.maze = MazeUI(15, 15, screen)
        self.ghosts = GhostUI(screen, self.maze.cell_space)
        self.grid: List[List[Cell]] = []
        self.gum = Gum(screen, self.maze)
        self.parsing = Parsing(config).parse_config()
        self.player = Player(self.maze, self.gum, self.parsing)
        self.max_level = 10
        self.current_level = 1
        self.game_stats = GameStats(self.maze, screen, self.parsing)
        self.pause_start: int | float = 0
        self.score = 0
        self.lives: int | float = 3
        self.live_score: int = 0
        self.cheat_mode: bool = False

    def build_maze(self) -> None:
        if self.current_level == 1:
            self.game_stats.start_time = time.time()
            self.maze.maze_resize(15, 15, seed=self.parsing.seed)
            self.gum = Gum(self.screen, self.maze)
            self.player = Player(self.maze, self.gum, self.parsing)
            count_gums = 70

        elif self.current_level == 2:
            self.game_stats.start_time = time.time()
            self.maze.maze_resize(17, 17)
            self.gum = Gum(self.screen, self.maze)
            self.live_score += self.player.score
            self.player = Player(self.maze, self.gum, self.parsing)
            count_gums = 80

        elif self.current_level >= 3:
            self.game_stats.start_time = time.time()
            self.maze.maze_resize(17, 19)
            self.gum = Gum(self.screen, self.maze)
            self.live_score += self.player.score
            self.player = Player(self.maze, self.gum, self.parsing)

            if self.current_level == 3:
                self.game_stats.start_time = time.time()
                count_gums = 100
            elif self.current_level == 4:
                self.game_stats.start_time = time.time()
                count_gums = 140
            elif self.current_level == 5:
                self.game_stats.start_time = time.time()
                count_gums = 160
            elif self.current_level == 6:
                self.game_stats.start_time = time.time()
                count_gums = 190
            elif self.current_level == 7:
                self.game_stats.start_time = time.time()
                count_gums = 225
            elif self.current_level == 8:
                self.game_stats.start_time = time.time()
                count_gums = 250
            elif self.current_level == 9:
                self.game_stats.start_time = time.time()
                count_gums = 280
            elif self.current_level == 10:
                self.game_stats.start_time = time.time()
                count_gums = 300

        self.maze.run_maze(with_grid=True)
        self.grid = self.maze.grid
        self.ghosts.add_ghosts(self.maze.grid)
        self.gum.valid_cells(self.grid, count_gums)

    def pac_man(self, key_state: KeyState) -> int:
        if key_state == KeyState.PAUSE:
            if self.pause_start == 0:
                self.pause_start = time.time()
        elif self.pause_start != 0:
            d = time.time() - self.pause_start
            self.pause_start = 0
            self.game_stats.start_time += d
            if self.player.pacman_has_supergum:
                self.player.pacgum_time += d
            if self.player.is_pacman_death:
                self.player.death_time += d
        else:
            self.maze.run_maze()

            self.lives = self.player.check_if_pacman_died(
                self.ghosts.ghosts, self.lives
            )
            self.player.play_pac_man(
                key_state,
                self.ghosts.ghosts,
                self.cheat_mode
            )

            self.game_stats.blitting_score_live(
                self.lives,
                self.current_level,
                self.live_score + self.player.score,
                self.player.pacgum_time,
                self.player.pacman_has_supergum,
            )

            self.gum.putting_gums(self.grid)

            if self.lives == 0 or self.game_stats.tim == 0:
                self.score += self.player.score
                print("YOU LOSE !")
                self.current_level = 1
                return -1

            if not self.gum.still_gums or key_state == KeyState.LEVEL_UP:
                self.score += self.player.score
                if self.current_level < self.max_level:
                    self.game_stats.start_time = time.time()
                    self.current_level += 1
                    self.cheat_mode = False
                    self.build_maze()

                else:
                    print("YOU WIN !")
                    self.current_level = 1
                    return 1

            pacman_position = self.player.get_pacman_position()
            pacman_pixel = (self.player.pacman_px_x, self.player.pacman_px_y)
            self.ghosts.move_ghosts(pacman_position, pacman_pixel)

        return 0
