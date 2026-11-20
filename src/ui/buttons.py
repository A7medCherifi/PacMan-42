import pygame
from src.states import HoverState


class Buttons:
    def __init__(self) -> None:
        self.background_x = 1920
        self.start = pygame.image.load("assets/menu/start.png")
        self.start_hover = pygame.image.load("assets/menu/start_hover.png")
        self.help = pygame.image.load("assets/menu/help.png")
        self.help_hover = pygame.image.load("assets/menu/help_hover.png")
        self.scores = pygame.image.load("assets/menu/scores.png")
        self.scores_hover = pygame.image.load("assets/menu/scores_hover.png")
        self.exit = pygame.image.load("assets/menu/exit.png")
        self.exit_hover = pygame.image.load("assets/menu/exit_hover.png")
        self.pause = pygame.image.load("assets/menu/pause.png")
        self.pause_hover = pygame.image.load("assets/menu/pause_hover.png")
        self.resume = pygame.image.load("assets/menu/resume.png")
        self.resume_hover = pygame.image.load("assets/menu/resume_hover.png")
        self.continu = pygame.image.load("assets/menu/continue.png")
        self.continue_hover = pygame.image.load(
            "assets/menu/continue_hover.png"
        )
        self.back = pygame.image.load("assets/menu/back.png")
        self.back_hover = pygame.image.load("assets/menu/back_hover.png")

    def __start_buttoms(self, state: HoverState, screen: pygame.Surface,
                        start_x: int) -> None:
        center_x = (self.background_x / 2) - (start_x / 2)
        if state != HoverState.START_HOVER:
            screen.blit(self.start, (center_x, 400))
        else:
            screen.blit(self.start_hover, (center_x, 400))

    def __score_buttoms(self, state: HoverState,
                        screen: pygame.Surface, start_x: int) -> None:
        center_x = (self.background_x / 2) - (start_x / 2)
        if state != HoverState.SCORES_HOVER:
            screen.blit(self.scores, (center_x, 493))
        else:
            screen.blit(self.scores_hover, (center_x, 493))

    def __help_buttoms(self, state: HoverState,
                       screen: pygame.Surface, start_x: int) -> None:
        center_x = (self.background_x / 2) - (start_x / 2)
        if state != HoverState.HELP_HOVER:
            screen.blit(self.help, (center_x, 583))
        else:
            screen.blit(self.help_hover, (center_x, 583))

    def __exit_buttoms(self, state: HoverState,
                       screen: pygame.Surface, start_x: int) -> None:
        center_x = (self.background_x / 2) - (start_x / 2)
        if state != HoverState.EXIT_HOVER:
            screen.blit(self.exit, (center_x, 673))
        else:
            screen.blit(self.exit_hover, (center_x, 673))

    def blitting_buttoms(self, state: HoverState,
                         screen: pygame.Surface) -> None:
        self.__start_buttoms(state, screen, 288)
        self.__score_buttoms(state, screen, 288)
        self.__help_buttoms(state, screen, 288)
        self.__exit_buttoms(state, screen, 288)

    def add_pause_button(self, state: HoverState,
                         screen: pygame.Surface) -> None:
        if state == HoverState.PAUSE_HOVER:
            screen.blit(self.pause_hover, (56, 56))
        else:
            screen.blit(self.pause, (56, 56))

    def add_pause_popup_buttons(self, state: HoverState,
                                screen: pygame.Surface) -> None:
        start_x = 816
        start_y_resume = 572
        start_y_exit = 676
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
        start_x = 784
        start_y = 772
        if state == HoverState.CONTINUE_HOVER:
            screen.blit(self.continue_hover, (start_x, start_y))
        else:
            screen.blit(self.continu, (start_x, start_y))

    def add_back_button(self, state: HoverState,
                        screen: pygame.Surface) -> None:
        start_x = 816
        start_y = 897
        if state == HoverState.BACK_HOVER:
            screen.blit(self.back_hover, (start_x, start_y))
        else:
            screen.blit(self.back, (start_x, start_y))
