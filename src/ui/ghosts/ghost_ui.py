import pygame
from typing import List, Tuple, Optional

from src.core.ghosts.ghost import Ghost
from src.core.ghosts.ghost_core import GhostCore
from src.core.maze.cell import Cell
from datetime import datetime


class GhostUI(GhostCore):
    """Draw the ghosts on the screen and animate them."""

    def __init__(self, screen: pygame.Surface, cell_spcae: int) -> None:
        """Initialize the ghosts UI.

        Args:
            cell_spcae: Size of the inside of a cell in pixels.
        """
        super().__init__(cell_spcae)
        self.ghosts: List[Ghost] = []
        self.screen: pygame.Surface = screen

    def __get_ghost_image_id(self) -> int:
        """Get the ghost animation frame based on the current second.

        Returns:
            int: 0 on even seconds, 1 on odd seconds.
        """
        now: datetime = datetime.now()
        seconds: int = now.second
        if seconds % 2 == 0:
            return 0
        return 1

    def add_ghosts(self, grid: List[List[Cell]]) -> None:
        """Create the ghosts and add them to the corners of the maze.
        Called only once when the maze is built.

        Args:
            screen: The surface used for drawing.
            grid: The 2D list of Cell objects of the maze.
        """
        self.ghosts = self.create_ghosts(grid)
        self.add_ghosts_to_maze()
        # self.assign_move(self.ghosts, pacman_position)

    def add_ghosts_to_maze(self) -> None:
        """Draw the ghosts at their start position on the maze corners."""
        for ghost in self.ghosts:
            position_x, position_y = ghost.current_position.center_item(36)
            ghost.next_frame = (position_x, position_y)
            self.screen.blit(
                ghost.ghost_img["bottom"][0], (position_x, position_y)
            )

    def move_ghosts(
        self, pacman_position: Cell, pacman_pixels: Tuple[int, int]
    ) -> None:
        """Draw every ghost with its current image and move it.

        Args:
            pacman_position: The cell where Pac-Man is.
            pacman_pixels: The (x, y) pixel position of Pac-Man.
        """
        image_id: int = self.__get_ghost_image_id()
        for ghost in self.ghosts:

            direction: Optional[str] = ghost.direction
            if ghost.died_animation:
                self.screen.blit(ghost.died_img, ghost.next_frame)

            elif ghost.freeze and ghost.freeze_anm:
                self.screen.blit(ghost.freeze_img, ghost.next_frame)

            else:
                if direction:
                    self.screen.blit(
                        ghost.ghost_img[direction][image_id], ghost.next_frame
                    )

        self.assign_move(self.ghosts, pacman_position, pacman_pixels)
