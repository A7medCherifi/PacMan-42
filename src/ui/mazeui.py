import pygame
from src.states import ScreenState


class MazeUi:
    def __init__(self):
        self.maze_background = pygame.image.load("assets/maze/maze_background.png")


    def blit_maze_background(self, screen: pygame.Surface, state):
        if state == ScreenState.MAZE_WINDOW:
            screen.blit(self.maze_background, (0, 0))