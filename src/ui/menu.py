import pygame

class MainMenu:
    def __init__(self):
        """
        loading image's to be stored as MainMenu object attribut

        """
        self.background = pygame.image.load("assets/menu/background.png")
        self.title = pygame.image.load("assets/menu/title.png")
        self.scores_bg = pygame.image.load("assets/popups/scores_bg.png")


    def bliting_background(self, screen: pygame.Surface):
        # background_x , background_y = self.background.get_size()
        background_x = 1920
        title_x = 600
        center_x =  (background_x / 2) - (title_x / 2)
        screen.blit(self.background, (0, 0))
        screen.blit(self.title, (center_x, 40))