import pygame
from src.ui.maze.maze_ui import MazeUI


class GameStats:
    def __init__(self, maze:MazeUI, screen:pygame.Surface):
        self.screen =  screen
        self.heart1 = pygame.image.load("assets/maze/Heart1.png")
        self.heart2 = pygame.image.load("assets/maze/Heart2.png")
        self.heart3 = pygame.image.load("assets/maze/Heart3.png")
        self.heart_death = pygame.image.load("assets/maze/Heart_death.png")
        self.panel_score = pygame.image.load("assets/maze/panel_stats.png")
        self.panel_lives = pygame.image.load("assets/maze/panel_lives.png")
        self.panel_power = pygame.image.load("assets/maze/panel_power.png")
        self.scor_img = pygame.image.load("assets/hud/hud_text/labels/score.png")
        self.time_image = pygame.image.load("assets/hud/hud_text/labels/time.png")
        self.level = pygame.image.load("assets/hud/hud_text/labels/level.png")
        self.lives_img = pygame.image.load("assets/hud/hud_text/labels/lives.png")
        self.power = pygame.image.load("assets/hud/hud_text/labels/power.png")
        self.numbers = {
            i: f"{pygame.image.load(f'assets/hud/hud_text/big/{i}.png')}.png" for i in range(10)
        }
        self.panel_lives_width_height = (190, 118)
        self.panel_scores_width_height = (190, 250)
        self.score_px_x = 0
        self.score_px_y = 0
        self.live_px_x = 0
        self.live_px_y = 0
        self.maze = maze
        self.superpacgum = pygame.image.load("assets/gum/superpacgum_24.png")
        
    

    def get_start_score(self):
        # print(type(self.maze)
    
        self.score_px_x, self.score_px_y = (self.maze.px_x - self.panel_scores_width_height[0]) // 2 , self.maze.px_y + self.maze.h * 50 //2
        #self.score_px_x, self.score_px_y = (self.maze.px_x - self.panel_scores_width_height[0]) // 2 , self.maze.px_y +( self.maze.h+1) * 50 //2
        # print(self.maze.w)
        self.score_px_y = self.score_px_y - (self.panel_scores_width_height[1] // 2)
        self.screen.blit(self.panel_score, (self.score_px_x, self.score_px_y))
        score_x = self.score_px_x + self.panel_scores_width_height[0] // 2 - 66 //2 
        time_x = self.score_px_x + self.panel_scores_width_height[0] // 2 - 52 //2
        self.screen.blit(self.scor_img, (score_x, self.score_px_y + 15))
        self.screen.blit(self.level, (score_x, self.score_px_y + 95))
        self.screen.blit(self.time_image, (score_x, self.score_px_y + 175))
        
    
    def get_live_score(self):
        end_maze_x = self.maze.px_x + (self.maze.w * 50)

        end_maze_y = self.maze.px_y + self.maze.h * 50 //2
        # print(end_maze_y)
      
        self.live_px_x, self.live_px_y = end_maze_x + self.panel_lives_width_height[0], end_maze_y - (self.panel_scores_width_height[1] // 2)
        lives_x = self.live_px_x + self.panel_lives_width_height[0] // 2 - 66 // 2

        self.screen.blit(self.panel_lives, (self.live_px_x, self.live_px_y))
        self.screen.blit(self.lives_img, (lives_x, self.live_px_y + 20))
        
    
    def get_power_time(self):
        self.screen.blit(self.panel_power, (self.live_px_x, self.live_px_y + 110))
        self.screen.blit(self.superpacgum, (self.live_px_x + 10, self.live_px_y +120))
        self.screen.blit(self.power , (self.live_px_x + 40, self.live_px_y +127))
    
    
    def blitting_hearts(self, lives):
        if lives == 3:
            #print("hello")
            self.screen.blit(self.heart1, (self.live_px_x + 30 , self.live_px_y + 30 ))
            self.screen.blit(self.heart1, (self.live_px_x + 70 , self.live_px_y + 30 ))
            self.screen.blit(self.heart1, (self.live_px_x + 110 , self.live_px_y + 30))
        elif lives == 2:
    
            self.screen.blit(self.heart1, (self.live_px_x + 30 , self.live_px_y + 30))
            self.screen.blit(self.heart1, (self.live_px_x + 70 , self.live_px_y +30))
            self.screen.blit(self.heart_death, (self.live_px_x + 110 , self.live_px_y + 30))
        elif lives == 1:
            self.screen.blit(self.heart1, (self.live_px_x + 30 , self.live_px_y + 30))
            self.screen.blit(self.heart_death, (self.live_px_x + 70 , self.live_px_y + 30))
            self.screen.blit(self.heart_death, (self.live_px_x + 110 , self.live_px_y + 30 ))
        else:
            self.screen.blit(self.heart_death, (self.live_px_x + 30 , self.live_px_y + 30))
            self.screen.blit(self.heart_death, (self.live_px_x + 70 , self.live_px_y + 30))
            self.screen.blit(self.heart_death, (self.live_px_x + 110 , self.live_px_y + 30))
            
            
            
    
    
    def blitting_score_live(self, lives):
        self.get_start_score()
        self.get_live_score()
        self.get_power_time()
        self.blitting_hearts(lives)
        