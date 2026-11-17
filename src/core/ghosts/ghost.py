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

        self.freeze = pygame.image.load('assets/ghosts/freeze/freezed.png')
        self.died = pygame.image.load('assets/ghosts/died/died.png')


class Ghost:
    def __init__(self):
        image = GhostImages()
        self.id = int()
        self.size = 36
        self.speed = int()
        self.start_position = Cell
        self.current_position = Cell
        self.next_position = Cell
        self.direction = ""
        self.next_frame = tuple()
        self.target_frame = tuple()

        self.died_time = None
        self.died = False
        self.died_animation = False

        self.runaway = False
        self.freeze = False
        self.freeze_anm = False
        
        self.died_img = image.died
        self.freeze_img = image.freeze
        self.ghost_img = {
            'top': [image.top0, image.top1],
            'right': [image.right0, image.right1],
            'bottom': [image.down0, image.down1],
            'left': [image.left0, image.left1]
        }
