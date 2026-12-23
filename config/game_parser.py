import rich
from typing import Any
from pathlib import Path
from helpers.loder import Loader
from errors.errors import ParseError
from config.default_config import default_values


class Config_Parser:
    """Parses and validates the game's JSON configuration file"""
    @staticmethod
    def Print_Warning(msg: str) -> None:
        """Print a config parsing warning using rich

        Args:
            msg: The warning message to display
        """

        rich.print(
            f"[red]Parse Warning: {msg}[/red]", end="\n\n"
        )

    @staticmethod
    def parse_config(file: str = "") -> dict:
        """Load, validate, and fill in defaults for the game config file

        Args:
            file: Path to the JSON configuration file to load

        Returns:
            The fully validated configuration dict, guaranteed to
            contain a valid content

        Raises:
            ParseError: If no file path was given.
            ValueError: If the file can't be read or isn't valid JSON
                (raised by ``Loader.load_commented_json``)
        """

        if file.split(".")[-1] != "json":
            raise ParseError(
                "'config file name' must end with .json :("
            )

        if not Path(file).is_file():
            raise ParseError("Config file is not found")

        try:
            file_content: dict[str, Any] = Loader.load_commented_json(file)
        except ValueError:
            file_content = dict()

        """highscore_filename"""
        default_hs = default_values["highscore_filename"]
        hs = file_content.get("highscore_filename")
        if not isinstance(hs, str):
            Config_Parser.Print_Warning(
                f"'highscore_filename' must be a str :(\n"
                f"Using default: {default_hs}"
            )
            file_content["highscore_filename"] = default_hs
        elif hs.split(".")[-1] != "json":
            Config_Parser.Print_Warning(
                f"'highscore_filename' must end with .json :(\n"
                f"Using default: {default_hs}"
            )
            file_content["highscore_filename"] = default_hs

        """player"""
        default_player = default_values["player"]
        if not isinstance(file_content.get("player"), dict):
            Config_Parser.Print_Warning(
                f"'player' must be a dict :(\n"
                f"Using default: {default_player}"
            )
            file_content["player"] = default_player.copy()

        player = file_content["player"]
        if (not isinstance(player.get("hearts"), int)
                or player.get("hearts") <= 0):
            Config_Parser.Print_Warning(
                f"player 'hearts' must be an int > 0 :(\n"
                f"Using default: {default_player['hearts']}"
            )
            player["hearts"] = default_player["hearts"]

        """score"""
        default_score = default_values["score"]
        if not isinstance(file_content.get("score"), dict):
            Config_Parser.Print_Warning(
                f"'score' must be a dict :(\n"
                f"Using default: {default_score}"
            )
            file_content["score"] = default_score.copy()

        score = file_content["score"]
        for key, default_val in default_score.items():
            if not isinstance(score.get(key), int) or score.get(key) <= 0:
                Config_Parser.Print_Warning(
                    f"score '{key}' must be an int > 0 :(\n"
                    f"Using default: {default_val}"
                )
                score[key] = default_val

        """levels"""
        default_levels = default_values["levels"]
        if (not isinstance(file_content.get("levels"), list) or
                len(file_content.get("levels", [])) == 0):
            Config_Parser.Print_Warning(
                f"'levels' must be a non empty list :(\n"
                f"Using default: {default_levels}"
            )
            file_content["levels"] = [lvl.copy() for lvl in default_levels]

        levels = file_content["levels"]
        positive_int_keys = {
            "level", "width", "height", "time_limit", "pacgums"
        }

        for i, level in enumerate(levels):
            if i < len(default_levels):
                default_level = default_levels[i]
            else:
                default_level = {}

            if not isinstance(level, dict):
                if default_level:
                    Config_Parser.Print_Warning(
                        f"Level {i + 1} must be a dict :(\n"
                        f"Using default: {default_level}"
                    )
                    levels[i] = default_level.copy()
                else:
                    Config_Parser.Print_Warning(
                        f"Level {i + 1} must be a dict "
                        "and has no default, skipping :("
                    )
                    levels[i] = None
                continue

            for key, default_val in default_level.items():
                if key not in level:
                    Config_Parser.Print_Warning(
                        f"Level {i + 1}: missing '{key}' :(\n"
                        f"Using default: {default_val}"
                    )
                    level[key] = default_val

            for key in list(level.keys()):
                default_val = default_level.get(key)
                has_default = key in default_level

                if not isinstance(level[key], int):
                    if has_default:
                        Config_Parser.Print_Warning(
                            f"Level {i + 1}: '{key}' must be an int :(\n"
                            f"Using default: {default_val}"
                        )
                        level[key] = default_val
                    else:
                        Config_Parser.Print_Warning(
                            f"Level {i + 1}: '{key}' must be an int "
                            "and has no default, removing field :("
                        )
                        del level[key]
                    continue

                if key in positive_int_keys and level[key] <= 0:
                    if has_default:
                        Config_Parser.Print_Warning(
                            f"Level {i + 1}: '{key}' must be > 0 :(\n"
                            f"Using default: {default_val}"
                        )
                        level[key] = default_val
                    else:
                        Config_Parser.Print_Warning(
                            f"Level {i + 1}: '{key}' must be > 0 "
                            "and has no default, removing field :("
                        )
                        del level[key]
                    continue

                max_limits = {
                    "level": 100,
                    "width": 50,
                    "height": 42,
                }

                if key in max_limits and level[key] > max_limits[key]:
                    limit = max_limits[key]
                    Config_Parser.Print_Warning(
                        f"Level {i + 1}: '{key}' must be <= {limit} :(\n"
                        f"Using default: {default_val}"
                    )
                    level[key] = default_val
                    continue

                if key == "pacgums":
                    width = level.get("width", default_level.get("width"))
                    height = level.get("width", default_level.get("height"))
                    if isinstance(width, int) and isinstance(height, int):
                        max_pacgums = width * height - 5
                        if level[key] > max_pacgums:
                            Config_Parser.Print_Warning(
                                f"Level {i + 1}: 'pacgums' ({level[key]}) "
                                "exceeds"
                                f"max allowed ({max_pacgums}) :(\n"
                                f"Using default: {default_val}"
                            )
                            level[key] = default_val

        file_content["levels"] = [lvl for lvl in levels if lvl is not None]
        return file_content
