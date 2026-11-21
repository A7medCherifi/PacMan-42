import pygame
from typing import Tuple, Dict, Optional

from src.ui.popups.pause_popup import PausePOP
from src.ui.buttons import Buttons
from src.states import KeyState, HoverState
from src.paths import asset


class Fonts:
    """Images of the characters used to write text on the screen.

    Attributes:
        chars_input: give each character (space, A-Z, 0-9)
        its image.
    """

    def __init__(self) -> None:
        """Load the image of every supported character."""
        __upper_chars: str = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"
        __digits: str = "0123456789"

        self.chars_input: Dict[str, pygame.Surface] = {}
        self.chars_input[" "] = pygame.image.load(asset("fonts/space.png"))
        for char in __upper_chars:
            self.chars_input[char] = pygame.image.load(
                asset(f"fonts/upper/{char}.png")
            )

        for num in __digits:
            self.chars_input[num] = pygame.image.load(
                asset(f"fonts/digits/{num}.png")
            )


class Popups(PausePOP):
    """The game popups: pause popup and the win/lose popup."""

    def __init__(self, screen: pygame.Surface) -> None:
        """Load the popups images and fonts.

        Args:
            screen: The surface used for drawing.
        """
        super().__init__(screen)
        self.screen = screen
        self.buttons = Buttons()
        self.font: Dict[str, pygame.Surface] = Fonts().chars_input
        self.backgrounnd = pygame.image.load(asset("popups/popup_bg.jpg"))
        self.popup_win: pygame.Surface = pygame.image.load(
            asset("popups/popup_win.png")
        )
        self.popup_lose: pygame.Surface = pygame.image.load(
            asset("popups/popup_lose.png")
        )

    def draw_last_popup(
        self, state: HoverState, user_text: str, score: int, is_win: int
    ) -> None:
        """Draw the win or lose popup at the end of the game.

        Args:
            state: The hover state of the Continue button.
            user_text: The name typed by the player.
            score: The final score.
            is_win: Positive if the player won, -1 if he lost.
        """
        start_x: int = (1920 - 752) // 2
        start_y: int = (1080 - 744) // 2

        self.screen.blit(self.backgrounnd, (0, 0))
        if is_win > 0:
            self.screen.blit(self.popup_win, (start_x, start_y))
        elif is_win == -1:
            self.screen.blit(self.popup_lose, (start_x, start_y))

        self.buttons.add_continue_button(state, self.screen)
        self.add_user_input(user_text, score)

    def add_user_input(self, user_text: str, score: int) -> None:
        """Draw the typed player name and the score on the popup.

        Args:
            user_text: The name typed by the player.
            score : The final score.
        """
        start_x: int = 758
        for char in user_text:
            img: Optional[pygame.Surface] = self.font.get(char)
            if not img:
                continue
            self.screen.blit(img, (start_x, 668))
            start_x += 25

        start_x = 1194 - (len(str(score)) * 25)
        for num in str(score):
            number: Optional[pygame.Surface] = self.font.get(num)
            if not number:
                continue
            self.screen.blit(number, (start_x, 492))
            start_x += 25

    def check_last_popup_buttons(
        self,
        key_state: KeyState,
        hover_state: HoverState,
        event: pygame.event.Event,
    ) -> Tuple[KeyState, HoverState]:
        """Handle hover and click of the Continue button.

        Args:
            key_state: The current key state.
            hover_state: The current hover state.
            event: The pygame event.

        Returns:
            tuple: The updated (key_state, hover_state).
        """
        x, y = pygame.mouse.get_pos()
        continue_b: bool = self.check_continue_button(x, y)

        if event.type == pygame.MOUSEMOTION:
            if continue_b:
                hover_state = HoverState.CONTINUE_HOVER
            else:
                hover_state = HoverState.NO_HOVER

        elif event.type == pygame.MOUSEBUTTONDOWN and continue_b:
            key_state = KeyState.CONTINUE

        return (key_state, hover_state)

    @staticmethod
    def check_continue_button(x: int, y: int) -> bool:
        """Check if the mouse is over the Continue button.

        Args:
            x: The mouse X position.
            y: The mouse Y position.

        Returns:
            bool: True if the mouse is over the button, False otherwise.
        """
        x_size: int = 352
        y_size: int = 72

        continue_x_end: int = 784 + x_size
        continue_y_end: int = 772 + y_size
        continu: bool = (
            784 <= x <= continue_x_end and 772 <= y <= continue_y_end
        )
        return continu
