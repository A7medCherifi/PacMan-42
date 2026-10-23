from enum import Enum

class State(Enum):
    BACKGROUND = "background_menu"
    START_HOVER = "start_hover"
    HELP_HOVER = "help_hover"
    SCORES_HOVER = "scores_hover"
    MAZEWINDOW = "maze_window"
    EXIT_HOVER = "exit_hover"