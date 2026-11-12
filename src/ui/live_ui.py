import pygame
from src.ui.maze.maze_ui import MazeUI


class GameStats:
    def __init__(self, maze:MazeUI, screen:pygame.Surface):
        self.screen =  screen
        self.heart1 = pygame.image.load("assets/maze/Heart01.png")
        self.heart2 = pygame.image.load("assets/maze/Heart2.png")
        self.heart3 = pygame.image.load("assets/maze/Heart3.png")
        self.heart_death = pygame.image.load("assets/maze/HeartDeath.png")
        self.panel_score = pygame.image.load("assets/maze/panel_score.png")
        self.panel_lives = pygame.image.load("assets/maze/panel_lives.png")
        self.panel_lives_width_height = (190, 118)
        self.panel_scores_width_height = (190, 190)
        self.score_px_x = 0
        self.score_px_y = 0
        self.live_px_x = 0
        self.live_px_y = 0
        self.maze = maze
    

    def get_start_score(self):
        # print(type(self.maze))
        self.score_px_x, self.score_px_y = (self.maze.px_x - self.panel_scores_width_height[1]) // 2 , self.maze.px_y
     
        self.screen.blit(self.panel_score, (self.score_px_x, self.score_px_y))
    
    def get_live_score(self):
        end_maze_x = self.maze.px_x + (self.maze.w * 50)

        end_maze_y = self.maze.px_y 
      
        self.live_px_x, self.live_px_y = end_maze_x + self.panel_lives_width_height[0]//2, end_maze_y

        self.screen.blit(self.panel_lives, (self.live_px_x, self.live_px_y))
    
    
    def blitting_hearts(self, lives):
        if lives == 3:
            #print("hello")
            self.screen.blit(self.heart1, (self.live_px_x + 5 , self.live_px_y ))
            self.screen.blit(self.heart1, (self.live_px_x + 55 , self.live_px_y ))
            self.screen.blit(self.heart1, (self.live_px_x + 105 , self.live_px_y ))
        elif lives == 2:
    
            self.screen.blit(self.heart_death, (self.live_px_x + 5 , self.live_px_y ))
            self.screen.blit(self.heart1, (self.live_px_x + 55 , self.live_px_y ))
            self.screen.blit(self.heart1, (self.live_px_x + 105 , self.live_px_y ))
        elif lives == 1:
            self.screen.blit(self.heart_death, (self.live_px_x + 5 , self.live_px_y ))
            self.screen.blit(self.heart_death, (self.live_px_x + 55 , self.live_px_y ))
            self.screen.blit(self.heart1, (self.live_px_x + 105 , self.live_px_y ))
        else:
            self.screen.blit(self.heart_death, (self.live_px_x + 5 , self.live_px_y ))
            self.screen.blit(self.heart_death, (self.live_px_x + 55 , self.live_px_y ))
            self.screen.blit(self.heart_death, (self.live_px_x + 105 , self.live_px_y ))
            
            
            
    
    
    def blitting_score_live(self, lives):
        self.get_start_score()
        self.get_live_score()
        self.blitting_hearts(lives)