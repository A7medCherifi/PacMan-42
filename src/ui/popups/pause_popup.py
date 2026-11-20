import pygame
from typing import Tuple

from src.ui.buttons import Buttons
from src.states import KeyState, HoverState


class PausePOP:
    """The pause popup and its Resume and Exit buttons."""

    def __init__(self, screen: pygame.Surface) -> None:
        """Load the pause popup images.

        Args:
            screen: The surface used for drawing.
        """
        self.screen: pygame.Surface = screen
        self.buttons: Buttons = Buttons()
        self.backgrounnd: pygame.Surface = pygame.image.load(
            "assets/popups/popup_bg.jpg"
        )
        self.popup_pause: pygame.Surface = pygame.image.load(
            "assets/popups/popup_pause.png"
        )

    def draw_pause_popup(
        self, key_state: KeyState, hover_state: HoverState
    ) -> None:
        """Draw the pause popup if the game is paused.

        Args:
            key_state: The current key state.
            hover_state: The current hover state.
        """
        if key_state != KeyState.PAUSE:
            return

        start_x: int = (1920 - 688) // 2
        start_y: int = (1080 - 560) // 2

        self.screen.blit(self.backgrounnd, (0, 0))
        self.screen.blit(self.popup_pause, (start_x, start_y))
        self.buttons.add_pause_popup_buttons(hover_state, self.screen)

    def check_pause_popup_buttons(
        self,
        key_state: KeyState,
        hover_state: HoverState,
        event: pygame.event.Event,
    ) -> Tuple[KeyState, HoverState, bool]:
        """Handle hover and click of the Resume and Exit buttons.

        Args:
            key_state: The current key state.
            hover_state: The current hover state.
            event: The pygame event.

        Returns:
            tuple: The updated (key_state, hover_state, is_exit), if
            is_exit is True if the Exit button was clicked.
        """
        is_exit: bool = False
        if key_state != KeyState.PAUSE:
            return (key_state, hover_state, is_exit)

        x, y = pygame.mouse.get_pos()
        resume_b: bool = self.check_resume_button(x, y)
        exit_b: bool = self.check_exit_button(x, y)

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
    def check_pause_button(
        key_state: KeyState, hover_state: HoverState, event: pygame.event.Event
    ) -> Tuple[KeyState, HoverState]:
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
        over: bool = 56 <= x <= 112 and 56 <= y <= 112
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
    def check_exit_button(x: int, y: int) -> bool:
        """Check if the mouse is over the Exit button of the pause popup.

        Args:
            x : The mouse X position.
            y: The mouse Y position.

        Returns:
            bool: True if the mouse is over the button, False otherwise.
        """
        x_size: int = 288
        y_size: int = 72

        exitb_x_end: int = 816 + x_size
        exitb_y_end: int = 676 + y_size
        exitb: bool = 816 <= x <= exitb_x_end and 676 <= y <= exitb_y_end
        return exitb

    @staticmethod
    def check_resume_button(x: int, y: int) -> bool:
        """Check if the mouse is over the Resume button of the pause popup.

        Args:
            x: The mouse X position.
            y: The mouse Y position.

        Returns:
            bool: True if the mouse is over the button, False otherwise.
        """
        x_size: int = 288
        y_size: int = 72

        resume_x_end: int = 816 + x_size
        resume_y_end: int = 572 + y_size
        resume: bool = 816 <= x <= resume_x_end and 572 <= y <= resume_y_end
        return resume
