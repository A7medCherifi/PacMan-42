import pygame
from src.states import HoverState
from src.paths import asset


class Buttons:
    """All the buttons of the game with their normal and hover images."""

    def __init__(self) -> None:
        """Load the buttons images and store them as attributes."""
        self.background_x: int = 1920
        self.start: pygame.Surface = pygame.image.load(asset("menu/start.png"))
        self.start_hover: pygame.Surface = pygame.image.load(
            asset("menu/start_hover.png")
        )
        self.help: pygame.Surface = pygame.image.load(asset("menu/help.png"))
        self.help_hover: pygame.Surface = pygame.image.load(
            asset("menu/help_hover.png")
        )
        self.scores: pygame.Surface = pygame.image.load(
            asset("menu/scores.png")
        )
        self.scores_hover: pygame.Surface = pygame.image.load(
            asset("menu/scores_hover.png")
        )
        self.exit: pygame.Surface = pygame.image.load(asset("menu/exit.png"))
        self.exit_hover: pygame.Surface = pygame.image.load(
            asset("menu/exit_hover.png")
        )
        self.pause: pygame.Surface = pygame.image.load(asset("menu/pause.png"))
        self.pause_hover: pygame.Surface = pygame.image.load(
            asset("menu/pause_hover.png")
        )
        self.resume: pygame.Surface = pygame.image.load(
            asset("menu/resume.png")
        )
        self.resume_hover: pygame.Surface = pygame.image.load(
            asset("menu/resume_hover.png")
        )
        self.continu: pygame.Surface = pygame.image.load(
            asset("menu/continue.png")
        )
        self.continue_hover: pygame.Surface = pygame.image.load(
            asset("menu/continue_hover.png")
        )
        self.back: pygame.Surface = pygame.image.load(asset("menu/back.png"))
        self.back_hover: pygame.Surface = pygame.image.load(
            asset("menu/back_hover.png")
        )

    def __start_buttoms(self, state: HoverState, screen: pygame.Surface,
                        start_x: int) -> None:
        """Draw the start button.

        Args:
            state: The current hover state.
            screen: The surface used for drawing.
            start_x: The width of the button image.
        """
        center_x: float = (self.background_x / 2) - (start_x / 2)
        if state != HoverState.START_HOVER:
            screen.blit(self.start, (center_x, 400))
        else:
            screen.blit(self.start_hover, (center_x, 400))

    def __score_buttoms(self, state: HoverState,
                        screen: pygame.Surface, start_x: int) -> None:
        """Draw the scores button.

        Args:
            state: The current hover state.
            screen: The surface used for drawing.
            start_x: The width of the button image.
        """
        center_x: float = (self.background_x / 2) - (start_x / 2)
        if state != HoverState.SCORES_HOVER:
            screen.blit(self.scores, (center_x, 493))
        else:
            screen.blit(self.scores_hover, (center_x, 493))

    def __help_buttoms(self, state: HoverState,
                       screen: pygame.Surface, start_x: int) -> None:
        """Draw the help button.

        Args:
            state: The current hover state.
            screen: The surface used for drawing.
            start_x: The width of the button image.
        """
        center_x: float = (self.background_x / 2) - (start_x / 2)
        if state != HoverState.HELP_HOVER:
            screen.blit(self.help, (center_x, 583))
        else:
            screen.blit(self.help_hover, (center_x, 583))

    def __exit_buttoms(self, state: HoverState,
                       screen: pygame.Surface, start_x: int) -> None:
        """Draw the exit button.

        Args:
            state: The current hover state.
            screen: The surface used for drawing.
            start_x: The width of the button image.
        """
        center_x: float = (self.background_x / 2) - (start_x / 2)
        if state != HoverState.EXIT_HOVER:
            screen.blit(self.exit, (center_x, 673))
        else:
            screen.blit(self.exit_hover, (center_x, 673))

    def blitting_buttoms(self, state: HoverState,
                         screen: pygame.Surface) -> None:
        """Draw all the main menu buttons.

        Args:
            state: The current hover state.
            screen: The surface used for drawing.
        """
        self.__start_buttoms(state, screen, 288)
        self.__score_buttoms(state, screen, 288)
        self.__help_buttoms(state, screen, 288)
        self.__exit_buttoms(state, screen, 288)

    def add_pause_button(self, state: HoverState,
                         screen: pygame.Surface) -> None:
        """Draw the pause button.

        Args:
            state: The current hover state.
            screen: The surface used for drawing.
        """
        if state == HoverState.PAUSE_HOVER:
            screen.blit(self.pause_hover, (56, 56))
        else:
            screen.blit(self.pause, (56, 56))

    def add_pause_popup_buttons(self, state: HoverState,
                                screen: pygame.Surface) -> None:
        """Draw the resume and exit buttons of the pause popup.

        Args:
            state: The current hover state.
            screen: The surface used for drawing.
        """
        start_x: int = 816
        start_y_resume: int = 572
        start_y_exit: int = 676
        if state == HoverState.RESUME_HOVER:
            screen.blit(self.resume_hover, (start_x, start_y_resume))
        else:
            screen.blit(self.resume, (start_x, start_y_resume))

        if state == HoverState.EXIT_HOVER:
            screen.blit(self.exit_hover, (start_x, start_y_exit))
        else:
            screen.blit(self.exit, (start_x, start_y_exit))

    def add_continue_button(self, state: HoverState,
                            screen: pygame.Surface) -> None:
        """Draw the continue button.

        Args:
            state: The current hover state.
            screen: The surface used for drawing.
        """
        start_x: int = 784
        start_y: int = 772
        if state == HoverState.CONTINUE_HOVER:
            screen.blit(self.continue_hover, (start_x, start_y))
        else:
            screen.blit(self.continu, (start_x, start_y))

    def add_back_button(self, state: HoverState,
                        screen: pygame.Surface) -> None:
        """Draw the back button.

        Args:
            state: The current hover state.
            screen: The surface used for drawing.
        """
        start_x: int = 816
        start_y: int = 897
        if state == HoverState.BACK_HOVER:
            screen.blit(self.back_hover, (start_x, start_y))
        else:
            screen.blit(self.back, (start_x, start_y))
