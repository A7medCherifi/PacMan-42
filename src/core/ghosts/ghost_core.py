from datetime import datetime
from typing import List, Tuple, Optional

from src.core.ghosts.ghost import Ghost
from src.core.ghosts.pathfinder import PathFinder
from src.core.maze.cell import Cell


class GhostCore(Ghost):
    """Core ghost logic: creation, movement, death and respawn."""

    def __init__(self, cell_space: int) -> None:
        """Initialize the ghost core.

        Args:
            cell_space: Size of the inside of a cell in pixels.
        """
        super().__init__()

        self.cell_space: int = cell_space
        self.path_finder: PathFinder = PathFinder()
        self.grid: List[List[Cell]] = []

    def ghost_died_time(self, ghost: Ghost) -> int:
        """Check if at least one second passed since the ghost died.

        Args:
            ghost: The ghost to check.

        Returns:
            int: 1 if one second or more has passed, 0 otherwise.
        """
        now: datetime = datetime.now()
        died_time: Optional[datetime] = ghost.died_time

        if died_time is not None and \
           (now - died_time).total_seconds() >= 1:
            return 1
        return 0

    def assign_move(
        self,
        ghosts: List[Ghost],
        pacman_position: Cell,
        pacman_pixels: Tuple[int, int],
    ) -> None:
        """Assign the next cell or the next frame to each ghost.

        Handles frozen ghosts, the died animation and respawn, the
        runaway mode and picks a path depending on the ghost id.

        Args:
            ghosts: The ghosts list to move.
            pacman_position: The cell where Pac-Man is.
            pacman_pixels: The (x, y) pixel position of Pac-Man.
        """
        for ghost in ghosts:
            if ghost.died:
                ghost.died = False

            if ghost.freeze:
                continue

            if ghost.died_animation:
                if self.ghost_died_time(ghost):
                    self.respown_ghost(ghost)
                continue

            if ghost.runaway:
                if self.check_if_died(ghost, pacman_pixels):
                    ghost.died = True
                    ghost.died_animation = True
                    ghost.died_time = datetime.now()
                    continue

            if not ghost.target_frame:
                if ghost.runaway:
                    path: List[Cell] = self.path_finder.get_longest_path(
                        ghost, pacman_position, self.grid
                    )

                elif ghost.id in [1, 4]:
                    path = self.path_finder.get_shortest_path(
                        ghost, pacman_position, self.grid
                    )

                elif ghost.id in [2, 3]:
                    path = self.path_finder.get_random_path(
                        ghost, pacman_position, self.grid
                    )

                if not path:
                    continue

                next_cell: Cell = path[0]
                ghost.direction = self._get_direction(
                    ghost.current_position, next_cell
                )
                ghost.current_position = next_cell
                ghost.target_frame = self.__get_target_frame(next_cell)

            elif ghost.next_frame == ghost.target_frame:
                ghost.target_frame = tuple()
                continue

            # This so the ghost can move by frames, Adds animation
            ghost.next_frame = self.__get_next_frame(ghost)

    def create_ghosts(self, grid: List[List[Cell]]) -> List[Ghost]:
        """Create 4 ghosts on the corners of the maze.

        Args:
            grid: The 2D list of Cell objects of the maze.

        Returns:
            List[Ghost]: The four created ghosts.
        """
        self.grid = grid
        ghost1: Ghost = Ghost()
        ghost2: Ghost = Ghost()
        ghost3: Ghost = Ghost()
        ghost4: Ghost = Ghost()

        ghost1.start_position = ghost1.current_position = self.grid[0][0]
        ghost1.id = 1
        ghost1.speed = 3
        ghost2.start_position = ghost2.current_position = self.grid[0][-1]
        ghost2.id = 2
        ghost2.speed = 2
        ghost3.start_position = ghost3.current_position = self.grid[-1][0]
        ghost3.id = 3
        ghost3.speed = 3
        ghost4.start_position = ghost4.current_position = self.grid[-1][-1]
        ghost4.id = 4
        ghost4.speed = 2

        return [ghost1, ghost2, ghost3, ghost4]

    def check_if_died(
        self, ghost: Ghost, pacman_pixels: Tuple[int, int]
    ) -> bool:
        """Check if the ghost touches Pac-Man.

        Args:
            ghost: The ghost to check.
            pacman_pixels: The (x, y) pixel position of Pac-Man.

        Returns:
            bool: True if the ghost and Pac-Man overlap, False otherwise.
        """
        current_x, current_y = ghost.next_frame
        pacman_x, pacman_y = pacman_pixels
        hit: int = 36 - 10

        touch_x: bool = pacman_x - hit < current_x < pacman_x + hit
        touch_y: bool = pacman_y - hit < current_y < pacman_y + hit

        if touch_x and touch_y:
            return True

        return False

    def respown_ghost(self, ghost: Ghost) -> None:
        """Send a dead ghost back to its start position.

        Args:
            ghost: The ghost to respawn.
        """
        ghost.died_animation = False
        ghost.current_position = ghost.start_position
        ghost.next_frame = ghost.start_position.center_item(36)
        ghost.target_frame = tuple()
        ghost.direction = "bottom"

    def _get_direction(
        self, current_position: Cell, next_position: Cell
    ) -> Optional[str]:
        """Get the direction of the next move of the ghost.

        Args:
            current_position: The cell where the ghost is.
            next_position: The cell the ghost moves to.

        Returns:
            str: string of the direction.
        """
        start_x, start_y = current_position.coordinates
        next_x, next_y = next_position.coordinates

        if start_x > next_x:
            return "left"
        if start_x < next_x:
            return "right"
        if start_y > next_y:
            return "top"
        if start_y < next_y:
            return "bottom"
        return "bottom"

    def __get_target_frame(self, cell: Cell) -> Tuple[int, int]:
        """Get the target cell position on the maze in pixels.

        Args:
            cell: The target cell.

        Returns:
            tuple: The (x, y) pixel where the ghost should be drawn.
        """
        position_x, position_y = cell.center_item(36)
        return (position_x, position_y)

    def __get_next_frame(self, ghost: Ghost) -> Optional[Tuple[int, int]]:
        """Get the next pixel position of the ghost to its target.

        To add the animation, the ghost moves (speed frames) each time
        so the movement looks smooth.

        Args:
            ghost: The ghost to move.

        Returns:
            tuple: The new (x, y) pixel position of the ghost.
        """
        position_x, position_y = ghost.next_frame
        target_x, target_y = ghost.target_frame

        if ghost.direction == "top":
            position_y = self.__move_negative_frames(
                ghost, position_y, target_y
            )

        elif ghost.direction == "right":
            position_x = self.__move_positive_frames(
                ghost, position_x, target_x
            )

        elif ghost.direction == "bottom":
            position_y = self.__move_positive_frames(
                ghost, position_y, target_y
            )

        elif ghost.direction == "left":
            position_x = self.__move_negative_frames(
                ghost, position_x, target_x
            )

        return (position_x, position_y)

    def __move_positive_frames(
        self, ghost: Ghost, position: int, target: int
    ) -> int:
        """Move forward by adding (speed frames) without passing the target.

        Args:
            ghost: The ghost, used for its speed.
            position: The current pixel position on one axis.
            target: The target pixel position on the same axis.

        Returns:
            int: The new pixel position.
        """
        if position + ghost.speed > target:
            position = target
        else:
            position += ghost.speed
        return position

    def __move_negative_frames(
        self, ghost: Ghost, position: int, target: int
    ) -> int:
        """Moving backward (speed frames) without passing the target.

        Args:
            ghost: The ghost, used for its speed.
            position: The current pixel position on one axis.
            target: The target pixel position on the same axis.

        Returns:
            int: The new pixel position.
        """
        if position - ghost.speed < target:
            position = target
        else:
            position -= ghost.speed
        return position
