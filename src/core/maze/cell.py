from typing import Tuple

class Cell:
    def __init__(self) -> None:
        self.cell_size = 50      # size of the whole cell
        self.cell_space = 45     # Size of the inside cell
        self.wall_size = 5       # size of the wall
        self.start_x = int()
        self.start_y = int()
        self.end_x = int()
        self.end_y = int()
        self.x = int()           # THe numerb or the cell in the original row
        self.y = int()           # The number of the row in the original grid

        self.direction = ""
        self.coordinates = tuple()
        self.is_42 = False
        self.has_gum = True
        self.has_superpacgum = False
        self.walls = {
            'top': True,      # True = M7lola
            'right': True,
            'bottom': True,
            'left': True
        }

    def center_item(self, item_size):
        """
        Give you the correct pixel where the item (Pac-man & Ghost)
        should start at based on the size of your item and the cell
        position
        """
        item_position = self.wall_size + (self.cell_space - item_size) // 2
        return (self.start_x + item_position, self.start_y + item_position)

    def check_is_wall_open(self, wall: str):
        """
        Check if s specific wall is open or not (True=Open, False=Close)
        """
        try:
            is_open = self.walls[wall]
            return is_open
        except (KeyError, Exception):
            return False
