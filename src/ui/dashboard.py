import pygame
import json

from pathlib import Path
from pydantic import BaseModel, Field, ConfigDict

from src.ui.buttons import Buttons
from src.ui.popups.popups import Fonts
from src.states import KeyState, HoverState


class ValidateJSON(BaseModel):
    model_config = ConfigDict(strict=True)
    username: str = Field(max_length=10)
    score: int = Field(ge=0, le=1000000000000000000)


def validate_json(data):
    if not data:
        return {}

    if not isinstance(data, dict):
        print("Invalid JSON file, should be dict, Try again!")
        return {}

    results = {}
    for username, score in data.items():
        try:
            ValidateJSON(username=username, score=score)
            results.update({username: score})
        except ValueError:
            print(f"Invalid Username or Score: {username}: {score}")

    return results


class Dashboard():
    def __init__(self, screen):
        self.screen = screen
        self.buttons = Buttons()
        self.font = Fonts().chars_input
        self.data = {}

    def add_scores_users(self):
        path = Path('data/scores/scores.json')
        if not path.exists():
            return

        try:
            with open(path, 'r') as f:
                data = json.load(f)

            data = validate_json(data)
            if not data:
                self.data = None
            else:
                self.data = data
        except json.JSONDecodeError:
            return

    def display_users_dashboard(self):
        if not self.data and self.data is not None:
            self.add_scores_users()

        if self.data is None:
            return

        users = sorted(self.data, key=lambda item: self.data.get(item ,0), reverse=True)
        score_start_x = 1425
        start_y = 293
        user_y = 56

        for user in users[:10]:
            name_start_x = 585
            for char in user.upper():
                img = self.font.get(char, ' ')
                self.screen.blit(img, (name_start_x, start_y))
                name_start_x += 25

            number = str(self.data.get(user, 0))
            start_x = score_start_x - (len(number) * 25)
            for num in number:
                digit = self.font.get(num, ' ')
                self.screen.blit(digit, (start_x, start_y))
                start_x += 25

            start_y += user_y

    def save_json(self, user_name, score):
        path = Path('data/scores/scores.json')
        path.parent.mkdir(parents=True, exist_ok=True)

        data = {}
        if path.exists():
            try:
                with open(path, 'r') as f:
                    data = json.load(f)

                data = validate_json(data)
            except json.JSONDecodeError:
                data = {}

        user = {user_name: score}
        valid_user = validate_json(user)
        if not valid_user:
            return

        previous = data.get(user_name, 0)
        if previous > score:
            score = previous
            user = {user_name: score}

        data.update(user)
        with open(path, 'w') as f:
            json.dump(data, f, indent=4)

    def check_dashboard_back_button(self, key_state, hover_state, event):
        x, y = pygame.mouse.get_pos()
        back_b = self.check_back_button(x, y)
        if event.type == pygame.MOUSEMOTION:
            if back_b:
                hover_state = HoverState.BACK_HOVER
            else:
                hover_state = HoverState.NO_HOVER
        elif event.type == pygame.MOUSEBUTTONDOWN and back_b:
            key_state = KeyState.BACK

        return (key_state, hover_state)
    
    @staticmethod
    def check_back_button(x, y):
        x_size = 288
        y_size = 72
        back_x_end = 816 + x_size
        back_y_end = 897 + y_size
        back = 816 <= x <= back_x_end and 897 <= y <= back_y_end
        return back