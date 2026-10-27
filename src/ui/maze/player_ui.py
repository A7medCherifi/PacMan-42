from src.ui.maze.maze_ui import MazeUI
import pygame


class PlayerUI(MazeUI):
    def __init__(self, width, height, screen):
            super().__init__(width, height, screen)
            self.player_close = pygame.image.load("assets/player/pacman_closed.png")
            self.player_down_half = pygame.image.load("assets/player/pacman_down_half.png")
            self.player_down_wide = pygame.image.load("assets/player/pacman_down_wide.png")

            self.player_left_half = pygame.image.load("assets/player/pacman_left_half.png")
            self.player_left_wide = pygame.image.load("assets/player/pacman_left_wide.png")

            self.player_right_half = pygame.image.load("assets/player/pacman_right_half.png")
            self.player_right_wide = pygame.image.load("assets/player/pacman_right_wide.png")

            self.player_up_half = pygame.image.load("assets/player/pacman_up_half.png")
            self.player_up_wide = pygame.image.load("assets/player/pacman_up_wide.png")

            self.start_pacman_x = (self.w // 2) * self.cell_size + self.px_x + self._get_pacman_offset(36)
            self.start_pacman_y = (self.h // 2) * self.cell_size + self.px_y + self._get_pacman_offset(36)
            self.target = 0
            self.current_photo = self.player_close


    def moving_pac_man(self, event_type=None, event_key=None):
        # photo = self.player_close
        #
        if event_type == pygame.KEYDOWN:
                if event_key == pygame.K_UP:
                    #while self.target < 50
                    # if 0 <= self.target < 16:
                    if self.target < 32:
                        self.target += 16 
                        self.start_pacman_y -= 16
                    elif self.target == 50:
                         self.target = 0
                    else:
                        self.target += 18
                        self.start_pacman_y -= 18
                        # self.current_photo = self.player_up_half
                    
                        # self.screen.blit(self.current_photo, (self.start_pacman_x , self.start_pacman_y))
                    # if 16 <= self.target < 32:
                    #     self.target += 16
                    #     # self.current_photo = self.player_up_half
                    #     self.start_pacman_y -= 16
                    #     #self.screen.blit(self.current_photo, (self.start_pacman_x , self.start_pacman_y))
                    # if 32 <= self.target < 50:
                    #     self.target += 18
                    #     self.start_pacman_y -= 18
                    #     # self.current_photo = self.player_up_wide
                    #     # self.screen.blit(self.current_photo, (self.start_pacman_x , self.start_pacman_y))
                    # if self.target == 50:
                    #     self.target = 0
                         
                    # self.screen.blit(photo, (self.start_pacman_x , self.start_pacman_y ))
                self.get_current_photo()
    
        self.screen.blit(self.current_photo, (self.start_pacman_x , self.start_pacman_y))

    def get_current_photo(self):
        if  0 < self.target <= 16:
            self.current_photo = self.player_up_half
        elif  16 < self.target <= 32:
            self.current_photo = self.player_up_wide
        elif  32 < self.target <= 50:
            self.current_photo = self.player_close

        

    def moving_pacman(self, event_type=None, event_key=None):
        self.run_maze()
        self.moving_pac_man(event_type, event_key)
    
        
        # print(end_maze_y, end_maze_x)
