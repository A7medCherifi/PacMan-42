import pygame
from typing import List, Optional, Any, Tuple

from src.core.maze.maze_core import MazeCore
from src.core.maze.cell import Cell


class MazeUI(MazeCore):
    """Draw the maze on the screen and build its grid of cells."""

    def __init__(
        self, width: int, height: int, screen: pygame.Surface
    ) -> None:
        """Initialize the maze UI.

        Args:
            width: Number of cells per row.
            height: Number of rows.
            screen: The surface used for drawing.
        """
        super().__init__(width, height)

        self.screen: pygame.Surface = screen
        self.width, self.height = self._get_maze_size()
        self.background: pygame.Surface = self._load_game_background()
        self.px_x, self.px_y = self._get_start_maze_position(
            self.width, self.height
        )
        self.wall_color: Tuple[int, int, int] = (108, 76, 113)
        self.grid: List[List[Cell]] = []

    def run_maze(self, with_grid: bool = False) -> None:
        """Draw the game background and then the maze.

        Args:
            with_grid: If True, also rebuild the grid of
                Cell objects. Defaults to False.
        """
        self.screen.blit(self.background, (0, 0))
        self.draw_maze(with_grid)

    def draw_maze(self, with_grid: bool) -> None:
        """Draw the maze background and the walls of every cell.

        Args:
            with_grid: If True, rebuild self.grid with the
                Cell objects of the maze.
        """
        if with_grid:
            self.grid = []

        with pygame.PixelArray(self.screen) as px:
            self.__draw_background(px)  # Color the background of the maze

            for y in range(len(self.maze)):
                row: List[int] = self.maze[y]
                grid_row: List[Cell] = []
                for x in range(len(row)):
                    cell_hex: int = self.maze[y][x]
                    cell_obj: Optional[Cell] = self.__draw_cell_walls(
                        px, cell_hex, x, y, with_grid
                    )
                    if cell_obj:
                        grid_row.append(cell_obj)

                if with_grid:
                    self.grid.append(grid_row)

    def __draw_background(self, px: Any) -> None:
        """Draw the background of the maze only.

        Args:
            px: The pixel array of the screen.
        """
        dark_background_color: Tuple[int, int, int] = (31, 18, 35)
        self.width, self.height = self._get_maze_size()
        self.px_x, self.px_y = self._get_start_maze_position(
            self.width, self.height
        )
        px[
            self.px_x:self.width + self.px_x,
            self.px_y:self.height + self.px_y,
        ] = dark_background_color

    def __draw_cell_walls(
        self, px: Any, cell: int, x: int, y: int, with_grid: bool
    ) -> Optional[Cell]:
        """Draw the walls of one cell and create its Cell object.

        Args:
            px: The pixel array of the screen.
            cell: The hex value of the cell (bits for each wall).
            x: Column index of the cell.
            y: Row index of the cell.
            with_grid: If True, return the created Cell object.

        Returns:
            Cell or None: The Cell object if with_grid is True,
            else None.
        """
        cell_obj: Cell = Cell()

        thick: int = self.wall_size
        x_start: int = (
            x * self.cell_size
        ) + self.px_x  # Start X position of Wall
        y_start: int = (
            y * self.cell_size
        ) + self.px_y  # Start Y position of Wall
        x_end: int = x_start + self.cell_size  # End X position of Wall
        y_end: int = y_start + self.cell_size  # End y position of Wall

        cell_obj.y = y
        cell_obj.x = x
        cell_obj.start_x = x_start
        cell_obj.start_y = y_start
        cell_obj.end_x = x_end
        cell_obj.end_y = y_end
        cell_obj.coordinates = (x, y)

        if cell == 15:
            px[
                x_start + thick:x_end + thick,
                y_start + thick:y_end + thick,
            ] = (61, 28, 55)
            cell_obj.is_42 = True
            cell_obj.walls = {
                "top": False,
                "right": False,
                "bottom": False,
                "left": False,
            }

            if with_grid:
                return cell_obj
            return None

        if cell & 1:
            px[
                x_start:x_end, y_start:y_start + thick
            ] = self.wall_color  # Top Wall
            cell_obj.walls["top"] = False

        if cell & 2:
            px[
                x_end:x_end + thick, y_start:y_end + thick
            ] = self.wall_color  # Right Wall
            cell_obj.walls["right"] = False

        if cell & 4:
            px[
                x_start:x_end, y_end:y_end + thick
            ] = self.wall_color  # Bottom Wall
            cell_obj.walls["bottom"] = False

        if cell & 8:
            px[
                x_start:x_start + thick, y_start:y_end + thick
            ] = self.wall_color  # Left Wall
            cell_obj.walls["left"] = False

        if with_grid:
            return cell_obj
        return None
