import pygame
from src.ui.buttons import Buttons
# from src.states import KeyState, HoverState


class WinPOP():
    def __init__(self, screen):
        self.screen = screen
        self.buttons = Buttons()
        self.background = pygame.image.load('assets/maze/maze_background.png')
        self.popup_win = pygame.image.load('assets/popups/popup_win.png')

    def draw_win_popup(self):
        start_x = (1920 - 752) // 2
        start_y = (1080 - 648) // 2

        self.screen.blit(self.background, (0, 0))
        self.screen.blit(self.popup_win, (start_x, start_y))
        # self.buttons.add_pause_popup_buttons(hover_state, self.screen)
        
