from enum import Enum


class HoverState(Enum):
    """The button the mouse is currently over, if any.

    Used by the menus and popups to draw the hover look of a button.
    """
    NO_HOVER = "nothing_hovered"
    START_HOVER = "start_hover"
    HELP_HOVER = "help_hover"
    SCORES_HOVER = "scores_hover"
    EXIT_HOVER = "exit_hover"
    PAUSE_HOVER = "pause_hover"
    RESUME_HOVER = "resume_hover"
    CONTINUE_HOVER = "continue"
    BACK_HOVER = "back"


class ScreenState(Enum):
    """The screen the engine is showing.

    MAZE_WINDOW builds a new game (one frame), then the engine switches
    to MAZE_ON, which runs the game itself.
    """
    MENU_WINDOW = "main_menu"
    MAZE_WINDOW = "maze_window"
    HELP_WINDOW = "help_window"
    SCORES_WINDOW = "scores_window"
    MAZE_ON = "maze_on"
    WIN_OR_LOSE = "win_or_lose"


class KeyState(Enum):
    """The last action requested by the player.

    Holds the movement keys (arrows), the pause and level-up keys, and
    the results of the Continue and Back buttons.
    """
    NOTHING = "nothing"
    UP_KEY = "up_key"
    LEFT_KEY = "left_key"
    RIGHT_KEY = "right_key"
    DOWN_KEY = "down_key"
    LEVEL_UP = "level_up"
    PAUSE = "pause"
    CONTINUE = "continue"
    BACK = "back"
