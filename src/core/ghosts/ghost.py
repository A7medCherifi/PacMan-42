import pygame

from src.core.maze.cell import Cell


class Ghost:
    def __init__(self):
        img1 = pygame.image.load('assets/ghosts/pinky/pinky_right_1.png')
        img2 = pygame.image.load('assets/ghosts/pinky/pinky_left_0.png')
        image1 = pygame.transform.scale(img1, (36, 36))
        image2 = pygame.transform.scale(img2, (36, 36))
        self.ghost_img = [image1, image2]
        self.start_position = Cell
        self.current_position = Cell
        self.next_position = Cell
        self.direction = ""
        self.next_frame = tuple()
        self.target_frame = tuple()
