import pygame
import json
from typing import Any, Dict, Tuple, Optional, List

from pathlib import Path
from pydantic import BaseModel, Field, ConfigDict

from src.ui.buttons import Buttons
from src.ui.popups.popups import Fonts
from src.states import KeyState, HoverState


class ValidateJSON(BaseModel):
    """Pydantic model used to validate one score entry.

    Attributes:
        username (str): The player name .
        score (int): The player score.
    """

    model_config = ConfigDict(strict=True)

    username: str = Field(max_length=10)
    score: int = Field(ge=0, le=1000000000000000000)


def validate_json(data: Any) -> Dict[str, int]:
    """Keep only the valid username/score entries of the scores data.

    Args:
        data: dict of username and its score.

    Returns:
        dict: The valid dict
    """
    if not data:
        return {}

    if not isinstance(data, dict):
        print("Invalid JSON file, should be dict, Try again!")
        return {}

    results: Dict[str, int] = {}
    for username, score in data.items():
        try:
            ValidateJSON(username=username, score=score)
            results.update({username: score})
        except ValueError:
            print(f"Invalid Username or Score: {username}: {score}")

    return results


class Dashboard:
    """Load, save and display the best scores of the players."""

    def __init__(self, screen: pygame.Surface) -> None:
        """Initialize the dashboard.

        Args:
            screen: The surface used for drawing.
        """
        self.screen: pygame.Surface = screen
        self.buttons: Buttons = Buttons()
        self.font: Dict[str, pygame.Surface] = Fonts().chars_input
        self.data: Optional[Dict[str, int]] = {}

    def add_scores_users(self) -> None:
        """Load and validate the scores from the scores JSON file.

        Sets self.data to the valid scores, or to None if no valid
        score was found.
        """
        path: Path = Path("data/scores/scores.json")
        if not path.exists():
            return

        try:
            with open(path, "r") as f:
                data: Any = json.load(f)

            data = validate_json(data)
            if not data:
                self.data = None
            else:
                self.data = data
        except json.JSONDecodeError:
            return

    def display_users_dashboard(self) -> None:
        """Draw the top 10 players and their scores on the screen."""
        if not self.data and self.data is not None:
            self.add_scores_users()

        if self.data is None:
            return

        data: Dict[str, int] = self.data
        users: List[str] = sorted(
            data, key=lambda item: data[item], reverse=True
        )
        score_start_x: int = 1425
        start_y: int = 293
        user_y: int = 56

        for user in users[:10]:
            name_start_x: int = 585
            for char in user.upper():
                img: Optional[pygame.Surface] = self.font.get(char)
                if not img:
                    continue
                self.screen.blit(img, (name_start_x, start_y))
                name_start_x += 25

            number: str = str(self.data.get(user, 0))
            start_x: int = score_start_x - (len(number) * 25)
            for num in number:
                digit: Optional[pygame.Surface] = self.font.get(num)
                if not digit:
                    continue
                self.screen.blit(digit, (start_x, start_y))
                start_x += 25

            start_y += user_y

    def save_json(self, user_name: str, score: int) -> None:
        """Save the player score in the scores JSON file.

        The score is saved only if it is valid, and only the best score
        of each player is kept.

        Args:
            user_name: The player name.
            score: The player score.
        """
        path: Path = Path("data/scores/scores.json")
        path.parent.mkdir(parents=True, exist_ok=True)

        data: Dict[str, int] = {}
        if path.exists():
            try:
                with open(path, "r") as f:
                    data = json.load(f)

                data = validate_json(data)
            except json.JSONDecodeError:
                data = {}

        user: Dict[str, int] = {user_name: score}
        is_valid: Dict[str, int] = validate_json(user)
        if not is_valid:
            return

        previous: int = data.get(user_name, 0)
        if previous > score:
            score = previous
            user = {user_name: score}

        data.update(user)
        with open(path, "w") as f:
            json.dump(data, f, indent=4)

    def check_dashboard_back_button(
        self,
        key_state: KeyState,
        hover_state: HoverState,
        event: pygame.event.Event,
    ) -> Tuple[KeyState, HoverState]:
        """Handle hover and click of the Back button of the scores window.

        Args:
            key_state: The current key state.
            hover_state : The current hover state.
            event : The pygame event.

        Returns:
            tuple: The updated (key_state, hover_state).
        """
        x, y = pygame.mouse.get_pos()
        back_b: bool = self.check_back_button(x, y)
        if event.type == pygame.MOUSEMOTION:
            if back_b:
                hover_state = HoverState.BACK_HOVER
            else:
                hover_state = HoverState.NO_HOVER

        elif event.type == pygame.MOUSEBUTTONDOWN and back_b:
            key_state = KeyState.BACK

        return (key_state, hover_state)

    @staticmethod
    def check_back_button(x: int, y: int) -> bool:
        """Check if the mouse is over the Back button.

        Args:
            x: The mouse X position.
            y: The mouse Y position.

        Returns:
            bool: True if the mouse is over the button, False if not.
        """
        x_size: int = 288
        y_size: int = 72
        back_x_end: int = 816 + x_size
        back_y_end: int = 897 + y_size
        back: bool = 816 <= x <= back_x_end and 897 <= y <= back_y_end
        return back
