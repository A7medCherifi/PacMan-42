import pygame
import json
from datetime import datetime
from pathlib import Path

from src.ui import Popups, MainMenu, Buttons, Dashboard
from src.states import HoverState, ScreenState, KeyState
from src.game import Game
from src.core import Parsing
from src.ui.live_ui import GameStats


class GameEngine:
    def __init__(self, screen, config_file):
        pygame.init()
        self.screen = screen
        self.running = True
        self.width = 15
        self.height = 15

        self.hover_state = None
        self.screenstate = ScreenState.MENU_WINDOW
        self.key_state = KeyState.NOTHING
        self.main_menu = MainMenu()
        self.buttons = Buttons()
        self.parsing = Parsing(config_file)
        self.game = Game(self.width, self.height, self.screen)
        self.popups = Popups(self.screen)
        self.stats = GameStats(self.game.maze, self.screen)
        self.dashboard = Dashboard(self.screen)
        # self.popup_pause = pygame.image.load('assets/popups/popup_pause.png')
        
    def menu_mouse_hover_events(self, event_type):
        """
        check if the mouse on the buttoms to hover so i blit the photo
        """
        if self.screenstate == ScreenState.MENU_WINDOW:
            if event_type == pygame.MOUSEMOTION:
                x, y = pygame.mouse.get_pos()
                if 403 <= y <= 460 and  820 <= x <= 1100:
                    self.hover_state = HoverState.START_HOVER
                elif 495 <= y <= 554 and 820 <= x <= 1100:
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

    def get_ghost_image_id(self):
        now = datetime.now()
        seconds = now.second
        if seconds % 2 == 0:
            return 0
        return 1

    def save_user_name(self, user_name):
        print(f"User submited: {user_name}")
        score = self.game.score
        self.hover_state = HoverState.CONTINUE_HOVER
        self.popups.draw_win_popup(self.hover_state, user_name, score)
        self.key_state = KeyState.NOTHING
        self.hover_state = HoverState.NO_HOVER
        self.screenstate = ScreenState.MENU_WINDOW
        self.dashboard.save_json(user_name)
        self.dashboard.add_scores_users()

    def running_loop(self):
        """
        game loop
        """
        clock = pygame.time.Clock()
        moved = False
        run = False

        user_name = ''
        score = 0
        while self.running:
            for event in pygame.event.get():
                # print(pygame.mouse.get_pos())
                self.close_window(event.type)
                if self.screenstate == ScreenState.SCORES_WINDOW:
                    results = self.dashboard.check_win_popup_buttons(
                        self.key_state,
                        self.hover_state,
                        event
                    )
                    self.key_state, self.hover_state = results
                    self.buttons.add_back_button(self.hover_state, self.screen)
                    if self.key_state == KeyState.BACK:
                        self.screenstate = ScreenState.MENU_WINDOW
                        self.key_state = KeyState.NOTHING

                if self.screenstate == ScreenState.MENU_WINDOW:
                    user_name = ''
                    score = 0
                    self.background_events(event.type)

                if event.type == pygame.KEYDOWN:
                    self.return_to_main_menu(event.type, event.key)
                if event.type == pygame.MOUSEBUTTONDOWN:
                    x, y = pygame.mouse.get_pos()
                    print(x, y)

                if self.screenstate == ScreenState.WIN:
                    # Check if win then show the popup buttons
                    results = self.popups.check_win_popup_buttons(
                        self.key_state,
                        self.hover_state,
                        event
                    )
                    self.key_state, self.hover_state = results # Unpack return results

                    if self.key_state == KeyState.CONTINUE:
                        if user_name:
                            self.save_user_name(user_name)
                            user_name = ''
                        self.key_state = KeyState.NOTHING

                    self.popups.draw_win_popup(self.hover_state, user_name, score)
                    if event.type == pygame.KEYDOWN:
                        if event.key == pygame.K_RETURN:
                            if user_name:
                                self.save_user_name(user_name)
                                user_name = ''

                        elif event.key == pygame.K_BACKSPACE:
                            user_name = user_name[:-1]

                        elif len(user_name) > 10:
                            continue

                        else:
                            char = event.unicode
                            if char in "qwertyuiopasdfghjklzxcv bnmQWERTYUIOPASDFGHJKLZXCVBNM1234567890":
                                user_name += char

                elif self.screenstate == ScreenState.MAZE_ON:
                    # Check the pause button in the corner if user click or hover on it
                    results = self.popups.check_pause_button(
                        self.key_state,
                        self.hover_state,
                        event
                    )
                    self.key_state, self.hover_state = results    # Unpack return results

                    # Check for buttons in the pause popup if user click or hover on it
                    results = self.popups.check_pause_popup_buttons(
                        self.key_state,
                        self.hover_state,
                        event
                    )
                    self.key_state, self.hover_state, is_exit = results  # Unpack return results
                    if not is_exit:
                        self.screenstate = ScreenState.MENU_WINDOW
                        self.key_state = KeyState.NOTHING
                        self.hover_state = HoverState.NO_HOVER
                        self.game.current_level = 1

                    if event.type == pygame.KEYDOWN:
                        
                        if self.key_state != KeyState.PAUSE:
                            if event.key == pygame.K_UP:
                                self.key_state = KeyState.UP_KEY
                                self.game.player.flag = False
                            elif event.key == pygame.K_DOWN:
                                self.key_state =  KeyState.DOWN_KEY
                                self.game.player.flag = False
                            elif event.key == pygame.K_LEFT:
                                self.key_state = KeyState.LEFT_KEY
                                self.game.player.flag = False
                            elif event.key == pygame.K_RIGHT:
                                self.key_state = KeyState.RIGHT_KEY
                                self.game.player.flag = False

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

            if self.screenstate == ScreenState.SCORES_WINDOW:
                self.dashboard.display_users_dashboard()

            if self.screenstate == ScreenState.MAZE_WINDOW:
                self.game.current_level = 1
                self.game.build_maze()
                # self.stats.get_start_score()
                self.screenstate = ScreenState.MAZE_ON

            if self.screenstate == ScreenState.MAZE_ON:
                if self.key_state != KeyState.PAUSE:
                    image_id = self.get_ghost_image_id()
                    if not self.running:
                        break

                    is_win = self.game.pac_man(self.key_state, image_id)
                    if self.key_state == KeyState.LEVEL_UP:
                        self.key_state = KeyState.NOTHING
                    if is_win:
                        score = self.game.score
                        self.screenstate = ScreenState.WIN
                        continue
                

                self.buttons.pause_button(self.hover_state, self.screen)        # Draw the pause button of the corner
                self.popups.draw_pause_popup(self.key_state, self.hover_state)  # Draw Pause popup

            pygame.display.flip()
            clock.tick(60)

        pygame.quit()
