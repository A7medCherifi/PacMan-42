import pygame

from src.ui.popups.pause_popup import PausePOP
from src.ui.buttons import Buttons
from src.states import KeyState, HoverState


class Fonts:
    """Images of the characters used to write text on the screen.

    Attributes:
        chars_input: give each character (space, A-Z, 0-9)
        its image.
    """

    def __init__(self):
        """Load the image of every supported character."""
        __upper_chars = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"
        __digits = "0123456789"

        self.chars_input = {}
        self.chars_input[' '] = pygame.image.load('assets/fonts/space.png')
        for char in __upper_chars:
            self.chars_input[char] = pygame.image.load(f'assets/fonts/upper/{char}.png')

        for num in __digits:
            self.chars_input[num] = pygame.image.load(f'assets/fonts/digits/{num}.png')


class Popups(PausePOP):
    """The game popups: pause popup and the win/lose popup."""

    def __init__(self, screen):
        """Load the popups images and fonts.

        Args:
            screen: The surface used for drawing.
        """
        super().__init__(screen)
        self.screen = screen
        self.buttons = Buttons()
        self.font = Fonts().chars_input
        self.backgrounnd = pygame.image.load('assets/popups/popup_bg.jpg')
        self.popup_win = pygame.image.load('assets/popups/popup_win.png')
        self.popup_lose = pygame.image.load('assets/popups/popup_lose.png')

    def draw_last_popup(self, state, user_text, score, is_win):
        """Draw the win or lose popup at the end of the game.

        Args:
            state: The hover state of the Continue button.
            user_text: The name typed by the player.
            score: The final score.
            is_win: Positive if the player won, -1 if he lost.
        """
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
        """Draw the typed player name and the score on the popup.

        Args:
            user_text: The name typed by the player.
            score : The final score.
        """
        start_x = 758
        for char in user_text:
            img = self.font.get(char)
            if not img:
                continue
            self.screen.blit(img, (start_x, 668))
            start_x += 25

        start_x = 1194 - (len(str(score)) * 25)
        for num in str(score):
            number = self.font.get(num)
            if not number:
                continue
            self.screen.blit(number, (start_x, 492))
            start_x += 25

    def check_last_popup_buttons(self, key_state, hover_state, event):
        """Handle hover and click of the Continue button.

        Args:
            key_state: The current key state.
            hover_state: The current hover state.
            event: The pygame event.

        Returns:
            tuple: The updated (key_state, hover_state).
        """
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
        """Check if the mouse is over the Continue button.

        Args:
            x: The mouse X position.
            y: The mouse Y position.

        Returns:
            bool: True if the mouse is over the button, False otherwise.
        """
        x_size = 352
        y_size = 72

        continue_x_end = 784 + x_size
        continue_y_end = 772 + y_size
        continu = 784 <= x <= continue_x_end and 772 <= y <= continue_y_end
        return continu
