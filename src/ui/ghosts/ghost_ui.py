import pygame
from typing import List

from src.core import GhostCore, Ghost


class GhostUI(GhostCore):
    def __init__(self, cell_spcae):
        super().__init__(cell_spcae)
        # self.width = 15
        # self.height = 15
        self.ghosts = []
        self.screen = None

    def add_ghosts(self, screen, grid):
        self.screen = screen
        self.ghosts = self.create_ghosts(grid)

        self.add_ghosts_to_maze()
        self.assign_move(self.ghosts)

    def add_ghosts_to_maze(self):
        for ghost in self.ghosts:
            position_x, position_y = ghost.current_position.center_item(36)
            ghost.next_frame = (position_x, position_y)
            ghost.start_position = (position_x, position_y)
            self.screen.blit(ghost.ghost_img[0], (position_x, position_y))

    def move_ghosts(self, image_id):
        for ghost in self.ghosts:
            self.screen.blit(ghost.ghost_img[image_id], ghost.next_frame)
        self.assign_move(self.ghosts)
