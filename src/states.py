from enum import Enum

class HoverState(Enum):
    NO_HOVER = "nothing_hovered"
    START_HOVER = "start_hover"
    HELP_HOVER = "help_hover"
    SCORES_HOVER = "scores_hover"
    EXIT_HOVER = "exit_hover"
    PAUSE_HOVER = "hover"
    RESUME_HOVER = "resume_hover"


class ScreenState(Enum):
    MENU_WINDOW = "main_menu"
    MAZE_WINDOW = "maze_window"
    HELP_WINDOW = "help_window"
    SCORES_WINDOW = "scores_window"
    MAZE_ON = "maze_on"


class KeyState(Enum):
    NOTHING = "noting"
    UP_KEY = "up_key"
    LEFT_KEY = "left_key"
    RIGHT_KEY = "right_key"
    DOWN_KEY = "down_key"
    LEVEL_UP = "level_up"
    PAUSE = "pause"
    FREEZ = "freez"
    NO_FREEZ = "no_freez"
