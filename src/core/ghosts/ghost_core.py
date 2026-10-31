import random
from typing import List

from src.core.ghosts.ghost import Ghost


class GhostCore(Ghost):
    def __init__(self):
        self.grid = []

    def assign_move(self, ghosts: List[Ghost]):
        for ghost in ghosts:
            neightbors = self.get_ghost_neighbors(ghost.current_position)
            if neightbors:
                next_cell = random.choice(neightbors)
                # self.move_to_next_cell(ghost, next_cell)
                ghost.current_position = next_cell

    def respown_ghost(self, ghosts: List[Ghost]):
        for ghost in ghosts:
            ghost.current_position = ghost.start_position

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
                neighbors.append(cell)

        if x + 1 < len(self.grid[y]):
            cell = self.grid[y][x+1]
            if cell.walls['left']:
                neighbors.append(cell)

        if x - 1 >= 0:
            cell = self.grid[y][x-1]
            if cell.walls['right']:
                neighbors.append(cell)
        
        if y - 1 >= 0:
            cell = self.grid[y-1][x]
            if cell.walls['bottom']:
                neighbors.append(cell)
                
        return neighbors