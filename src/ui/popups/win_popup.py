import pygame
from src.ui.buttons import Buttons
from src.states import KeyState, HoverState


class WinPOP():
    def __init__(self, screen):
        self.screen = screen
        self.buttons = Buttons()
        self.backgrounnd = pygame.image.load('assets/popups/popup_bg.jpg')
        self.popup_win = pygame.image.load('assets/popups/popup_win.png')
        # self.font = pygame.font.Font('assets/fonts/determination.ttf', 35)  # With Font design but not in MLX
        self.font = pygame.font.Font(None, 50)   # Hadi bach ghadi nkhdmo
        # self.font = pygame.font.Font('assets/fonts/determination.ttf', 35)  # With Font design but not in MLX
        self.font = pygame.font.Font(None, 50)   # Hadi bach ghadi nkhdmo

    def draw_win_popup(self, state, user_text, score):
        start_x = (1920 - 752) // 2
        start_y = (1080 - 744) // 2

        self.screen.blit(self.backgrounnd, (0, 0))
        self.screen.blit(self.popup_win, (start_x, start_y))
        self.buttons.add_continue_buttons(state, self.screen)
        self.add_user_input(user_text, score)

