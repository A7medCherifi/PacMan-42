import pygame
from datetime import datetime
from typing import Optional, Tuple, Dict, List

from src.paths import asset
from src.core.maze.cell import Cell


class GhostImages:
    """Container for all the images used to draw a ghost."""

    def __init__(self) -> None:
        """Load the ghost images for every direction and state."""
        self.right0: pygame.Surface = pygame.image.load(
            asset("ghosts/pinky/pinky_right_0.png")
        )
        self.right1: pygame.Surface = pygame.image.load(
            asset("ghosts/pinky/pinky_right_1.png")
        )
        self.left0: pygame.Surface = pygame.image.load(
            asset("ghosts/pinky/pinky_left_0.png")
        )
        self.left1: pygame.Surface = pygame.image.load(
            asset("ghosts/pinky/pinky_left_1.png")
        )
        self.down0: pygame.Surface = pygame.image.load(
            asset("ghosts/pinky/pinky_down_0.png")
        )
        self.down1: pygame.Surface = pygame.image.load(
            asset("ghosts/pinky/pinky_down_1.png")
        )
        self.top0: pygame.Surface = pygame.image.load(
            asset("ghosts/pinky/pinky_up_0.png")
        )
        self.top1: pygame.Surface = pygame.image.load(
            asset("ghosts/pinky/pinky_up_1.png")
        )

        self.freeze: pygame.Surface = pygame.image.load(
            asset("ghosts/freeze/freezed.png")
        )
        self.died: pygame.Surface = pygame.image.load(
            asset("ghosts/died/died.png")
        )


class Ghost:
    """A ghost with its position, movement, state and images.

    Attributes:
        id: Identifier of the ghost (1 to 4).
        size: Size of the ghost image in pixels.
        speed: Number of pixels moved per frame.
        start_position: The cell where the ghost spawns.
        current_position: The cell where the ghost currently is.
        next_position: The next cell the ghost moves to.
        direction: Current direction of the ghost.
        next_frame: Current (x, y) pixel position of the ghost.
        target_frame: The (x, y) pixel the ghost is moving to.
        died_time: The time when the ghost was eaten.
        died: True on the frame the ghost was eaten.
        died_animation: True while the died animation is shown.
        runaway: True when the ghost is running away from Pac-Man.
        freeze: True when the ghost is frozen.
        freeze_anm: True when the frozen image should be shown.
        died_img: Image shown when the ghost died.
        freeze_img: Image shown when the ghost is frozen.
        ghost_img: Animation frames for each direction.
    """

    def __init__(self) -> None:
        """Initialize a ghost with default values and load its images."""
        image: GhostImages = GhostImages()
        self.id: int = int()
        self.size: int = 36
        self.speed: int = int()
        self.start_position: Cell = Cell()
        self.current_position: Cell = Cell()
        self.next_position: Cell = Cell()
        self.direction: Optional[str] = ""
        self.next_frame: Tuple[int, ...] = tuple()
        self.target_frame: Tuple[int, ...] = tuple()

        self.died_time: Optional[datetime] = None
        self.died: bool = False
        self.died_animation: bool = False

        self.runaway: bool = False
        self.freeze: bool = False
        self.freeze_anm: bool = False

        self.died_img: pygame.Surface = image.died
        self.freeze_img: pygame.Surface = image.freeze
        self.ghost_img: Dict[str, List[pygame.Surface]] = {
            "top": [image.top0, image.top1],
            "right": [image.right0, image.right1],
            "bottom": [image.down0, image.down1],
            "left": [image.left0, image.left1],
        }
