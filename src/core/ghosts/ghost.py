import pygame

from src.core.maze.cell import Cell


class GhostImages:
    def __init__(self):
        self.right0 = pygame.image.load('assets/ghosts/pinky/pinky_right_0.png')
        self.right1 = pygame.image.load('assets/ghosts/pinky/pinky_right_1.png')
        self.left0 = pygame.image.load('assets/ghosts/pinky/pinky_left_0.png')
        self.left1 = pygame.image.load('assets/ghosts/pinky/pinky_left_1.png')
        self.down0 = pygame.image.load('assets/ghosts/pinky/pinky_down_0.png')
        self.down1 = pygame.image.load('assets/ghosts/pinky/pinky_down_1.png')
        self.top0 = pygame.image.load('assets/ghosts/pinky/pinky_up_0.png')
        self.top1 = pygame.image.load('assets/ghosts/pinky/pinky_up_1.png')

        self.died0 = pygame.image.load('assets/ghosts/died/died1_0.png')
        self.died1 = pygame.image.load('assets/ghosts/died/died1_1.png')


class Ghost:
    def __init__(self):
        image = GhostImages()
        self.start_position = Cell
        self.current_position = Cell
        self.next_position = Cell
        self.direction = ""
        self.next_frame = tuple()
        self.target_frame = tuple()

        self.died0 = image.died0
        self.died1 = image.died1
        self.died = False
        self.died_time = None

        self.ghost_img = {
            'top': [
                image.top0,
                image.top1,
            ],
            'right': [
                image.right0,
                image.right1
            ],
            'bottom': [
                image.down0,
                image.down1
            ],
            'left': [
                image.left0,
                image.left1,
            ]
        }
