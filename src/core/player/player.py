import pygame
import time

from src.ui.player.player_ui import PlayerImages
from src.ui.maze.maze_ui import MazeUI
from src.core.ghosts.ghost import Ghost
from src.core.ghosts.ghost_core import GhostCore
from src.states import KeyState
from src.core.config.parsing import ValidConfig
from typing import List
from src.core.maze.cell import Cell


class Player:
    """Pac-Man's logic and drawing: movement, score, power and death.

    Position is kept as a cell (pacman_x, pacman_y) and as pixels
    (pacman_px_x, pacman_px_y). While moving between two cells, target
    counts the progress from 0 to 50.
    """
    def __init__(self, maze: MazeUI, parsing: ValidConfig) -> None:
        """Place Pac-Man in the middle of the maze with a clean state.

        Args:
            maze: The maze, used for the grid and the screen.
            parsing: The validated configuration (points per item).
        """

        self.photos = PlayerImages()

        self.maze = maze

        self.ghost_core = GhostCore(45)
        self.pacman_x = self.maze.w // 2
        self.pacman_y = self.maze.h // 2
        self.pacman_px_x = self.pacman_x * self.maze.cell_size + self.maze.px_x
        self.pacman_px_y = self.pacman_y * self.maze.cell_size + self.maze.px_y

        self.current_photo = self.photos.player_up_close
        self.direction = KeyState.NOTHING
        self.pacman_has_supergum = False
        self.target = 0
        self.score = 0
        self.is_pacman_death = False
        self.key = KeyState.NOTHING
        self.pacgum_time = 0.0
        self.death_time = 0.0
        self.game_data = parsing
        self.flag = False

    def __checking_target(self, position: int, x_or_y: str,
                          photos: List[pygame.Surface]) -> None:
        """Advance the movement to the next cell by one step.

        Each call moves Pac-Man a few pixels and picks the mouth frame
        from the progress in target. When target reaches 50, the cell
        changes and the progress goes back to 0.

        Args:
            position: 1 to move forward, -1 to move backward.
            x_or_y: "x" for a horizontal move, "y" for a vertical one.
            photos: The four mouth frames for the current direction.
        """
        if self.target == 0:
            self.current_photo = photos[0]
            self.target += 4
        elif 0 < self.target <= 15:
            self.current_photo = photos[1]
            if x_or_y == "y":
                self.pacman_px_y += self.target * position
            else:
                self.pacman_px_x += self.target * position
            self.target += 4
        elif 15 <= self.target < 30:
            self.current_photo = photos[2]
            if x_or_y == "y":
                self.pacman_px_y += self.target * position
            else:
                self.pacman_px_x += self.target * position
            self.target += 4

        elif 30 <= self.target < 50:
            self.current_photo = photos[3]
            if x_or_y == "y":
                self.pacman_px_y += self.target * position
            else:
                self.pacman_px_x += self.target * position
            self.target += 4

        elif self.target >= 50:
            if x_or_y == "y":
                self.pacman_y += position
            else:
                self.pacman_x += position
            self.current_photo = photos[0]
            current_cell = self.maze.grid[self.pacman_y][self.pacman_x]
            self.pacman_px_x, self.pacman_px_y = current_cell.center_item(36)
            self.target = 0

    def __changing_position(self) -> None:
        """Take one movement step in the current direction."""
        if self.direction == KeyState.RIGHT_KEY:
            self.__checking_target(
                1,
                "x",
                [
                    self.photos.player_right_close,
                    self.photos.player_right_small,
                    self.photos.player_right_half,
                    self.photos.player_right_wide,
                ],
            )

        elif self.direction == KeyState.LEFT_KEY:
            self.__checking_target(
                -1,
                "x",
                [
                    self.photos.player_left_close,
                    self.photos.player_left_small,
                    self.photos.player_left_half,
                    self.photos.player_left_wide,
                ],
            )

        elif self.direction == KeyState.UP_KEY:
            self.__checking_target(
                -1,
                "y",
                [
                    self.photos.player_up_close,
                    self.photos.player_up_small,
                    self.photos.player_up_half,
                    self.photos.player_up_wide,
                ],
            )
        elif self.direction == KeyState.DOWN_KEY:
            self.__checking_target(
                1,
                "y",
                [
                    self.photos.player_down_close,
                    self.photos.player_down_small,
                    self.photos.player_down_half,
                    self.photos.player_down_wide,
                ],
            )

    def __moving_up(self, current_cell: Cell) -> None:
        """Move up one step if the top wall is open, otherwise stay.

        Args:
            current_cell: The cell Pac-Man is standing in.
        """
        if current_cell.check_is_wall_open("top"):
            self.__changing_position()
        else:
            self.current_photo = self.photos.player_up_close
            self.pacman_px_x, self.pacman_px_y = current_cell.center_item(36)

    def __moving_down(self, current_cell: Cell) -> None:
        """Move down one step if the bottom wall is open, otherwise stay.

        Args:
            current_cell: The cell Pac-Man is standing in.
        """
        if current_cell.check_is_wall_open("bottom"):
            self.__changing_position()
        else:
            self.current_photo = self.photos.player_down_close
            self.pacman_px_x, self.pacman_px_y = current_cell.center_item(36)

    def __moving_left(self, current_cell: Cell) -> None:
        """Move left one step if the left wall is open, otherwise stay.

        Args:
            current_cell: The cell Pac-Man is standing in.
        """
        if current_cell.check_is_wall_open("left"):
            self.__changing_position()
        else:
            self.current_photo = self.photos.player_left_close
            self.pacman_px_x, self.pacman_px_y = current_cell.center_item(36)

    def __moving_right(self, current_cell: Cell) -> None:
        """Move right one step if the top wall is open, otherwise stay.

        Args:
            current_cell: The cell Pac-Man is standing in.
        """
        if current_cell.check_is_wall_open("right"):
            self.__changing_position()
        else:
            self.current_photo = self.photos.player_right_close
            self.pacman_px_x, self.pacman_px_y = current_cell.center_item(36)

    def get_pacman_position(self) -> Cell:
        """Return the cell Pac-Man is in."""
        position = self.maze.grid[self.pacman_y][self.pacman_x]
        return position

    def check_if_pacman_died(self, ghosts: List[Ghost],
                             lives: int | float) -> int | float:
        """Start the death sequence if a dangerous ghost touches Pac-Man.

        Ignores frozen ghosts, scared ghosts, and ghosts touching him
        while he is already dying.

        Args:
            ghosts: All the ghosts of the level.
            lives: The number of lives before this check.

        Returns:
            int | float: The lives left, one less if Pac-Man was hit.
        """
        for ghost in ghosts:
            pacman_pixels = self.pacman_px_x, self.pacman_px_y
            if ghost.freeze:
                continue
            if not ghost.runaway:
                if not self.is_pacman_death:
                    if self.ghost_core.check_if_died(ghost, pacman_pixels):
                        self.death_time = time.time()
                        self.is_pacman_death = True
                        lives -= 1
                        return lives
        return lives

    def __death_animation(self) -> None:
        """Show the death frame that matches the time since the hit.

        The animation lasts 2 seconds. After that, the death state ends.
        """
        if self.is_pacman_death:
            if time.time() - self.death_time <= 0.4:
                self.current_photo = self.photos.player_death1
            elif 0.4 < time.time() - self.death_time <= 0.8:
                self.current_photo = self.photos.player_death2
            elif 0.8 < time.time() - self.death_time <= 1.2:
                self.current_photo = self.photos.player_death3
            elif 1.2 < time.time() - self.death_time <= 1.6:
                self.current_photo = self.photos.player_death4
            elif 1.6 < time.time() - self.death_time <= 2:
                self.current_photo = self.photos.player_death5

        if time.time() - self.death_time > 2:
            self.is_pacman_death = False

    def __checking_deaths_superpacgum_events(self, key_state: KeyState,
                                             ghosts: List[Ghost],
                                             is_cheat_mode: bool) -> None:
        """Handle the ghost score, the 10 s power and the death sequence.

        Adds points for eaten ghosts, keeps the ghosts scared while the
        power lasts, and ends it after 10 seconds. While Pac-Man is
        dying, the ghosts freeze. When the animation ends, the ghosts go
        back to their corners and Pac-Man returns to the center.

        Args:
            key_state: The current key state from the engine.
            ghosts: All the ghosts of the level.
            is_cheat_mode: If True, the ghosts stay scared when the power
                ends (the cheat key is on).
        """

        self.key = key_state

        end_time = 0.0

        for ghost in ghosts:
            if ghost.died is True:
                self.score += self.game_data.points_per_ghost

            if self.pacman_has_supergum:
                ghost.runaway = True
                end_time = time.time()
            if end_time - self.pacgum_time >= 10:
                self.pacman_has_supergum = False
                if not is_cheat_mode:
                    ghost.runaway = False
                self.pacgum_time = 0.0

            if not ghost.runaway:
                if self.is_pacman_death:
                    self.direction = KeyState.NOTHING
                    self.__death_animation()
                    ghost.freeze = True
                    if not self.is_pacman_death:
                        for g in ghosts:
                            g.freeze = False
                            self.ghost_core.respown_ghost(g)

                        self.pacman_y = self.maze.h // 2
                        self.pacman_x = self.maze.w // 2
                        self.target = 0
                        self.key = KeyState.NOTHING
                        self.flag = True
                        self.current_photo = self.photos.player_up_close

    def __adding_gums_score(self) -> None:
        """Eat the gum or super gum in Pac-Man's cell and add the points.

        Eating a super gum starts the power timer.
        """
        current_cell = self.maze.grid[self.pacman_y][self.pacman_x]
        if current_cell.has_gum:
            current_cell.has_gum = False
            self.score += self.game_data.points_per_pacgum

        if current_cell.has_superpacgum:
            current_cell.has_superpacgum = False
            self.score += self.game_data.points_per_super_pacgum
            self.pacgum_time = time.time()
            self.pacman_has_supergum = True

    def __moving_pacmun(self, current_cell: Cell) -> None:
        """Move Pac-Man and draw him for this frame.

        He doesn't move while dying, or while waiting for a new key
        press after a respawn.

        Args:
            current_cell: The cell Pac-Man is standing in.
        """

        self.pacman_px_x, self.pacman_px_y = current_cell.center_item(36)
        if not self.flag:
            if not self.is_pacman_death:
                if self.target == 0:
                    self.direction = self.key
                if self.direction == KeyState.UP_KEY:

                    self.__moving_up(current_cell)
                elif self.direction == KeyState.DOWN_KEY:
                    self.__moving_down(current_cell)
                elif self.direction == KeyState.LEFT_KEY:
                    self.__moving_left(current_cell)
                elif self.direction == KeyState.RIGHT_KEY:
                    self.__moving_right(current_cell)
        self.maze.screen.blit(
            self.current_photo, (self.pacman_px_x, self.pacman_px_y)
        )

    def play_pac_man(self, key_state: KeyState, ghosts: List[Ghost],
                     is_cheat_mode: bool) -> None:
        """Run one frame of Pac-Man: events, gums, then movement and draw.

        Args:
            key_state: The current key state from the engine.
            ghosts: All the ghosts of the level.
            is_cheat_mode: If True, the ghosts stay scared when the power
                ends.
        """
        current_cell = self.maze.grid[self.pacman_y][self.pacman_x]
        self.__checking_deaths_superpacgum_events(key_state, ghosts,
                                                  is_cheat_mode)
        self.__adding_gums_score()
        self.__moving_pacmun(current_cell)
