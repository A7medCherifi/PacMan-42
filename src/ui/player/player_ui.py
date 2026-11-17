from src.ui.maze.maze_ui import MazeUI
from src.states import KeyState
from src.core.maze.gum import Gum
from src.core.ghosts.ghost_core import GhostCore

import pygame
import time
import json

class PayerImage():
    def __init__(self):
            self.player_up_close = pygame.image.load("assets/player/pacman_eyes_up_closed.png")
            self.player_up_small = pygame.image.load("assets/player/pacman_eyes_up_small.png")
            self.player_up_half = pygame.image.load("assets/player/pacman_eyes_up_half.png")
            self.player_up_wide = pygame.image.load("assets/player/pacman_eyes_up_wide.png")

            self.player_down_close = pygame.image.load("assets/player/pacman_eyes_down_closed.png")
            self.player_down_small = pygame.image.load("assets/player/pacman_eyes_down_small.png")
            self.player_down_half = pygame.image.load("assets/player/pacman_eyes_down_half.png")
            self.player_down_wide = pygame.image.load("assets/player/pacman_eyes_down_wide.png")

            self.player_left_close = pygame.image.load("assets/player/pacman_eyes_left_closed.png")
            self.player_left_small = pygame.image.load("assets/player/pacman_eyes_left_small.png")
            self.player_left_half = pygame.image.load("assets/player/pacman_eyes_left_half.png")
            self.player_left_wide = pygame.image.load("assets/player/pacman_eyes_left_wide.png")

            self.player_right_close = pygame.image.load("assets/player/pacman_eyes_right_closed.png")
            self.player_right_small = pygame.image.load("assets/player/pacman_eyes_right_small.png")
            self.player_right_half = pygame.image.load("assets/player/pacman_eyes_right_half.png")
            self.player_right_wide = pygame.image.load("assets/player/pacman_eyes_right_wide.png")

            self.player_death1 = pygame.image.load("assets/player_death/death_1.png")
            self.player_death2 = pygame.image.load("assets/player_death/death_2.png")
            self.player_death3 = pygame.image.load("assets/player_death/death_3.png")
            self.player_death4 = pygame.image.load("assets/player_death/death_4.png")
            self.player_death5 = pygame.image.load("assets/player_death/death_5.png")

class Player():
    def __init__(self, maze:MazeUI, gum:Gum, parsing):

            self.photos = PayerImage()
            
            self.maze = maze
            self.gum = gum
            self.ghost_core = GhostCore(45)
            self.pacman_x = (self.maze.w // 2)
            self.pacman_y = (self.maze.h // 2)
            self.pacman_px_x = self.pacman_x * self.maze.cell_size + self.maze.px_x
            self.pacman_px_y = self.pacman_y * self.maze.cell_size + self.maze.px_y

            self.current_photo = self.photos.player_up_close
            self.direction = None
            self.pacman_has_supergum = False
            self.target = 0
            self.score = 0
            self.is_pacman_death = False
            self.flag = False
            self.key = None
            self.pacgum_time  = 0
            self.death_time = 0
            self.time_seted = False
            
           # self.lives = 3
            self.game_data = parsing
    




    # def __opening_json(self):
    #     with open("config.josn", 'r') as f:
    #         return json.load(f)

    def checking_target(self, position, x_or_y, photos):
        if self.target == 0:
            self.current_photo = photos[0]
            self.target += 4
        elif 0 < self.target <= 15:
            self.current_photo =  photos[1]
            if x_or_y == "y":
                self.pacman_px_y += self.target * position
            else:
                 self.pacman_px_x += self.target * position
            self.target += 4
        elif 15 <= self.target < 30:
            self.current_photo = photos[2]
            if x_or_y == "y":
                self.pacman_px_y += self.target * position
            else:
                self.pacman_px_x += self.target * position
            self.target += 4

        elif 30 <= self.target < 50:
            self.current_photo = photos[3]
            if x_or_y == "y":
                self.pacman_px_y += self.target * position
            else:
                self.pacman_px_x += self.target * position
            self.target += 4

        elif self.target >= 50:
            if x_or_y == "y":
                self.pacman_y += position
            else:
                 self.pacman_x += position
            self.current_photo =  photos[0]
            current_cell =  self.maze.grid[self.pacman_y][self.pacman_x]
            self.pacman_px_x, self.pacman_px_y = current_cell.center_item(36)
            self.target = 0

         
    def changing_position(self):
        if self.direction == KeyState.RIGHT_KEY:
            self.checking_target(1, 'x', [self.photos.player_right_close, self.photos.player_right_small, self.photos.player_right_half, self.photos.player_right_wide])
            
        elif self.direction == KeyState.LEFT_KEY:
            self.checking_target(-1, 'x', [self.photos.player_left_close, self.photos.player_left_small, self.photos.player_left_half, self.photos.player_left_wide])
            
        elif self.direction == KeyState.UP_KEY:
            self.checking_target(-1, 'y', [self.photos.player_up_close, self.photos.player_up_small, self.photos.player_up_half, self.photos.player_up_wide])
        elif self.direction == KeyState.DOWN_KEY:
             self.checking_target(1, 'y', [self.photos.player_down_close, self.photos.player_down_small, self.photos.player_down_half, self.photos.player_down_wide])
         
    def moving_up(self, current_cell):

            if current_cell.check_is_wall_open("top"):
                self.changing_position()
            else:
                self.current_photo = self.photos.player_up_close
                self.pacman_px_x, self.pacman_px_y = current_cell.center_item(36)
               # self.screen.blit(self.current_photo, (self.pacman_px_x, self.pacman_px_y))
        
    def moving_down(self, current_cell):
            if current_cell.check_is_wall_open("bottom"):
                self.changing_position()
            else:
                self.current_photo = self.photos.player_down_close
                self.pacman_px_x, self.pacman_px_y = current_cell.center_item(36)


    def moving_left(self, current_cell):
        if current_cell.check_is_wall_open("left"):
            self.changing_position()
        else:
            self.current_photo = self.photos.player_left_close
            self.pacman_px_x, self.pacman_px_y = current_cell.center_item(36)

    def moving_right(self, current_cell):
        if current_cell.check_is_wall_open("right"):
            self.changing_position()
        else:
            self.current_photo = self.photos.player_right_close
            self.pacman_px_x, self.pacman_px_y = current_cell.center_item(36)

    def get_pacman_position(self):
        position = self.maze.grid[self.pacman_y][self.pacman_x]
        return position

    def check_if_pacman_died(self, ghosts, lives:int):
        for ghost in ghosts:
            # print("h")
            pacman_pixels = self.pacman_px_x , self.pacman_px_y
            if ghost.freeze:
                continue
            if not ghost.runaway:   
                if not self.is_pacman_death:
                    if self.ghost_core.check_if_died(ghost, pacman_pixels):
                        self.death_time = time.time()
                        self.is_pacman_death =  True
                        lives -= 1
                        #print(self.lives)
                        return lives
        return lives
        #self.is_pacman_death = False

    def death_animation(self):
        if self.is_pacman_death:
            # self.direction = None
            if time.time() - self.death_time <= 0.4:
                self.current_photo = self.photos.player_death1
            elif 0.4 < time.time() - self.death_time <=0.8:
                self.current_photo = self.photos.player_death2
            elif 0.8 < time.time() - self.death_time <=1.2:
                self.current_photo = self.photos.player_death3
            elif 1.2 < time.time() - self.death_time <=1.6:
                self.current_photo = self.photos.player_death4
            elif  1.6 < time.time() - self.death_time <=2:
                self.current_photo = self.photos.player_death5

            #self.maze.screen.blit(self.current_photo, (self.pacman_px_x, self.pacman_px_y))
        if time.time() - self.death_time > 2:
            self.is_pacman_death = False
    


    def play_pac_man(self, key_state, ghosts):
            # self.run_maze()
            # game_data = self.__opening_json()
            # if self.check_if_pacman_died(ghosts, lives):
            #     lives -= 1
            self.key = key_state
            # flag = False
        # self.death_animation()
            #self.maze.screen.blit(self.current_photo, (self.pacman_px_x, self.pacman_px_y))
            end_time = 0
        
            for ghost in ghosts:
                if ghost.died == True :
                    self.score += self.game_data.points_per_ghost

                
                if self.pacman_has_supergum:
                    ghost.runaway = True
                    end_time = time.time()
                if end_time - self.pacgum_time >= 10:
                    self.pacman_has_supergum = False
                    ghost.runaway = False
                    self.pacgum_time = 0
                    
                if not ghost.runaway:
                    if self.is_pacman_death:
                        self.direction = None
                        # print(self.direction)
                        self.death_animation() 
                        ghost.freeze = True
                        if not self.is_pacman_death:
            
                            for g in ghosts:
                                g.freeze = False
                                self.ghost_core.respown_ghost(g)
                            
                            self.pacman_y = (self.maze.h // 2)
                            self.pacman_x = self.maze.w // 2
                            self.target = 0
                            self.key = KeyState.NOTHING
                            self.flag = True
                            self.current_photo = self.photos.player_up_close
    
            current_cell = self.maze.grid[self.pacman_y][self.pacman_x]
            if current_cell.has_gum:
                current_cell.has_gum = False
            # print("geyig", self.score)
                self.score += self.game_data.points_per_pacgum

            if current_cell.has_superpacgum:
                current_cell.has_superpacgum = False
                self.score += self.game_data.points_per_super_pacgum
                self.pacgum_time = time.time()
                if not ghost.runaway:
                    self.pacman_has_supergum = True
                    # self.score += self.game_data.points_per_super_pacgum
                    #self.pacgum_time = time.time()
                #self.time_seted = True
                # self.score += game_data.get("points_per_super_pacgum", 50)

            self.pacman_px_x, self.pacman_px_y = current_cell.center_item(36)
            if not self.flag:
                if not self.is_pacman_death:
                    if self.target == 0 :
                        # if self.flag:
                        self.direction =  self.key
                # print(self.direction)
                    if self.direction == KeyState.UP_KEY:

                        self.moving_up(current_cell)
                    elif self.direction == KeyState.DOWN_KEY:
                        self.moving_down(current_cell)
                    elif self.direction == KeyState.LEFT_KEY:
                        self.moving_left(current_cell)
                    elif self.direction == KeyState.RIGHT_KEY:
                        self.moving_right(current_cell)
            self.maze.screen.blit(self.current_photo, (self.pacman_px_x, self.pacman_px_y))
        # return self.score