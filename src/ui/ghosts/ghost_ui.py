import pygame
from typing import List

from src.core import GhostCore, Ghost


class GhostUI(GhostCore):
    def __init__(self, width, height, grid):
        super().__init__(grid)
        self.width = width
        self.height = height
        self.ghosts = self.create_ghosts()

        self.respown_ghost(self.ghosts)

    def add_ghosts(self, screen):
        self.add_ghosts_to_maze(screen, self.ghosts)
        self.assign_move(self.ghosts)
        # for ghost in self.ghosts:
        #     position_x, position_y = ghost.next_position.center_item(36)
        #     screen.blit(ghost.ghost_img, (position_x, position_y))

    def add_ghosts_to_maze(self, screen, ghosts: List[Ghost]):
        for ghost in ghosts:
            position_x, position_y = ghost.current_position.center_item(36)
            screen.blit(ghost.ghost_img, (position_x, position_y))

    
