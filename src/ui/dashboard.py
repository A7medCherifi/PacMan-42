import pygame
import json

from pathlib import Path
from pydantic import BaseModel


class ValidateJSON(BaseModel):
    username: str
    score: int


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
        self.font = pygame.font.Font(None, 50)
        self.data = {}

    def add_scores_users(self):
        path = Path('data/scores/scores.json')
        if not path.exists():
            return

        try:
            with open(path, 'r') as f:
                data = json.load(f)

            data = validate_json(data)
            self.data = data
        except json.JSONDecodeError:
            return

    def display_users_dashboard(self):
        if not self.data:
            self.add_scores_users()

        users = sorted(self.data, key=lambda item: self.data[item], reverse=True)
        name_start_x = 585
        score_start_x = 1425
        start_y = 292
        user_y = 56

        for user in users[:10]:
            name = self.font.render(user, False, (216, 212, 211))
            self.screen.blit(name, (name_start_x, start_y))

            num = str(self.data[user])
            score = self.font.render(num, False, (216, 212, 211))
            score_width = score.get_width()
            self.screen.blit(score, (score_start_x - score_width, start_y))

            start_y += user_y

    def save_json(self, user_name):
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

        user = {user_name: 0}
        valid_user = validate_json(user)

        data.update(valid_user)
        with open(path, 'w') as f:
            json.dump(data, f, indent=4)