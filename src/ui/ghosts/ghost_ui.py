import pygame
from typing import List

from src.core import GhostCore, Ghost


class GhostUI(GhostCore):
    def __init__(self):
        super().__init__()
        self.width = 15 #width
        self.height = 15 #height
        self.ghosts = []
        self.screen = None

        # self.respown_ghost(self.ghosts)

    def add_ghosts(self, screen, grid):
        self.screen = screen
        self.ghosts = self.create_ghosts(grid)
        # self.respown_ghost(self.ghosts)
        self.add_ghosts_to_maze()
        self.assign_move(self.ghosts)
        # for ghost in self.ghosts:
        #     position_x, position_y = ghost.next_position.center_item(36)
        #     screen.blit(ghost.ghost_img, (position_x, position_y))

    def add_ghosts_to_maze(self):
        for ghost in self.ghosts:
            position_x, position_y = ghost.current_position.center_item(36)
            ghost.next_frame = (position_x, position_y)
            self.screen.blit(ghost.ghost_img, (position_x, position_y))

    def move_ghosts(self):
        for ghost in self.ghosts:
            self.screen.blit(ghost.ghost_img, ghost.next_frame)
        self.assign_move(self.ghosts)

    # def move_ghost(self, ghost):
    #     self.screen.blit(ghost.ghost_img, ghost.next_frame)
        
