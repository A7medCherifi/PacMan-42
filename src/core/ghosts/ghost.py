import pygame

from src.core.maze.cell import Cell


class Ghost:
    def __init__(self):
        img = pygame.image.load('assets/ghosts/pinky/pinky_right_1.png')
        self.ghost_img = pygame.transform.scale(img, (36, 36))
        self.start_position = Cell
        self.current_position = Cell
        self.next_position = Cell
        self.direction = ""
        self.next_frame = tuple()
        self.target_frame = tuple()
