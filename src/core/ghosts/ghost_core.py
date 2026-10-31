import random
from typing import List

from src.core.ghosts.ghost import Ghost


class GhostCore(Ghost):
    def __init__(self):
        self.grid = []

    def assign_move(self, ghosts: List[Ghost]):
        for ghost in ghosts:
            if not ghost.target_frame:
                neightbors = self.get_ghost_neighbors(ghost.current_position)
                if neightbors:
                    next_cell = random.choice(neightbors)
                    # self.move_to_next_cell(ghost, next_cell)
                    ghost.direction = next_cell.direction
                    ghost.current_position = next_cell
                    ghost.target_frame = self.get_target_frame(next_cell)
                    ghost.next_frame = self.get_next_frame(ghost, next_cell.speed)
            else:
                if ghost.next_frame == ghost.target_frame:
                    ghost.target_frame = tuple()
                else:
                    ghost.next_frame = self.get_next_frame(ghost, ghost.current_position.speed)

    def respown_ghost(self, ghosts: List[Ghost]):
        for ghost in ghosts:
            ghost.current_position = ghost.start_position

    def get_current_position(self, ghost):
        position_x, position_y = ghost.current_position.center_item(36)
        return (position_x, position_y)

    def get_next_position(self, ghost):
        position_x, position_y = ghost.next_position.center_item(36)
        return (position_x, position_y)

    def get_target_frame(self, cell):
        position_x, position_y = cell.center_item(36)
        return (position_x, position_y)

    def get_next_frame(self, ghost, speed):
        position_x, position_y = ghost.next_frame
        target_x, target_y = ghost.target_frame

        if ghost.direction == 'top':
            if position_y - speed < target_y:
                position_y = target_y
            else:
                position_y -= speed
            return (position_x, position_y)

        elif ghost.direction == 'right':
            if position_x + speed > target_x:
                position_x = target_x
            else:
                position_x += speed
            return (position_x, position_y)

        elif ghost.direction == 'bottom':
            if position_y + speed > target_y:
                position_y = target_y
            else:
                position_y += speed
            return (position_x, position_y)

        elif ghost.direction == 'left':
            if position_x - speed < target_x:
                position_x = target_x
            else:
                position_x -= speed
            return (position_x, position_y)


    def create_ghosts(self, grid) -> List[Ghost]:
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

    def get_ghost_neighbors(self, current_cell):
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