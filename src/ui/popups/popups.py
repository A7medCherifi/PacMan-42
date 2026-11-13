import pygame

from src.ui.popups.pause_popup import PausePOP
from src.ui.buttons import Buttons
from src.states import KeyState, HoverState


class Popups(PausePOP):
    def __init__(self, screen):
        super().__init__(screen)
        self.screen = screen
        self.buttons = Buttons()
        self.backgrounnd = pygame.image.load('assets/popups/popup_bg.jpg')
        self.popup_win = pygame.image.load('assets/popups/popup_win.png')
        self.popup_lose = pygame.image.load('assets/popups/popup_lose.png')
        self.font = pygame.font.Font(None, 50) 
    
    def draw_last_popup(self, state, user_text, score, is_win):
        start_x = (1920 - 752) // 2
        start_y = (1080 - 744) // 2

        self.screen.blit(self.backgrounnd, (0, 0))
        if is_win > 0:
            self.screen.blit(self.popup_win, (start_x, start_y))
        elif is_win == -1:
            self.screen.blit(self.popup_lose, (start_x, start_y))

        self.buttons.add_continue_button(state, self.screen)
        self.add_user_input(user_text, score)

    def add_user_input(self, user_text, score):
        text = self.font.render(user_text, False, (216, 212, 211))
        self.screen.blit(text, (758, 668))
       
        number = self.font.render(str(score), False, (216, 212, 211))
        start_x = 1194
        num_width = number.get_width()
        self.screen.blit(number, (start_x - num_width, 492)) 

    def check_last_popup_buttons(self, key_state, hover_state, event):
        x, y = pygame.mouse.get_pos()
        continue_b = self.check_continue_button(x, y)

        if event.type == pygame.MOUSEMOTION:
            if continue_b:
                hover_state = HoverState.CONTINUE_HOVER
            else:
                hover_state = HoverState.NO_HOVER

        elif event.type == pygame.MOUSEBUTTONDOWN and continue_b:
            key_state = KeyState.CONTINUE

        return (key_state, hover_state)

    @staticmethod
    def check_continue_button(x, y):
        x_size = 352
        y_size = 72

        continue_x_end = 784 + x_size
        continue_y_end = 772 + y_size
        continu = 784 <= x <= continue_x_end and 772 <= y <= continue_y_end
        return continu
