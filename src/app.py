import pygame
from typing import Tuple, Any, List

from src.ui import Popups, MainMenu, Buttons, Dashboard
from src.states import HoverState, ScreenState, KeyState
from src.game import Game
from src.errors import ParsingError
from src.core import Ghost


class GameEngine:
    """Main engine that runs the game loop and manages screen states."""

    def __init__(self, screen: pygame.Surface, config_file: str) -> None:
        """Initialize the game engine.

        Args:
            screen: The pygame surface used for drawing.
            config_file: Path to the game configuration file.
        """
        self.screen: pygame.Surface = screen
        self.running: bool = True

        self.hover_state: HoverState = HoverState.NO_HOVER
        self.screenstate: ScreenState = ScreenState.MENU_WINDOW
        self.key_state: KeyState = KeyState.NOTHING
        try:
            self.main_menu: MainMenu = MainMenu()
            self.buttons: Buttons = Buttons()
            self.game: Game = Game(self.screen, config_file)
            self.popups: Popups = Popups(self.screen)
            self.dashboard: Dashboard = Dashboard(self.screen)

        except pygame.error as e:
            print(f"Error: {e}")
            pygame.quit()
            exit(1)

        except OSError as e:
            print(f"Error loading game files: {e}")
            pygame.quit()
            exit(1)

        except ParsingError as e:
            print(f"Config error: {e}")
            pygame.quit()
            exit(1)

    def __check_exit_window(self, event: pygame.event.Event) -> None:
        """Stop the game when the window is closed or Exit is clicked.

        Args:
            event: The current pygame event.
        """
        if event.type == pygame.QUIT:
            self.running = False

        elif event.type == pygame.MOUSEBUTTONDOWN:
            if self.screenstate == ScreenState.MENU_WINDOW:
                if self.hover_state == HoverState.EXIT_HOVER:
                    self.running = False

    def __check_if_esc_clicked(self, event: pygame.event.Event) -> None:
        """Return to the main menu when Escape is pressed.

        Args:
            event: The pygame event.
        """
        if self.screenstate == ScreenState.MENU_WINDOW:
            return

        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_ESCAPE:
                self.key_state = KeyState.NOTHING
                self.hover_state = HoverState.NO_HOVER
                self.screenstate = ScreenState.MENU_WINDOW

    def __check_menu_window_buttons(self, event: pygame.event.Event) -> None:
        """Check the main menu and handle its buttons. and display
            Scores window and Instructions Window

        Args:
            event: The pygame event.
        """
        # self.game.lives = 3
        self.hover_state = self.main_menu.check_menu_buttons(
            self.hover_state, event
        )
        self.screenstate = self.main_menu.check_clicked_buttons(
            self.hover_state, self.screenstate, event
        )

    def __display_score_window_button(self, event: pygame.event.Event) -> None:
        """Display and handle the scores window  buttons.

        Args:
            event: The pygame event.
        """
        results: Tuple[
            KeyState, HoverState
        ] = self.dashboard.check_dashboard_back_button(
            self.key_state, self.hover_state, event
        )
        self.key_state, self.hover_state = results
        self.buttons.add_back_button(self.hover_state, self.screen)
        if self.key_state == KeyState.BACK:
            self.screenstate = ScreenState.MENU_WINDOW
            self.key_state = KeyState.NOTHING

    def __display_maze_window(
        self, score: int, is_win: int
    ) -> Tuple[int, int]:
        """Display the maze window and draw the pause button and popup.

        Args:
            score: The current score.
            is_win: The current game result.

        Returns:
            tuple: The updated (score, is_win) values.
        """
        # if self.key_state != KeyState.PAUSE:

        is_win = self.game.pac_man(self.key_state)
        if self.key_state == KeyState.LEVEL_UP:
            self.key_state = KeyState.NOTHING

        if is_win:
            score = self.game.score
            self.screenstate = ScreenState.WIN_OR_LOSE
            # self.game.score = 0
            # self.game.live_score = 0
            return (score, is_win)

        # Draw the pause button of the corner
        self.buttons.add_pause_button(self.hover_state, self.screen)
        # Draw Pause popup
        self.popups.draw_pause_popup(self.key_state, self.hover_state)

        return (score, is_win)

    def __save_user_name(
        self, user_name: str, score: int, is_win: int
    ) -> None:
        """Save the player name and score, then return to the menu.

        Args:
            user_name: The name entered by the player.
            score: The final score.
            is_win: The game result.
        """
        self.hover_state = HoverState.CONTINUE_HOVER
        self.popups.draw_last_popup(self.hover_state, user_name, score, is_win)
        # self.game.current_level = 1
        # self.game.lives = 3

        self.key_state = KeyState.NOTHING
        self.hover_state = HoverState.NO_HOVER
        self.screenstate = ScreenState.MENU_WINDOW

        try:
            self.dashboard.save_json(user_name, score)
            self.dashboard.add_scores_users()
        except OSError as e:
            print(f"ERROR, Could not save the score: {e}")

    def __key_to_char(self, key: int) -> str:
        """Convert a pygame key code into a character for the name input.

        Args:
            key: The pygame key code of the pressed key.

        Returns:
            str: The uppercase letter/digit/space or an empty
            string if the key is not supported.
        """
        if pygame.K_a <= key <= pygame.K_z:
            return chr(key).upper()
        if pygame.K_0 <= key <= pygame.K_9:
            return chr(key)
        if key == pygame.K_SPACE:
            return " "
        return ""

    def __take_input_from_user(
        self,
        event: pygame.event.Event,
        user_name: str,
        score: int,
        is_win: int,
    ) -> str:
        """Handle keyboard input for typing the player name.

        Args:
            event: The pygame event.
            user_name: The name typed so far.
            score: The final score.
            is_win: The game result.

        Returns:
            str: The updated user name.
        """
        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_RETURN:
                if user_name:
                    self.__save_user_name(user_name, score, is_win)
                    user_name = ""

            elif event.key == pygame.K_BACKSPACE:
                user_name = user_name[:-1]

            elif len(user_name) >= 10:
                return user_name

            else:
                char: str = self.__key_to_char(event.key)
                user_name += char

        return user_name

    def __display_win_or_lose_popup(
        self,
        event: pygame.event.Event,
        user_name: str,
        score: int,
        is_win: int,
    ) -> str:
        """Display the win/lose popup and handle its buttons and name input.

        Args:
            event: The pygame event.
            user_name: The name typed so far.
            score: The final score.
            is_win: The game result of win or lose

        Returns:
            str: The updated user name.
        """
        parameters: Tuple[KeyState, HoverState, pygame.event.Event] = (
            self.key_state,
            self.hover_state,
            event,
        )
        results: Tuple[
            KeyState, HoverState
        ] = self.popups.check_last_popup_buttons(*parameters)
        self.key_state, self.hover_state = results
        self.buttons.add_continue_button(self.hover_state, self.screen)
        self.popups.add_user_input(user_name, score)

        if self.key_state == KeyState.CONTINUE:
            if user_name:
                self.__save_user_name(user_name, score, is_win)
                user_name = ""
            self.key_state = KeyState.NOTHING
        else:
            user_name = self.__take_input_from_user(
                event, user_name, score, is_win
            )

        return user_name

    def __display_pause_popup(self, event: pygame.event.Event) -> None:
        """Display and handle the pause popup buttons.

        Args:
            event: The pygame event.
        """
        parameters: Tuple[KeyState, HoverState, pygame.event.Event] = (
            self.key_state,
            self.hover_state,
            event,
        )

        results: Any = self.popups.check_pause_button(*parameters)
        self.key_state, self.hover_state = results

        parameters = (self.key_state, self.hover_state, event)
        results = self.popups.check_pause_popup_buttons(*parameters)
        self.key_state, self.hover_state, is_exit = results

        if is_exit:
            self.screenstate = ScreenState.MENU_WINDOW
            self.key_state = KeyState.NOTHING
            self.hover_state = HoverState.NO_HOVER
            # self.game.current_level = 1

    def __player_movements(self, event: pygame.event.Event) -> None:
        """Set the movement direction from the key press.

        Args:
            event: The pygame event.
        """
        if event.key == pygame.K_UP:
            self.key_state = KeyState.UP_KEY
            self.game.player.flag = False

        elif event.key == pygame.K_DOWN:
            self.key_state = KeyState.DOWN_KEY
            self.game.player.flag = False

        elif event.key == pygame.K_LEFT:
            self.key_state = KeyState.LEFT_KEY
            self.game.player.flag = False

        elif event.key == pygame.K_RIGHT:
            self.key_state = KeyState.RIGHT_KEY
            self.game.player.flag = False

    def __check_keydown(self, event: pygame.event.Event) -> None:
        """Handle the key presses for (movement, pause, cheats).

        Args:
            event: The pygame event.
        """
        if event.type != pygame.KEYDOWN:
            return

        if self.key_state != KeyState.PAUSE:
            self.__player_movements(event)
            if event.key == pygame.K_g:
                self.key_state = KeyState.LEVEL_UP

            elif event.key == pygame.K_p:
                self.key_state = KeyState.PAUSE
                self.hover_state = HoverState.PAUSE_HOVER

            elif event.key == pygame.K_f:
                for ghost in self.game.ghosts.ghosts:
                    ghost.freeze = False if ghost.freeze else True
                    ghost.freeze_anm = True if ghost.freeze else False

            elif event.key == pygame.K_r:
                if not self.game.player.is_pacman_death:
                    ghosts: List[Ghost] = self.game.ghosts.ghosts
                    is_died: bool = any(g.died_animation for g in ghosts)
                    runaway: bool = False if ghosts[0].runaway else True
                    if is_died:
                        runaway = True
                    for ghost in ghosts:
                        ghost.runaway = runaway

            elif event.key == pygame.K_i:
                self.game.lives = float("+inf")
        else:
            if event.key == pygame.K_p:
                self.key_state = KeyState.NOTHING
                self.hover_state = HoverState.NO_HOVER

    def game_loop(self) -> None:
        """Run the main game loop until the game is closed."""
        clock: pygame.time.Clock = pygame.time.Clock()
        user_name: str = ""
        score: int = 0
        is_win: int = 0
        try:
            while self.running:
                for event in pygame.event.get():
                    self.__check_exit_window(event)
                    self.__check_if_esc_clicked(event)
                    if self.screenstate == ScreenState.MENU_WINDOW:
                        self.__check_menu_window_buttons(event)
                    if self.screenstate == ScreenState.SCORES_WINDOW:
                        self.__display_score_window_button(event)
                    if self.screenstate == ScreenState.MAZE_ON:
                        self.__display_pause_popup(event)
                        self.__check_keydown(event)
                    if self.screenstate == ScreenState.WIN_OR_LOSE:
                        user_name = self.__display_win_or_lose_popup(
                            event, user_name, score, is_win
                        )
                if self.screenstate == ScreenState.MENU_WINDOW:
                    self.main_menu.display_main_menu(
                        self.hover_state, self.screen
                    )
                if self.screenstate == ScreenState.MAZE_WINDOW:
                    user_name = ""
                    score = 0
                    is_win = 0
                    self.game.score = 0
                    self.game.lives = 3
                    self.game.live_score = 0
                    self.game.current_level = 1
                    self.game.build_maze()
                    self.screenstate = ScreenState.MAZE_ON
                if self.screenstate == ScreenState.SCORES_WINDOW:
                    self.dashboard.display_users_dashboard()
                if self.screenstate == ScreenState.MAZE_ON:
                    score, is_win = self.__display_maze_window(score, is_win)
                if self.screenstate == ScreenState.WIN_OR_LOSE:
                    self.popups.draw_last_popup(
                        self.hover_state, user_name, score, is_win
                    )
                pygame.display.flip()
                clock.tick(60)
        except KeyboardInterrupt:
            print("\nGame stopped.")
        except pygame.error as e:
            print(f"Error: {e}")
            pygame.quit()
            exit(1)
