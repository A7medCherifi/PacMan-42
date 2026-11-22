import pygame

from src.paths import asset


class PlayerImages:
    """Load and store every sprite used to draw Pac-Man.

    Has the walking frames for each direction (up, down, left, right),
    in four mouth states (closed, small, half, wide), and the five frames
    of the death animation.
    """
    def __init__(self) -> None:
        """Load all player images from the assets folder.

        File paths are built with asset(), so they work both when running
        from source and from the packaged executable.
        """
        self.player_up_close = pygame.image.load(
            asset("player/pacman_eyes_up_closed.png")
        )
        self.player_up_small = pygame.image.load(
            asset("player/pacman_eyes_up_small.png")
        )
        self.player_up_half = pygame.image.load(
            asset("player/pacman_eyes_up_half.png")
        )
        self.player_up_wide = pygame.image.load(
            asset("player/pacman_eyes_up_wide.png")
        )

        self.player_down_close = pygame.image.load(
            asset("player/pacman_eyes_down_closed.png")
        )
        self.player_down_small = pygame.image.load(
            asset("player/pacman_eyes_down_small.png")
        )
        self.player_down_half = pygame.image.load(
            asset("player/pacman_eyes_down_half.png")
        )
        self.player_down_wide = pygame.image.load(
            asset("player/pacman_eyes_down_wide.png")
        )

        self.player_left_close = pygame.image.load(
            asset("player/pacman_eyes_left_closed.png")
        )
        self.player_left_small = pygame.image.load(
            asset("player/pacman_eyes_left_small.png")
        )
        self.player_left_half = pygame.image.load(
            asset("player/pacman_eyes_left_half.png")
        )
        self.player_left_wide = pygame.image.load(
            asset("player/pacman_eyes_left_wide.png")
        )

        self.player_right_close = pygame.image.load(
            asset("player/pacman_eyes_right_closed.png")
        )
        self.player_right_small = pygame.image.load(
            asset("player/pacman_eyes_right_small.png")
        )
        self.player_right_half = pygame.image.load(
            asset("player/pacman_eyes_right_half.png")
        )
        self.player_right_wide = pygame.image.load(
            asset("player/pacman_eyes_right_wide.png")
        )

        self.player_death1 = pygame.image.load(
            asset("player_death/death_1.png")
        )
        self.player_death2 = pygame.image.load(
            asset("player_death/death_2.png")
        )
        self.player_death3 = pygame.image.load(
            asset("player_death/death_3.png")
        )
        self.player_death4 = pygame.image.load(
            asset("player_death/death_4.png")
        )
        self.player_death5 = pygame.image.load(
            asset("player_death/death_5.png")
        )
