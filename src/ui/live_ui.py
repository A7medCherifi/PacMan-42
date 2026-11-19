import pygame
from src.ui.maze.maze_ui import MazeUI

from src.states import KeyState
import time


class StatsImages:
    def __init__(self):
        
        self.heart = pygame.image.load("assets/maze/Heart1.png")
        self.heart_death = pygame.image.load("assets/maze/Heart_death.png")

        self.panel_score = pygame.image.load("assets/maze/panel_stats.png")
        self.panel_lives = pygame.image.load("assets/maze/panel_lives.png")
        self.panel_power = pygame.image.load("assets/maze/panel_power.png")

        self.scor_img = pygame.image.load("assets/hud/hud_text/labels/score.png")
        self.time_image = pygame.image.load("assets/hud/hud_text/labels/time.png")
        self.level = pygame.image.load("assets/hud/hud_text/labels/level.png")
        self.lives_img = pygame.image.load("assets/hud/hud_text/labels/lives.png")
        self.superpacgum = pygame.image.load("assets/hud/hud_text/labels/power_pellet.png")
        self.infinity = pygame.image.load("assets/hud/hud_text/labels/infinity.png")
        self.numbers = {
            i: pygame.image.load(f'assets/hud/hud_text/big/{i}.png') for i in range(10)
        }
        self.dot = pygame.image.load("assets/hud/hud_text/big/dot.png")
        self.colon = pygame.image.load("assets/hud/hud_text/labels/colon.png")
        self.dot = pygame.image.load("assets/hud/hud_text/big/dot.png")
        self.colon = pygame.image.load("assets/hud/hud_text/labels/colon.png")


class GameStats:
    def __init__(self, maze:MazeUI, screen:pygame.Surface, parsing):



        self.stats_images = StatsImages()
        self.screen =  screen
        self.numbe_width = pygame.image.load(f'assets/hud/hud_text/big/0.png').get_width() 
        self.panel_lives_width_height = (190, 118)
        self.panel_scores_width_height = (190, 250)
        self.score_px_x = 0
        self.score_px_y = 0
        self.live_px_x = 0
        self.live_px_y = 0
        self.maze = maze
        self.parsing = parsing
        self.start_time = 0
        self.pause_time = 0
        self.tim = 1
        self.nb_center_y = 0

    

    def get_start_score(self,levels, scores):
        # print(type(self.maze)
    
        self.score_px_x, self.score_px_y = (self.maze.px_x - self.panel_scores_width_height[0]) // 2 , self.maze.px_y + self.maze.h * 50 //2

        self.score_px_y = self.score_px_y - (self.panel_scores_width_height[1] // 2)
        self.screen.blit(self.stats_images.panel_score, (self.score_px_x, self.score_px_y))
        self.score_px_x = self.score_px_x + self.panel_scores_width_height[0] // 2 - 66 //2 

        self.screen.blit(self.stats_images.scor_img, (self.score_px_x, self.score_px_y + 15))
        self.screen.blit(self.stats_images.level, (self.score_px_x, self.score_px_y + 95))
        if levels < 10:
            self.screen.blit(self.stats_images.numbers[levels], (self.score_px_x + 20, self.score_px_y + 120))
        elif levels == 10:
            self.screen.blit(self.stats_images.numbers[1], (self.score_px_x + 10, self.score_px_y + 120))
            self.screen.blit(self.stats_images.numbers[0], (self.score_px_x + 30, self.score_px_y + 120))
        d = 0
        for i in str(scores):
            if len(str(scores)) == 1:
                self.screen.blit(self.stats_images.numbers[int(i)], ((self.score_px_x + 20) + d, self.score_px_y + 45))
            elif len(str(scores)) == 2:
                self.screen.blit(self.stats_images.numbers[int(i)], ((self.score_px_x + 10) + d, self.score_px_y + 45))
            elif len(str(scores)) == 4:
                self.screen.blit(self.stats_images.numbers[int(i)], ((self.score_px_x - 15) + d, self.score_px_y + 45))
            elif len(str(scores)) == 5:

                self.screen.blit(self.stats_images.numbers[int(i)], ((self.score_px_x - 25) + d, self.score_px_y + 45))
            elif len(str(scores)) == 6:
                self.screen.blit(self.stats_images.numbers[int(i)], ((self.score_px_x - 40) + d, self.score_px_y + 45))
            else:
                self.screen.blit(self.stats_images.numbers[int(i)], ((self.score_px_x - 5) + d, self.score_px_y + 45))
            d += 25

        
        self.screen.blit(self.stats_images.time_image, (self.score_px_x, self.score_px_y + 175)) 
        
    
    def get_live_score(self):
        end_maze_x = self.maze.px_x + (self.maze.w * 50)

        end_maze_y = self.maze.px_y + self.maze.h * 50 //2
        # print(end_maze_y)
      
        self.live_px_x, self.live_px_y = end_maze_x + self.panel_lives_width_height[0], end_maze_y - (self.panel_scores_width_height[1] // 2)
        lives_x = self.live_px_x + self.panel_lives_width_height[0] // 2 - 66 // 2

        self.screen.blit(self.stats_images.panel_lives, (self.live_px_x, self.live_px_y))
        self.screen.blit(self.stats_images.lives_img, (lives_x, self.live_px_y + 20))
        
    
    def get_power_time(self):
        p_y = self.live_px_y + 110
        center_y = (p_y + self.stats_images.panel_power.get_height() // 2) - (self.stats_images.superpacgum.get_height() // 2)
        self.nb_center_y = (p_y + self.stats_images.panel_power.get_height() // 2) - (self.stats_images.numbers[0].get_height() // 2)
        self.screen.blit(self.stats_images.panel_power, (self.live_px_x, p_y))
        self.screen.blit(self.stats_images.superpacgum, (self.live_px_x + 17, center_y))
        # self.screen.blit(self.numbers[0], (self.live_px_x + 105, self.nb_center_y - 1  ) )
        # self.screen.blit(self.dot, (self.live_px_x + 130, self.nb_center_y - 2) )
        # self.screen.blit(self.numbers[2], (self.live_px_x + 138, self.nb_center_y - 1  ) )
        #self.screen.blit(self.power , (self.live_px_x + 40, self.live_px_y +127))\

    def super_pacgum_timer(self, start_superpacgum, has_superpacgum):
            if has_superpacgum:
                remain = time.time() - start_superpacgum
                time_now = f"{max(0.0, 10 - remain):.1f}"
                second, ms = time_now.split('.')
                if int(second) == 10:
                        self.screen.blit(self.stats_images.numbers[1], (self.live_px_x + 90, self.nb_center_y - 1  ) )
                        self.screen.blit(self.stats_images.numbers[0], (self.live_px_x + 105, self.nb_center_y - 1  ) )
                        self.screen.blit(self.stats_images.numbers[0], (self.live_px_x + 138, self.nb_center_y - 1  ) )
                else:
                    self.screen.blit(self.stats_images.numbers[int(second)], (self.live_px_x + 105, self.nb_center_y - 1  ) )
                    self.screen.blit(self.stats_images.dot, (self.live_px_x + 130, self.nb_center_y - 2) )
                    self.screen.blit(self.stats_images.numbers[int(ms)], (self.live_px_x + 138, self.nb_center_y - 1  ) )
            else:
                self.screen.blit(self.stats_images.numbers[0], (self.live_px_x + 105, self.nb_center_y - 1  ) )
                self.screen.blit(self.stats_images.dot, (self.live_px_x + 130, self.nb_center_y - 2) )
                self.screen.blit(self.stats_images.numbers[0], (self.live_px_x + 138, self.nb_center_y - 1  ) )

    
    def blitting_hearts(self, lives):
        if lives == 3:
            #print("hello")
            self.screen.blit(self.stats_images.heart, (self.live_px_x + 30 , self.live_px_y + 30 ))
            self.screen.blit(self.stats_images.heart, (self.live_px_x + 70 , self.live_px_y + 30 ))
            self.screen.blit(self.stats_images.heart, (self.live_px_x + 110 , self.live_px_y + 30))
        elif lives == 2:
    
            self.screen.blit(self.stats_images.heart, (self.live_px_x + 30 , self.live_px_y + 30))
            self.screen.blit(self.stats_images.heart, (self.live_px_x + 70 , self.live_px_y +30))
            self.screen.blit(self.stats_images.heart_death, (self.live_px_x + 110 , self.live_px_y + 30))
        elif lives == 1:
            self.screen.blit(self.stats_images.heart, (self.live_px_x + 30 , self.live_px_y + 30))
            self.screen.blit(self.stats_images.heart_death, (self.live_px_x + 70 , self.live_px_y + 30))
            self.screen.blit(self.stats_images.heart_death, (self.live_px_x + 110 , self.live_px_y + 30 ))
        elif lives == 0:
            self.screen.blit(self.stats_images.heart_death, (self.live_px_x + 30 , self.live_px_y + 30))
            self.screen.blit(self.stats_images.heart_death, (self.live_px_x + 70 , self.live_px_y + 30))
            self.screen.blit(self.stats_images.heart_death, (self.live_px_x + 110 , self.live_px_y + 30))
        else:
            self.screen.blit(self.stats_images.infinity, (self.live_px_x + 65 , self.live_px_y + 50))

    def timer(self, key_state):
        if key_state == KeyState.PAUSE:
            if self.pause_time == 0:
                self.pause_time =  time.time()
        else:
            if self.pause_time != 0:
                self.start_time += time.time() - self.pause_time
                self.pause_time = 0
            t = time.time()  - self.start_time
            self.tim = self.parsing.level_max_time  - int(t)
            minute = self.tim // 60
            second = self.tim % 60

            for j in str(minute):
        
                self.screen.blit(self.stats_images.numbers[int(j)], ((self.score_px_x - 10) , self.score_px_y + 200))
                self.screen.blit(self.stats_images.colon, ((self.score_px_x + 18) , self.score_px_y + 205))
                d = 0
                for i in str(second):
                    if len(str(second)) == 1:
                        self.screen.blit(self.stats_images.numbers[0], ((self.score_px_x + 33), self.score_px_y + 200))
                        self.screen.blit(self.stats_images.numbers[int(i)], ((self.score_px_x + 33) + 25, self.score_px_y + 200))
                    else:
                        self.screen.blit(self.stats_images.numbers[int(i)], ((self.score_px_x + 33) + d, self.score_px_y + 200))

                    d += 25
        



    
    def blitting_score_live(self, lives, levels, scores, key_state, start_super_pacgum, has_superpacgum):
        self.get_start_score(levels, scores)
        self.get_live_score()
        self.get_power_time() 
        self.blitting_hearts(lives)
        self.super_pacgum_timer(start_super_pacgum, has_superpacgum)
        self.timer(key_state)
        