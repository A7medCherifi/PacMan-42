import pygame
from datetime import datetime
from pathlib import Path

from src.ui.menu import MainMenu
from src.ui.buttons import Buttons
from src.states import HoverState, ScreenState, KeyState
from src.game import Game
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
        self.popup_pause = pygame.image.load('assets/popups/popup_pause.png')
    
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
        if event_type == pygame.MOUSEBUTTONDOWN:
            if self.hover_state == HoverState.START_HOVER:
                self.screenstate = ScreenState.MAZE_WINDOW

            elif self.hover_state == HoverState.SCORES_HOVER:
                self.screenstate = ScreenState.SCORES_WINDOW
                self.screen.blit(self.main_menu.scores_bg, (0, 0))

            elif self.hover_state == HoverState.HELP_HOVER:
                self.screenstate = ScreenState.HELP_WINDOW
                self.screen.blit(self.main_menu.background, (0 ,0))

    def close_window(self, event_type):
        """
        quitting the game by clicking exit or close window
        """
        if event_type == pygame.QUIT:
            self.running = False
        if self.screenstate == ScreenState.MENU_WINDOW and self.hover_state == HoverState.EXIT_HOVER:
            if event_type == pygame.MOUSEBUTTONDOWN:
                self.running = False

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
                    self.key_state = KeyState.NOTHING
                    self.screenstate = ScreenState.MENU_WINDOW
                    self.maze_state = False

    def add_scores_users(self):
        path = Path('data/scores/scores.json')
        if not path.exists():
            return
        
        try:
            with open(path, 'r') as f:
                data = json.load(f)

        except json.JSONDecodeError:
            return

    def get_ghost_image_id(self):
        now = datetime.now()
        seconds = now.second
        if seconds % 2 == 0:
            return 0
        return 1

    def check_if_pause_button(self, event):
        """Check if you clicked on the button to pause the game"""
        x, y = pygame.mouse.get_pos()
        over = 56 <= x <= 112 and 56 <= y <= 112
        if event.type == pygame.MOUSEMOTION:
            if over or self.key_state == KeyState.PAUSE:
                self.hover_state = HoverState.PAUSE_HOVER
            else:
                self.hover_state = HoverState.NO_HOVER

        elif event.type == pygame.MOUSEBUTTONDOWN and over:
            if self.key_state == KeyState.PAUSE:
                self.key_state = KeyState.NOTHING 
            else:
                self.key_state = KeyState.PAUSE

    def check_exit_button(self, x, y):
        x_size = 288
        y_size = 72

        exitb_x_end = 816 + x_size
        exitb_y_end = 676 + y_size
        exitb = 816 <= x <= exitb_x_end and 676 <= y <= exitb_y_end
        return exitb
        
    def check_resume_button(self, x, y):
        x_size = 288
        y_size = 72

        resume_x_end = 816 + x_size
        resume_y_end = 572 + y_size
        resume = 816 <= x <= resume_x_end and 572 <= y <= resume_y_end
        return resume
    
    def check_pause_popup_buttons(self, event):
        if self.key_state != KeyState.PAUSE:
            return

        x, y = pygame.mouse.get_pos()
        resume_b = self.check_resume_button(x, y)
        exit_b = self.check_exit_button(x, y)

        if event.type == pygame.MOUSEMOTION:
            if resume_b:
                self.hover_state = HoverState.RESUME_HOVER
            elif exit_b:
                self.hover_state = HoverState.EXIT_HOVER
            else:
                self.hover_state = HoverState.NO_HOVER

        elif event.type == pygame.MOUSEBUTTONDOWN and resume_b:
            self.key_state = KeyState.NOTHING

        elif event.type == pygame.MOUSEBUTTONDOWN and exit_b:
            self.running = False

    def draw_pause_popup(self):
        if self.key_state != KeyState.PAUSE:
            return

        start_x = (1920 - 688) // 2
        start_y = (1080 - 560) // 2

        overlay_color = (0, 0, 0, 150) 

        self.screen.fill((0, 0, 0))
        self.screen.blit(self.popup_pause, (start_x, start_y))
        self.buttons.add_pause_popup_buttons(self.hover_state, self.screen)

    def running_loop(self):
        """
        game loop
        """
        clock = pygame.time.Clock()
        moved = False
        run = False

        while self.running:
            for event in pygame.event.get():
                self.close_window(event.type)
                if self.screenstate == ScreenState.MENU_WINDOW:
                    self.background_events(event.type)

                if self.screenstate == ScreenState.SCORES_WINDOW:
                    self.add_scores_users()

                if event.type == pygame.KEYDOWN:
                    self.key_state = KeyState.NOTHING
                    self.return_to_main_menu(event.type, event.key)

                if self.screenstate == ScreenState.MAZE_ON:
                    self.check_if_pause_button(event)
                    self.check_pause_popup_buttons(event)

                    if event.type == pygame.KEYDOWN:
                        if self.key_state != KeyState.PAUSE:
                            if event.key == pygame.K_UP:
                                self.key_state = KeyState.UP_KEY
                            elif event.key == pygame.K_DOWN:
                                self.key_state =  KeyState.DOWN_KEY
                            elif event.key == pygame.K_LEFT:
                                self.key_state = KeyState.LEFT_KEY
                            elif event.key == pygame.K_RIGHT:
                                self.key_state = KeyState.RIGHT_KEY

                            elif event.key == pygame.K_g:
                                self.key_state = KeyState.LEVEL_UP
                            elif event.key == pygame.K_p:            # Also you can pause by clicking 'P'
                                self.key_state = KeyState.PAUSE
                                self.hover_state = HoverState.PAUSE_HOVER

                            elif event.key == pygame.K_f:
                                for ghost in self.game.ghosts.ghosts:
                                    ghost.freez = False if ghost.freez else True

                            elif event.key == pygame.K_r:
                                for ghost in self.game.ghosts.ghosts:
                                    ghost.runaway = False if ghost.runaway else True

                        else:
                            if event.key == pygame.K_p:
                                self.key_state = KeyState.NOTHING
                                self.hover_state = HoverState.NO_HOVER

            if self.screenstate == ScreenState.MAZE_WINDOW:
                self.game.current_level = 1
                self.game.build_maze()
                self.screenstate = ScreenState.MAZE_ON

            if self.screenstate == ScreenState.MAZE_ON:
                if self.key_state != KeyState.PAUSE:
                    image_id = self.get_ghost_image_id()
                    if not self.running:
                        break

                    back_menu = self.game.pac_man(self.key_state, image_id)
                    if self.key_state == KeyState.LEVEL_UP:
                        self.key_state = KeyState.NOTHING
                    if back_menu:
                        self.screenstate = ScreenState.MENU_WINDOW

                self.draw_pause_popup()
                self.buttons.pause_button(self.hover_state, self.screen)  # Draw the pause button

            pygame.display.flip()
            clock.tick(60)

        pygame.quit()
