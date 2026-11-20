import pygame


class StatsImages:
    def __init__(self) -> None:

        self.heart = pygame.image.load("assets/maze/Heart1.png")
        self.heart_death = pygame.image.load("assets/maze/Heart_death.png")

        self.panel_score = pygame.image.load("assets/maze/panel_stats.png")
        self.panel_lives = pygame.image.load("assets/maze/panel_lives.png")
        self.panel_power = pygame.image.load("assets/maze/panel_power.png")

        self.scor_img = pygame.image.load(
            "assets/hud/hud_text/labels/score.png"
        )
        self.time_image = pygame.image.load(
            "assets/hud/hud_text/labels/time.png"
        )
        self.level = pygame.image.load("assets/hud/hud_text/labels/level.png")
        self.lives_img = pygame.image.load(
            "assets/hud/hud_text/labels/lives.png"
        )
        self.superpacgum = pygame.image.load(
            "assets/hud/hud_text/labels/power_pellet.png"
        )
        self.infinity = pygame.image.load(
            "assets/hud/hud_text/labels/infinity.png"
        )
        self.numbers = {
            i: pygame.image.load(f"assets/hud/hud_text/big/{i}.png")
            for i in range(10)
        }
        self.dot = pygame.image.load("assets/hud/hud_text/big/dot.png")
        self.colon = pygame.image.load("assets/hud/hud_text/labels/colon.png")
        self.dot = pygame.image.load("assets/hud/hud_text/big/dot.png")
        self.colon = pygame.image.load("assets/hud/hud_text/labels/colon.png")
