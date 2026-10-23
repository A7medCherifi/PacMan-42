from src.ui.menu import MainMenu
from src.ui.buttons import Buttons
from src.states import State
from src.ui.mazeui import MazeUi
import pygame

class GameEngine:
    def __init__(self):
        pygame.init()
        self.screen = pygame.display.set_mode((1920, 1080))
        self.running = True
        self.background_state= True
        self.maze_state = False
        self.state = State.BACKGROUND
        self.main_menu = MainMenu()
        self.buttons = Buttons()
        self.maze_menu = MazeUi()


    def key_events(self, event_type, event_key):
        if event_type == pygame.KEYDOWN and self.maze_state:
            if event_key == pygame.K_ESCAPE:
                self.background_state = False
                self.maze_state = True
    

    def mouse_hover_events(self, event_type):
        if self.background_state:
            if event_type == pygame.MOUSEMOTION:
                x, y = pygame.mouse.get_pos()
                if 403 <= y <= 460 and  820 <= x <= 1100:
                    self.state = State.START_HOVER
                elif 497 <= y <= 554 and 820 <= x <= 1100:
                    self.state = State.SCORES_HOVER
                elif 586 <= y <= 635 and 820 <= x <= 1100:
                    self.state = State.HELP_HOVER
                elif 678 <= y <= 733 and 820 <= x <= 1100:
                    self.state = State.EXIT_HOVER

    def blitting_background_images(self):
        self.main_menu.bliting_background(self.screen)
        self.buttons.blitting_buttoms(self.state, self.screen, 288)


    def mouse_click_events(self, event_type):
      background_image = self.main_menu.background
      if self.state == State.START_HOVER:
          if event_type == pygame.MOUSEBUTTONDOWN:
              state = State.MAZEWINDOW
              self.background_menu = False
              self.maze_menu = True 
      elif self.state == State.EXIT_HOVER:
          if event_type == pygame.MOUSEBUTTONDOWN:
              pygame.quit()
      elif state == State.SCORES_HOVER:
          if event_type == pygame.MOUSEBUTTONDOWN:
            self.screen.blit(background_image, (0, 0))
            self.background_menu = False
      elif state == State.HELP_HOVER:
          if event_type == pygame.MOUSEBUTTONDOWN:
            self.screen.blit(background_image, (0 ,0))
            self.background_menu = False



    def background_events(self, event_type):
        self.blitting_background_images()
        if event_type == pygame.MOUSEMOTION:
          x, y = pygame.mouse.get_pos()
          if 403 <= y <= 460 and  820 <= x <= 1100:
              self.state = State.START_HOVER
          elif 497 <= y <= 554 and 820 <= x <= 1100:
              self.state = State.SCORES_HOVER
          elif 586 <= y <= 635 and 820 <= x <= 1100:
              self.state = State.HELP_HOVER
          elif 678 <= y <= 733 and 820 <= x <= 1100:
              self.state = State.EXIT_HOVER
          else:
              self.state = State.BACKGROUND


    def running_loop(self):
        while self.running:
          for event in pygame.event.get():
            self.background_events(event.type)
            pygame.display.update()

    