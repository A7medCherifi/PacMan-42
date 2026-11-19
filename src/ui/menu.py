import pygame

from src.ui.buttons import Buttons
from src.states import HoverState, ScreenState


class MainMenu:
    """The main menu of the game with its buttons and windows."""

    def __init__(self):
        """Load the menu images and store them as attributes."""
        self.screen = None
        self.buttons = Buttons()
        self.background = pygame.image.load("assets/menu/background.png")
        self.instructions = pygame.image.load("assets/menu/instructions.png")
        self.instructions_bg = pygame.image.load("assets/popups/popup_bg.jpg")
        self.title = pygame.image.load("assets/menu/title.png")
        self.scores_bg = pygame.image.load("assets/popups/scores_bg.png")

    def display_main_menu(self, hover_state, screen: pygame.Surface):
        """Draw the menu background and the title and the buttons.

        Args:
            hover_state: The current hover state.
            screen : The surface used for drawing.
        """
        self.screen = screen
        background_x = 1920
        title_x = 600
        center_x = (background_x // 2) - (title_x // 2)
        self.screen.blit(self.background, (0, 0))
        self.screen.blit(self.title, (center_x, 40))
        self.buttons.blitting_buttoms(hover_state, self.screen)

    def check_menu_buttons(self, hover_state, event):
        """Get which menu button the mouse is hovering.

        Args:
            hover_state: The current hover state.
            event: The pygame event.

        Returns:
            HoverState: The updated hover state.
        """
        if event.type == pygame.MOUSEMOTION:
            x, y = pygame.mouse.get_pos()
            size_x = 288
            size_y = 72
            start_x = 816

            if 400 <= y <= 400 + size_y and  start_x <= x <= start_x + size_x:
                hover_state = HoverState.START_HOVER

            elif 493 <= y <= 493 + size_y and start_x <= x <= start_x + size_x:
                hover_state = HoverState.SCORES_HOVER

            elif 583 <= y <= 583 + size_y and start_x <= x <= start_x + size_x:
                hover_state = HoverState.HELP_HOVER

            elif 673 <= y <= 673 + size_y and start_x <= x <= start_x + size_x:
                hover_state = HoverState.EXIT_HOVER

            else:
                hover_state = HoverState.NO_HOVER

        return hover_state

    def check_clicked_buttons(self, hover_state, screenstate, event):
        """Change the screen state when a menu button is clicked.

        Also draws the scores or instructions background when those
        buttons are clicked.

        Args:
            hover_state: The current hover state.
            screenstate: The current screen state.
            event: The pygame event.

        Returns:
            ScreenState: The updated screen state.
        """
        if event.type == pygame.MOUSEBUTTONDOWN:
            if hover_state == HoverState.START_HOVER:
                screenstate = ScreenState.MAZE_WINDOW

            elif hover_state == HoverState.SCORES_HOVER:
                screenstate = ScreenState.SCORES_WINDOW
                self.screen.blit(self.scores_bg, (0, 0))

            elif hover_state == HoverState.HELP_HOVER:
                screenstate = ScreenState.HELP_WINDOW
                self.screen.blit(self.instructions_bg, (0 ,0))
                start_x = (1920 - 1280) // 2
                start_y = (1080 - 719) // 2
                self.screen.blit(self.instructions, (start_x ,start_y))

        return screenstate
