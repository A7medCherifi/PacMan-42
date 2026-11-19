import pygame
from src.ui.buttons import Buttons
from src.states import KeyState, HoverState


class PausePOP:
    """The pause popup and its Resume and Exit buttons."""

    def __init__(self, screen):
        """Load the pause popup images.

        Args:
            screen: The surface used for drawing.
        """
        self.screen = screen
        self.buttons = Buttons()
        self.backgrounnd = pygame.image.load('assets/popups/popup_bg.jpg')
        self.popup_pause = pygame.image.load('assets/popups/popup_pause.png')

    def draw_pause_popup(self, key_state, hover_state):
        """Draw the pause popup if the game is paused.

        Args:
            key_state: The current key state.
            hover_state: The current hover state.
        """
        if key_state != KeyState.PAUSE:
            return

        start_x = (1920 - 688) // 2
        start_y = (1080 - 560) // 2

        self.screen.blit(self.backgrounnd, (0, 0))
        self.screen.blit(self.popup_pause, (start_x, start_y))
        self.buttons.add_pause_popup_buttons(hover_state, self.screen)

    def check_pause_popup_buttons(self, key_state, hover_state, event):
        """Handle hover and click of the Resume and Exit buttons.

        Args:
            key_state: The current key state.
            hover_state: The current hover state.
            event: The pygame event.

        Returns:
            tuple: The updated (key_state, hover_state, is_exit), if
            is_exit is True if the Exit button was clicked.
        """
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
        """Handle hover and click of the pause button in the corner.

        Args:
            key_state: The current key state.
            hover_state : The current hover state.
            event: The pygame event.

        Returns:
            tuple: The updated (key_state, hover_state).
        """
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
        """Check if the mouse is over the Exit button of the pause popup.

        Args:
            x : The mouse X position.
            y: The mouse Y position.

        Returns:
            bool: True if the mouse is over the button, False otherwise.
        """
        x_size = 288
        y_size = 72

        exitb_x_end = 816 + x_size
        exitb_y_end = 676 + y_size
        exitb = 816 <= x <= exitb_x_end and 676 <= y <= exitb_y_end
        return exitb

    @staticmethod
    def check_resume_button(x, y):
        """Check if the mouse is over the Resume button of the pause popup.

        Args:
            x: The mouse X position.
            y: The mouse Y position.

        Returns:
            bool: True if the mouse is over the button, False otherwise.
        """
        x_size = 288
        y_size = 72

        resume_x_end = 816 + x_size
        resume_y_end = 572 + y_size
        resume = 816 <= x <= resume_x_end and 572 <= y <= resume_y_end
        return resume
