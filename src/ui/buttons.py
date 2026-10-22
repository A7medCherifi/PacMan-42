import pygame
from src.states import State
class Buttons:
        background_x = 1920
        def __init__(self):    
            self.start = pygame.image.load("assets/menu/start.png")
            self.start_hover = pygame.image.load("assets/menu/start_hover.png")
            self.help = pygame.image.load("assets/menu/help.png")
            self.help_hover = pygame.image.load("assets/menu/help_hover.png")
            self.scores = pygame.image.load("assets/menu/scores.png")
            self.scores_hover = pygame.image.load("assets/menu/scores_hover.png")


        def start_buttoms(self, state, screen: pygame.Surface, start_x):
            center_x = (self.background_x / 2) - (start_x / 2)
            if state == State.BACKGROUND:
                screen.blit(self.start, (center_x, 400))
            if state == State.START_HOVER:
                 screen.blit(self.start_hover, (center_x, 400))
                 