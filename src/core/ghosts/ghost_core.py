import random
from typing import List

from src.core.ghosts.ghost import Ghost


class GhostCore(Ghost):
    def __init__(self, cell_space):
        self.grid = []
        self.speed = cell_space // 16

    def assign_move(self, ghosts: List[Ghost]):
        """
            Assign next cell or next frame to ghosts each time you called 
            this function
        """
        for ghost in ghosts:
            if not ghost.target_frame:
                neightbors = self._get_ghost_neighbors(ghost.current_position)
                if neightbors:
                    next_cell = random.choice(neightbors)

                    ghost.direction = next_cell.direction
                    ghost.current_position = next_cell
                    ghost.target_frame = self.__get_target_frame(next_cell)

            elif ghost.next_frame == ghost.target_frame:
                ghost.target_frame = tuple()
                continue

            ghost.next_frame = self.__get_next_frame(ghost)

    def create_ghosts(self, grid) -> List[Ghost]:
        """Create 4 Ghosts on """
        self.grid = grid
        ghost1 = Ghost()
        ghost2 = Ghost()
        ghost3 = Ghost()
        ghost4 = Ghost()

        ghost1.start_position = ghost1.current_position = self.grid[0][0]
        ghost2.start_position = ghost2.current_position = self.grid[0][-1]
        ghost3.start_position = ghost3.current_position = self.grid[-1][0]
        ghost4.start_position = ghost4.current_position = self.grid[-1][-1]

        return [ghost1, ghost2, ghost3, ghost4]
    def respown_ghost(self, ghosts: List[Ghost]):
        """If ghost died, it goes back the start position"""
        for ghost in ghosts:
            ghost.current_position = ghost.start_position

    def get_current_position(self, ghost):
        """Function to track the ghost when following the pacman"""
        position_x, position_y = ghost.current_position.center_item(36)
        return (position_x, position_y)

    def _get_ghost_neighbors(self, current_cell):
        x, y = current_cell.x, current_cell.y

        neighbors = []
        if y + 1 < len(self.grid):
            cell = self.grid[y+1][x]
            if cell.walls['top']:
                cell.direction = 'bottom'
                neighbors.append(cell)

        if x + 1 < len(self.grid[y]):
            cell = self.grid[y][x+1]
            if cell.walls['left']:
                cell.direction = 'right'
                neighbors.append(cell)

        if x - 1 >= 0:
            cell = self.grid[y][x-1]
            if cell.walls['right']:
                cell.direction = 'left'
                neighbors.append(cell)
        
        if y - 1 >= 0:
            cell = self.grid[y-1][x]
            if cell.walls['bottom']:
                cell.direction = 'top'
                neighbors.append(cell)
                
        return neighbors

    def __get_target_frame(self, cell):
        """Get the target cell position on the maze"""
        position_x, position_y = cell.center_item(36)
        return (position_x, position_y)

    def __get_next_frame(self, ghost):
        """
            To add the animation, we move (speed frames) each time
            so the animation movements can be added
        """
        position_x, position_y = ghost.next_frame
        target_x, target_y = ghost.target_frame

        if ghost.direction == 'top':
            position_y = self.__move_negative_frames(position_y, target_y)
            return (position_x, position_y)

        if ghost.direction == 'right':
            position_x = self.__move_positive_frames(position_x, target_x)
            return (position_x, position_y)

        if ghost.direction == 'bottom':
            position_y = self.__move_positive_frames(position_y, target_y)
            return (position_x, position_y)

        if ghost.direction == 'left':
            position_x = self.__move_negative_frames(position_x, target_x)
            return (position_x, position_y)

    def __move_positive_frames(self, position, target):
        """Move from cell by adding (speed frames) to forward cell"""
        if position + self.speed > target:
            position = target
        else:
            position += self.speed
        return position

    def __move_negative_frames(self, position, target):
        """Move from cell by minus (speed frames) to backward cell"""
        if position - self.speed < target:
            position = target
        else:
            position -= self.speed
        return position
