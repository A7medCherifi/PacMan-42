import pygame
from datetime import datetime

from src.ui.menu import MainMenu
from src.ui.buttons import Buttons
from src.states import HoverState, ScreenState, KeyState
from src.core.game import Game
from src.core import Parsing



class GameEngine:
    def __init__(self, screen, config_file):
        pygame.init()
        self.screen = screen
        self.running = True
        self.width = 15
        self.height = 15

        self.hover_state = None
        self.screenstate = ScreenState.MENU_WINDOW
        self.key_state = None
        self.main_menu = MainMenu()
        self.buttons = Buttons()
        self.parsing = Parsing(config_file)
        self.game = Game(self.width, self.height, self.screen)
    
        # self.player =  PlayerUI(self.width, self.height, screen)
        
    def menu_mouse_hover_events(self, event_type):
        """
        check if the mouse on the buttoms to hover so i blit the photo
        """
        if self.screenstate == ScreenState.MENU_WINDOW:
            if event_type == pygame.MOUSEMOTION:
                x, y = pygame.mouse.get_pos()
                if 403 <= y <= 460 and  820 <= x <= 1100:
                    self.hover_state = HoverState.START_HOVER
                elif 497 <= y <= 554 and 820 <= x <= 1100:
                    self.hover_state = HoverState.SCORES_HOVER
                elif 586 <= y <= 635 and 820 <= x <= 1100:
                    self.hover_state = HoverState.HELP_HOVER
                elif 678 <= y <= 733 and 820 <= x <= 1100:
                    self.hover_state = HoverState.EXIT_HOVER
                else:
                    self.hover_state = HoverState.NO_HOVER

    def blitting_background_images(self):
        """blitting all images needed for main menu"""
        self.main_menu.bliting_background(self.screen)
        self.buttons.blitting_buttoms(self.hover_state, self.screen, 288)

    def mouse_click_events(self, event_type):
      """
      switching state/window according to mouse clicks
      """
      background_image = self.main_menu.background
      if self.hover_state == HoverState.START_HOVER:
          if event_type == pygame.MOUSEBUTTONDOWN:
              self.screenstate = ScreenState.MAZE_WINDOW
      elif self.hover_state == HoverState.SCORES_HOVER:
          if event_type == pygame.MOUSEBUTTONDOWN:
            self.screenstate =  ScreenState.SCORES_WINDOW
            self.screen.blit(background_image, (0, 0))
      elif self.hover_state == HoverState.HELP_HOVER:
          if event_type == pygame.MOUSEBUTTONDOWN:
            self.screenstate = ScreenState.HELP_WINDOW
            self.screen.blit(background_image, (0 ,0))

    def close_window(self, event_type):
        """
        quitting the game by clicking exit or close window
        """
        if event_type == pygame.QUIT:
            self.running = False
            pygame.quit()
        if self.hover_state == HoverState.EXIT_HOVER:
            if event_type == pygame.MOUSEBUTTONDOWN:
                self.running = False
                pygame.quit()

    def background_events(self, event_type):
        """
        all events happening in main menu blitting/hovering/clicks
        """
        self.blitting_background_images()
        self.menu_mouse_hover_events(event_type)
        self.mouse_click_events(event_type)

    def return_to_main_menu(self, event_type, event_key):
        """
        return to main menu by clicking escape in other state window
        """
        if self.screenstate != ScreenState.MENU_WINDOW:
            if event_type == pygame.KEYDOWN:
                if event_key == pygame.K_ESCAPE:
                    self.screenstate = ScreenState.MENU_WINDOW
                    self.maze_state = False

    def maze_events(self, event_type):
        """
        maze_event
        """
        pass

    def get_ghost_image_id(self):
        now = datetime.now()
        seconds = now.second
        if seconds % 2 == 0:
            return 0
        return 1

    def running_loop(self):
        """
        game loop
        """
        clock = pygame.time.Clock()
        moved = False
        run = False

        while self.running:
            for event in pygame.event.get():
                if event.type == pygame.MOUSEBUTTONDOWN:
                    x, y = pygame.mouse.get_pos()
                    print(x, y)
                self.close_window(event.type)
                if self.screenstate == ScreenState.MENU_WINDOW:
                    self.background_events(event.type)
                if event.type == pygame.KEYDOWN:
                    self.return_to_main_menu(event.type, event.key)
                if self.screenstate == ScreenState.MAZE_ON:
                    if event.type == pygame.KEYDOWN:
                        if event.key == pygame.K_UP:
                            self.key_state = KeyState.UP_KEY
                        elif event.key == pygame.K_DOWN:
                            self.key_state =  KeyState.DOWN_KEY
                        elif event.key == pygame.K_LEFT:
                            self.key_state = KeyState.LEFT_KEY
                        elif event.key == pygame.K_RIGHT:
                            self.key_state = KeyState.RIGHT_KEY

                    # if event.type == pygame.KEYDOWN:
                    #     self.player.moving_pacman(event.type, event.key)
                    # else:
                    #     self.player.moving_pacman(None, None)

                    # if not moved:
                    #     self.player.centering_pac_man()
                    # if event.type == pygame.KEYDOWN:
                    #     moved = True
                    #     self.player.moving_pacman(event.type, event.key)

            if self.screenstate == ScreenState.MAZE_WINDOW:
                self.game.build_maze()
                self.screenstate = ScreenState.MAZE_ON

            if self.screenstate == ScreenState.MAZE_ON:
                image_id = self.get_ghost_image_id()
                if not self.running:
                    break

                self.game.pac_man(self.key_state, image_id)

            pygame.display.flip()
            clock.tick(70)
