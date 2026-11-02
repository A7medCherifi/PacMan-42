from src.ui.maze.maze_ui import MazeUI
from src.states import KeyState
from src.core.maze.gum import Gum
import pygame



class Player():
    def __init__(self, maze:MazeUI, gum:Gum):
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

            self.maze = maze
            self.gum = Gum
            self.pacman_x = (self.maze.w // 2)
            self.pacman_y = (self.maze.h // 2)
            self.pacman_px_x = self.pacman_x * self.maze.cell_size + self.maze.px_x
            self.pacman_px_y = self.pacman_y * self.maze.cell_size + self.maze.px_y
            self.is_key_pressed = False
            self.current_photo = self.player_up_close
            self.direction = None
            self.next_direction = None
            self.target = 0
            self.last_pressed =[]






    def checking_target(self, position, x_or_y, photos):
        if self.target == 0:
            self.current_photo = photos[0]
            self.target += 3
        elif 0 < self.target <= 15:
            self.current_photo =  photos[1]
            if x_or_y == "y":
                self.pacman_px_y += self.target * position
            else:
                 self.pacman_px_x += self.target * position
            self.target += 3
        elif 15 <= self.target < 30:
            self.current_photo = photos[2]
            if x_or_y == "y":
                self.pacman_px_y += self.target * position
            else:
                self.pacman_px_x += self.target * position
            self.target += 3

        elif 30 <= self.target < 50:
            self.current_photo = photos[3]
            if x_or_y == "y":
                self.pacman_px_y += self.target * position
            else:
                self.pacman_px_x += self.target * position
            self.target += 3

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
            self.checking_target(1, 'x', [self.player_right_close, self.player_right_small, self.player_right_half, self.player_right_wide])
            
        elif self.direction == KeyState.LEFT_KEY:
            self.checking_target(-1, 'x', [self.player_left_close, self.player_left_small, self.player_left_half, self.player_left_wide])
            
        elif self.direction == KeyState.UP_KEY:
            self.checking_target(-1, 'y', [self.player_up_close, self.player_up_small, self.player_up_half, self.player_up_wide])
        elif self.direction == KeyState.DOWN_KEY:
             self.checking_target(1, 'y', [self.player_down_close, self.player_down_small, self.player_down_half, self.player_down_wide])
         
    def moving_up(self, current_cell):

            if current_cell.check_is_wall_open("top"):
                self.changing_position()
            else:
                self.current_photo = self.player_up_close
                self.pacman_px_x, self.pacman_px_y = current_cell.center_item(36)
               # self.screen.blit(self.current_photo, (self.pacman_px_x, self.pacman_px_y))
        
    def moving_down(self, current_cell):
            if current_cell.check_is_wall_open("bottom"):
                self.changing_position()
            else:
                self.current_photo = self.player_down_close
                self.pacman_px_x, self.pacman_px_y = current_cell.center_item(36)


    def moving_left(self, current_cell):
        if current_cell.check_is_wall_open("left"):
            self.changing_position()
        else:
            self.current_photo = self.player_left_close
            self.pacman_px_x, self.pacman_px_y = current_cell.center_item(36)

    def moving_right(self, current_cell):
        if current_cell.check_is_wall_open("right"):
            self.changing_position()
        else:
            self.current_photo = self.player_right_close
            self.pacman_px_x, self.pacman_px_y = current_cell.center_item(36)

    def get_pacman_position(self):
        position = self.maze.grid[self.pacman_y][self.pacman_x]
        return position

    def play_pac_man(self, key_state):
        # self.run_maze()
        current_cell = self.maze.grid[self.pacman_y][self.pacman_x]
        if current_cell.has_gum:
            current_cell.has_gum = False
        self.pacman_px_x, self.pacman_px_y = current_cell.center_item(36)
        
        if self.target == 0 :
            self.direction =  key_state
        if self.direction == KeyState.UP_KEY:

            self.moving_up(current_cell)
        elif self.direction == KeyState.DOWN_KEY:
             self.moving_down(current_cell)
        elif self.direction == KeyState.LEFT_KEY:
             self.moving_left(current_cell)
        elif self.direction == KeyState.RIGHT_KEY:
             self.moving_right(current_cell)
        self.maze.screen.blit(self.current_photo, (self.pacman_px_x, self.pacman_px_y))
