from src.ui.popups.pause_popup import PausePOP
from src.ui.popups.win_popup import WinPOP
from src.ui.popups.lose_popup import LosePOP


class Popups(PausePOP, WinPOP, LosePOP):
    def __init__(self, screen):
        PausePOP.__init__(self, screen)
        WinPOP.__init__(self, screen)
        LosePOP.__init__(self, screen)
