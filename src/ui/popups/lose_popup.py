import pygame
from src.ui.buttons import Buttons


class LosePOP:
    def __init__(self, screen):
        self.screen = screen
        self.buttons = Buttons()
        self.background = pygame.image.load('assets/maze/maze_background.png')
        self.popup_lose = pygame.image.load('assets/popups/popup_lose.png')

    def draw_lose_popup(self):
        start_x = (1920 - 752) // 2
        start_y = (1080 - 648) // 2

        self.screen.blit(self.background, (0, 0))
        self.screen.blit(self.popup_lose, (start_x, start_y))