from typing import Tuple, Dict

class Cell:
    """A single cell of the maze grid with its position and walls.

    Attributes:
        cell_size (int): Size of the whole cell in pixels.
        cell_space (int): Size of the inside of the cell in pixels.
        wall_size (int): Thickness of the wall in pixels.
        start_x (int): Start X pixel of the cell on the screen.
        start_y (int): Start Y pixel of the cell on the screen.
        end_x (int): End X pixel of the cell on the screen.
        end_y (int): End Y pixel of the cell on the screen.
        x (int): Column index of the cell in the grid.
        y (int): Row index of the cell in the grid.
        direction (str): Direction associated with the cell.
        coordinates (tuple): The (x, y) grid coordinates of the cell.
        is_42 (bool): True if the cell is part of the "42" pattern.
        has_gum (bool): True if the cell holds a pac-gum.
        has_superpacgum (bool): True if the cell holds a super pac-gum.
        walls (dict): Wall state per side (True = open, False = closed).
    """

    def __init__(self) -> None:
        """Initialize a cell with default sizes, position and open walls."""
        self.cell_size: int = 50      # size of the whole cell
        self.cell_space: int = 45     # Size of the inside cell
        self.wall_size: int = 5       # size of the wall
        self.start_x: int = int()
        self.start_y: int = int()
        self.end_x: int = int()
        self.end_y: int = int()
        self.x: int = int()           # THe numerb or the cell in the original row
        self.y: int = int()           # The number of the row in the original grid

        self.direction: str = ""
        self.coordinates: Tuple[int, ...] = tuple()
        self.is_42: bool = False
        self.has_gum: bool = True
        self.has_superpacgum: bool = False
        self.walls: Dict[str, bool] = {
            'top': True,      # True = M7lola
            'right': True,
            'bottom': True,
            'left': True
        }

    def center_item(self, item_size: int) -> Tuple[int, int]:
        """Get the pixel where an item should be drawn to be centered.

        Gives the correct pixel where the item (Pac-man & Ghost)
        should start at based on the size of the item and the cell
        position.

        Args:
            item_size (int): Size of the item in pixels.

        Returns:
            tuple: The (x, y) pixel position where the item starts.
        """
        item_position: int = self.wall_size + (self.cell_space - item_size) // 2
        return (self.start_x + item_position, self.start_y + item_position)

    def check_is_wall_open(self, wall: str) -> bool:
        """Check if a specific wall of the cell is open or not.

        Args:
            wall (str): The wall side ('top', 'right', 'bottom', 'left').

        Returns:
            bool: True if the wall is open, False if it is closed or
            the wall name is invalid.
        """
        try:
            is_open: bool = self.walls[wall]
            return is_open
        except KeyError:
            return False
