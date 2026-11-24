import random
from typing import List, Dict, Optional

from src.core.maze.cell import Cell
from src.core.ghosts.ghost import Ghost


class PathFinder:
    """Find the paths the ghosts follow inside the maze."""

    def __init__(self) -> None:
        """Initialize the path finder with an empty grid."""
        self.grid: List[List[Cell]] = []

    def get_random_path(
        self, ghost: Ghost, target: Cell, grid: List[List[Cell]]
    ) -> List[Cell]:
        """Get a random neighbor cell for the ghost to move to.

        Args:
            ghost: The ghost to move.
            target: The cell where Pac-Man is.
            grid: The 2D list of Cell objects of the maze.

        Returns:
            list: A list with one random neighbor Cell, or an empty list
            if the ghost is already on the target.
        """
        self.grid = grid
        if ghost.id in [1, 3]:
            ghost.speed = 2
        else:
            ghost.speed = 1

        if target.coordinates == ghost.current_position.coordinates:
            return []

        neighbors: List[Cell] = self.__get_neighbors(ghost.current_position)
        next_position: Cell = random.choice(neighbors)
        return [next_position]

    def get_longest_path(
        self, ghost: Ghost, pacman_cell: Cell, grid: List[List[Cell]]
    ) -> List[Cell]:
        """Get the next cell that takes the ghost away from Pac-Man.

        If the ghost is far enough (more than 5 cells) it moves randomly,
        otherwise it picks the neighbor with the biggest distance.

        Args:
            ghost: The ghost that runs away.
            pacman_cell: The cell where Pac-Man is.
            grid: The 2D list of Cell objects of the maze.

        Returns:
            list: A list with the next Cell to move to.
        """
        self.grid = grid
        ghost.speed = 2

        distances_from_pac: Dict[Cell, int] = self.__get_pacman_distances(
            pacman_cell
        )
        ghost_neighbors: List[Cell] = self.__get_neighbors(
            ghost.current_position
        )

        ghost_cell: Cell = ghost.current_position
        if distances_from_pac[ghost_cell] > 5:
            next_position: Cell = random.choice(ghost_neighbors)
            return [next_position]

        next_position = ghost_neighbors[0]
        for neighbor in ghost_neighbors:
            if (
                distances_from_pac[neighbor]
                > distances_from_pac[next_position]
            ):
                next_position = neighbor

        return [next_position]

    def get_shortest_path(
        self, ghost: Ghost, target: Cell, grid: List[List[Cell]]
    ) -> List[Cell]:
        """Get the shortest path from the ghost to the target using BFS.

        Args:
            ghost: The ghost that chases.
            target: The cell where Pac-Man is.
            grid: The 2D list of Cell objects of the maze.

        Returns:
            list: The cells of the path (without the start cell), or an
            empty list if the ghost is on the target or no path exists.
        """
        self.grid = grid
        current: Cell = ghost.current_position
        if ghost.id in [1, 3]:
            ghost.speed = 2
        else:
            ghost.speed = 1

        visited: Dict[Cell, Optional[Cell]] = {current: None}
        queue: List[Cell] = [current]

        if target.coordinates == current.coordinates:
            return []

        while queue:
            current = queue.pop(0)

            neighbors: List[Cell] = self.__get_neighbors(current)
            for neighbor in neighbors:
                if neighbor in visited:
                    continue

                visited[neighbor] = current
                if neighbor.coordinates == target.coordinates:
                    return self.__get_valid_path(visited, target)

                queue.append(neighbor)
        return []

    def __get_valid_path(
        self, visited: Dict[Cell, Optional[Cell]], target: Cell
    ) -> List[Cell]:
        """Rebuild the path from the BFS parents dictionary.

        Args:
            visited: Maps each visited Cell to its parent Cell.
            target: The last cell of the path.

        Returns:
            list: The cells from the start to the target, without the
            start cell.
        """
        path: List[Cell] = []
        current: Optional[Cell] = target
        while current:
            path.append(current)
            current = visited[current]

        path.reverse()
        return path[1:]

    def __get_neighbors(self, current_cell: Cell) -> List[Cell]:
        """Get the neighbor cells that can be reached from a cell.

        Args:
            current_cell: The cell to get the neighbors of.

        Returns:
            list: The reachable neighbor Cells (no wall between them).
        """
        x, y = current_cell.coordinates

        neighbors: List[Cell] = []
        if y + 1 < len(self.grid):
            cell: Cell = self.grid[y + 1][x]
            if cell.walls["top"]:
                neighbors.append(cell)

        if x + 1 < len(self.grid[y]):
            cell = self.grid[y][x + 1]
            if cell.walls["left"]:
                neighbors.append(cell)

        if x - 1 >= 0:
            cell = self.grid[y][x - 1]
            if cell.walls["right"]:
                neighbors.append(cell)

        if y - 1 >= 0:
            cell = self.grid[y - 1][x]
            if cell.walls["bottom"]:
                neighbors.append(cell)

        return neighbors

    def __get_pacman_distances(self, pacman_cell: Cell) -> Dict[Cell, int]:
        """Get the distance of every reachable cell from Pac-Man using BFS.

        Args:
            pacman_cell: The cell where Pac-Man is.

        Returns:
            dict: Maps each reachable Cell to its distance from Pac-Man.
        """
        distances: Dict[Cell, int] = {pacman_cell: 0}
        queue: List[Cell] = [pacman_cell]

        while queue:
            current: Cell = queue.pop(0)

            neighbors: List[Cell] = self.__get_neighbors(current)
            for neighbor in neighbors:
                if neighbor in distances:
                    continue

                distances[neighbor] = distances[current] + 1
                queue.append(neighbor)

        return distances
