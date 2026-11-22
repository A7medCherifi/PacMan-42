import pygame

from src.paths import asset


class StatsImages:
    """Load and store every image used to draw the game HUD.

    Has the hearts, the three panels (score, lives, power), the text
    labels, the big digits 0 to 9, and the dot and colon used by the timers.
    """
    def __init__(self) -> None:
        """Load all HUD images from the assets folder.

        File paths are built with asset(), so they work both when running
        from source and from the packaged executable.
        """
        self.heart = pygame.image.load(asset("maze/Heart1.png"))
        self.heart_death = pygame.image.load(asset("maze/Heart_death.png"))

        self.panel_score = pygame.image.load(asset("maze/panel_stats.png"))
        self.panel_lives = pygame.image.load(asset("maze/panel_lives.png"))
        self.panel_power = pygame.image.load(asset("maze/panel_power.png"))

        self.scor_img = pygame.image.load(
            asset("hud/hud_text/labels/score.png")
        )
        self.time_image = pygame.image.load(
            asset("hud/hud_text/labels/time.png")
        )
        self.level = pygame.image.load(asset("hud/hud_text/labels/level.png"))
        self.lives_img = pygame.image.load(
            asset("hud/hud_text/labels/lives.png")
        )
        self.superpacgum = pygame.image.load(
            asset("hud/hud_text/labels/power_pellet.png")
        )
        self.infinity = pygame.image.load(
            asset("hud/hud_text/labels/infinity.png")
        )
        self.numbers = {
            i: pygame.image.load(asset(f"hud/hud_text/big/{i}.png"))
            for i in range(10)
        }
        self.dot = pygame.image.load(asset("hud/hud_text/big/dot.png"))
        self.colon = pygame.image.load(asset("hud/hud_text/labels/colon.png"))
        self.dot = pygame.image.load(asset("hud/hud_text/big/dot.png"))
        self.colon = pygame.image.load(asset("hud/hud_text/labels/colon.png"))
