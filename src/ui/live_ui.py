import pygame
from src.ui.maze.maze_ui import MazeUI


class GameStats:
    def __init__(self, maze:MazeUI, screen:pygame.Surface):
        self.screen =  screen
        self.heart1 = pygame.image.load("assets/maze/Heart1.png")
        self.heart2 = pygame.image.load("assets/maze/Heart2.png")
        self.heart3 = pygame.image.load("assets/maze/Heart3.png")
        self.heart_death = pygame.image.load("assets/maze/Heart_death.png")
        self.panel_score = pygame.image.load("assets/maze/panel_score.png")
        self.panel_lives = pygame.image.load("assets/maze/panel_lives.png")
        self.panel_lives_width_height = (190, 118)
        self.panel_scores_width_height = (190, 190)
    
        self.maze = maze
    
    def get_start_score(self):
        # print(type(self.maze))
        px_x,    px_y = self.maze.px_x - self.panel_scores_width_height[1], self.maze.px_y
        start_px_x =  px_x // 2
        self.screen.blit(self.panel_score, (start_px_x, px_y))
        
        