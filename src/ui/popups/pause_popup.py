import pygame
from src.ui.buttons import Buttons
from src.states import KeyState, HoverState


class PausePOP:
    def __init__(self, screen):
        self.screen = screen
        self.buttons = Buttons()
        self.backgrounnd = pygame.image.load('assets/popups/popup_bg.jpg')
        self.popup_pause = pygame.image.load('assets/popups/popup_pause.png')

    def draw_pause_popup(self, key_state, hover_state):
        if key_state != KeyState.PAUSE:
            return

        start_x = (1920 - 688) // 2
        start_y = (1080 - 560) // 2

        self.screen.blit(self.backgrounnd, (0, 0))
        self.screen.blit(self.popup_pause, (start_x, start_y))
        self.buttons.add_pause_popup_buttons(hover_state, self.screen)

    def check_pause_popup_buttons(self, key_state, hover_state, event):
        is_exit = False
        if key_state != KeyState.PAUSE:
            return (key_state, hover_state, is_exit)

        x, y = pygame.mouse.get_pos()
        resume_b = self.check_resume_button(x, y)
        exit_b = self.check_exit_button(x, y)

        if event.type == pygame.MOUSEMOTION:
            if resume_b:
                hover_state = HoverState.RESUME_HOVER
            elif exit_b:
                hover_state = HoverState.EXIT_HOVER
            else:
                hover_state = HoverState.NO_HOVER

        elif event.type == pygame.MOUSEBUTTONDOWN and resume_b:
            key_state = KeyState.NOTHING

        elif event.type == pygame.MOUSEBUTTONDOWN and exit_b:
            is_exit = True

        return (key_state, hover_state, is_exit)

    @staticmethod
    def check_pause_button(key_state, hover_state, event):
        """Check if you clicked on the button to pause the game"""
        if key_state == KeyState.PAUSE:
            return (key_state, hover_state)

        x, y = pygame.mouse.get_pos()
        over = 56 <= x <= 112 and 56 <= y <= 112
        if event.type == pygame.MOUSEMOTION:
            if over or key_state == KeyState.PAUSE:
                hover_state = HoverState.PAUSE_HOVER
            else:
                hover_state = HoverState.NO_HOVER

        elif event.type == pygame.MOUSEBUTTONDOWN and over:
            if key_state == KeyState.PAUSE:
                key_state = KeyState.NOTHING 
            else:
                key_state = KeyState.PAUSE

        return (key_state, hover_state)

    @staticmethod
    def check_exit_button(x, y):
        x_size = 288
        y_size = 72

        exitb_x_end = 816 + x_size
        exitb_y_end = 676 + y_size
        exitb = 816 <= x <= exitb_x_end and 676 <= y <= exitb_y_end
        return exitb

    @staticmethod
    def check_resume_button(x, y):
        x_size = 288
        y_size = 72

        resume_x_end = 816 + x_size
        resume_y_end = 572 + y_size
        resume = 816 <= x <= resume_x_end and 572 <= y <= resume_y_end
        return resume
