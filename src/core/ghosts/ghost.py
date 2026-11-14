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

        self.died_img = image.died
        self.died = False
        self.died_animation = False
        self.died_time = None

        self.runaway = False
        self.freeze = False
        self.freeze_anm = False
        self.freeze_img = pygame.transform.scale(image.freeze, (36, 36))

        self.ghost_img = {
            'top': [
                pygame.transform.scale(image.top0, (36, 36)),
                pygame.transform.scale(image.top1, (36, 36))
            ],
            'right': [
                pygame.transform.scale(image.right0, (36, 36)),
                pygame.transform.scale(image.right1, (36, 36))
            ],
            'bottom': [
                pygame.transform.scale(image.down0, (36, 36)),
                pygame.transform.scale(image.down1, (36, 36))
            ],
            'left': [
                pygame.transform.scale(image.left0, (36, 36)),
                pygame.transform.scale(image.left1, (36, 36))
            ]
        }
