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
            self.exit = pygame.image.load("assets/menu/exit.png")
            self.exit_hover = pygame.image.load("assets/menu/exit_hover.png")
            self.menu_states = [State.SCORES_HOVER, State.HELP_HOVER, State.BACKGROUND, State.START_HOVER]


        def __start_buttoms(self, state, screen: pygame.Surface, start_x):
            center_x = (self.background_x / 2) - (start_x / 2)
            if state != State.START_HOVER:
                screen.blit(self.start, (center_x, 400))
            else:
                 screen.blit(self.start_hover, (center_x, 400))


        def __score_buttoms(self, state, screen: pygame.Surface, start_x):
            center_x = (self.background_x / 2) - (start_x / 2)
            if state != State.SCORES_HOVER:
                screen.blit(self.scores, (center_x, 490))
            else:
                 screen.blit(self.scores_hover, (center_x, 490))


        def __help_buttoms(self, state, screen: pygame.Surface, start_x):
            center_x = (self.background_x / 2) - (start_x / 2)
            if state != State.HELP_HOVER:
                screen.blit(self.help, (center_x, 580))
            else:
                 screen.blit(self.help_hover, (center_x, 580))

        def __exit_buttoms(self, state, screen: pygame.Surface, start_x):
            center_x = (self.background_x / 2) - (start_x / 2)
            if state != State.EXIT_HOVER:
                screen.blit(self.exit, (center_x, 670))
            else:
                 screen.blit(self.exit_hover, (center_x, 670))

        def blitting_buttoms(self, state, screen: pygame.Surface, start_x):
             self.__start_buttoms(state, screen, start_x)
             self.__score_buttoms(state, screen, start_x)
             self.__help_buttoms(state, screen, start_x)
             self.__exit_buttoms(state, screen, start_x)


                