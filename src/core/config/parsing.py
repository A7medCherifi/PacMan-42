from src.errors import ParsingError

from pydantic import BaseModel, field_validator, ConfigDict
from pathlib import Path
import json


def check_int_validation(key, value, max, min, default):
    """Check the value if its valid return it or return its default"""
    if isinstance(value, bool) or not isinstance(value, int):
        print(f"[config] '{key}' value must be 'int', tok default: {default}")
        return default

    if value > max or value < min:
        print(f"[config] '{key}' must be between {min} and {max}, tok default: {default}")
        return default

    return value


class ValidConfig(BaseModel):
    model_config = ConfigDict(extra="ignore")

    points_per_pacgum: int = 100
    points_per_super_pacgum: int = 250
    points_per_ghost: int = 500
    seed: int = 42
    level_max_time: int = 60

    @field_validator('points_per_pacgum', mode='before')
    @classmethod
    def validate_points_pacgum(cls, pacgum):
        """Validate the Points_per_pacgum attribute and return valid or default value"""
        return check_int_validation('points_per_pacgum', pacgum, 200, 10, 100)
    
    @field_validator('points_per_super_pacgum', mode='before')
    @classmethod
    def validate_points_super(cls, super_pacgum):
        """Validate the points_per_super_pacgum and return valid or default value"""
        return check_int_validation('points_per_super_pacgum', super_pacgum, 500, 200, 250)

    @field_validator('points_per_ghost', mode='before')
    @classmethod
    def validate_points_ghost(cls, ghost):
        """Validate the Points_per_ghost attribute and return valid or default value"""
        return check_int_validation('points_per_ghost', ghost, 800, 500, 500)
    
    @field_validator('seed', mode='before')
    @classmethod
    def validate_seed(cls, seed):
        """Validate the seed attribute and return valid or default value"""
        return check_int_validation('seed', seed, 10000, 0, 42)

    @field_validator('level_max_time', mode='before')
    @classmethod
    def validate_level_time(cls, level_max_time):
        """Validate the level_max_time attribute and return valid or default value"""
        return check_int_validation('level_max_time', level_max_time, 300, 10, 60)


class Parsing:
    def __init__(self, config):
        self.config = config

    def parse_config(self):
        """Parse the config file using pydantic"""
        path = Path(self.config)
        if not path.exists() or path.suffix != '.json':
            raise ParsingError("Invalid config file!")

        try:
            with open(path, 'r') as file:
                data = file.read()
        except OSError:
            raise ParsingError("Cant read config.json")

        config_input = []
        for line in data.splitlines():
            if line.strip().startswith('#'):
                continue
            config_input.append(line)

        try:
            config_dict = json.loads('\n'.join(config_input)) 
        except json.JSONDecodeError:
            raise ParsingError("Invalid Json config!")

        if not isinstance(config_dict, dict):
            raise ParsingError("Config must be a JSON object { ... }!")

        for name in ValidConfig.model_fields:  # Get all the model attributes and see if all of them exist
            if name not in config_dict:
                print(f"[config] '{name}' missing, tok default")

        try:
            parsing = ValidConfig(**config_dict)
        except ValueError:
            raise ParsingError("Invalid Parsing!")

        return parsing
