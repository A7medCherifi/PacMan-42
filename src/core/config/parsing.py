from src.errors import ParsingError

from pydantic import BaseModel, field_validator, ConfigDict
from pathlib import Path
import json
from typing import Any, List


def check_int_validation(
    key: str, value: Any, max: int, min: int, default: int
) -> int:
    """Check value of attributes and printing the config miss in case.

    Args:
        key: The name of the config key
        value: The value number.
        max: The max value.
        min: The min value.
        default: The default value if not valid.

    Returns:
        int: The valid value.
    """
    if isinstance(value, bool) or not isinstance(value, int):
        print(f"[config] '{key}' value must be 'int', tok default: {default}")
        return default

    if value > max or value < min:
        print(
            f"[config] '{key}' must be between {min} and "
            f"{max}, tok default: {default}"
        )
        return default

    return value


class ValidConfig(BaseModel):
    """Pars the config file using pydantic model."""

    model_config = ConfigDict(extra="ignore")

    points_per_pacgum: int = 100
    points_per_super_pacgum: int = 250
    points_per_ghost: int = 500
    seed: int = 42
    level_max_time: int = 60

    @field_validator("points_per_pacgum", mode="before")
    @classmethod
    def validate_points_pacgum(cls, pacgum: Any) -> int:
        """Check the value given of points_per_pacgum.

        Args:
            pacgum: points_per_pacgum attribute.

        Returns:
            int: valid value.
        """
        return check_int_validation("points_per_pacgum", pacgum, 200, 10, 100)

    @field_validator("points_per_super_pacgum", mode="before")
    @classmethod
    def validate_points_super(cls, super_pacgum: Any) -> int:
        """Check the value given of points_per_super_pacgum.

        Args:
            super_pacgum: points_per_super_pacgum attribute.

        Returns:
            int: valid value.
        """
        return check_int_validation(
            "points_per_super_pacgum", super_pacgum, 500, 200, 250
        )

    @field_validator("points_per_ghost", mode="before")
    @classmethod
    def validate_points_ghost(cls, ghost: Any) -> int:
        """Check the value given of points_per_ghost.

        Args:
            ghost: points_per_ghost attribute.

        Returns:
            int: valid value.
        """
        return check_int_validation("points_per_ghost", ghost, 800, 500, 500)

    @field_validator("seed", mode="before")
    @classmethod
    def validate_seed(cls, seed: Any) -> int:
        """Check the value given of seed.

        Args:
            seed: seed attribute.

        Returns:
            int: valid value.
        """
        return check_int_validation("seed", seed, 10000, 0, 42)

    @field_validator("level_max_time", mode="before")
    @classmethod
    def validate_level_time(cls, level_max_time: Any) -> int:
        """Check the value given of level_max_time.

        Args:
            level_max_time: level_max_time attribute.

        Returns:
            int: valid value.
        """
        return check_int_validation(
            "level_max_time", level_max_time, 300, 10, 60
        )


class Parsing:
    """Read the config file and turn a ValidConfig object."""

    def __init__(self, config: str) -> None:
        """intialize the config file.

        Args:
            config: The path to the JSON config file.
        """
        self.config: str = config
        self.keys = []

    def parse_config(self) -> ValidConfig:
        """Parse the config file.

        Returns:
            ValidConfig: pydantic object.

        Raises:
            ParsingError: rais error if something went wrong.
        """
        path: Path = Path(self.config)
        if not path.exists() or path.suffix != ".json":
            raise ParsingError("Invalid config file!")

        try:
            with open(path, "r") as file:
                data: str = file.read()
        except OSError:
            raise ParsingError("Cant read config.json")

        config_input: List[str] = []
        for line in data.splitlines():
            if line.strip().startswith("#"):
                continue
            
            # self.check_for_duplicate(line)
            config_input.append(line)

        try:
            config_dict: Any = json.loads("\n".join(config_input), object_pairs_hook=self.reject_duplicates) 
        except json.JSONDecodeError:
            raise ParsingError("Invalid Json config!")

        if not isinstance(config_dict, dict):
            raise ParsingError("Config must be a JSON object { ... }!")

        for name in ValidConfig.model_fields:
            if name not in config_dict:
                print(f"[config] '{name}' missing, tok default")

        try:
            parsing: ValidConfig = ValidConfig(**config_dict)
        except ValueError:
            raise ParsingError("Invalid Parsing!")

        return parsing

    @staticmethod
    def reject_duplicates(items: List[tuple[str, Any]]) -> dict[str, Any]:
        keys = [key for key, _ in items]
        if len(keys) != len(set(keys)):
            raise ParsingError("Config can't have duplicate variables!")
        return dict(items)

    # def check_for_duplicate(self, line):
    #     if not ':' in line:
    #         return 

    #     string = line
    #     keys = []

    #     while True:
    #         items = string.partition(':')
    #         key = items[0]
    #         if ',' in items[0]:
    #             key = items[0].split(',')[-1]
            
    #         keys.append(key.strip().strip('"'))
    #         if not ':' in items[2]:
    #             break

    #         string = items[2].strip()

    #     for key in keys:
    #         if key in self.keys:
    #             raise ParsingError(f"{key} is duplicated in config file !")
    #         else:
    #             self.keys.append(key)
