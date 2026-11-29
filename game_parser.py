import json
from default_config import default_values
import rich


class ParseError(Exception):
    ...


class Config_Parser:
    @staticmethod
    def Print_Warning(msg: str):
        rich.print(
            f"[red]Parse Warning: {msg}[/red]", end="\n\n"
        )

    @staticmethod
    def parse_config(file: str = "") -> dict:
        """
            Add an empty string in case the configue file didnt recieved for the user
            the subject required the program run with the folowing command:
                    $ 'python3  pac_man.py  configue.json'
            
            But i think we should use the default game configue insted because they
            mention only print warning and stik with defaults .
        """

        if not file:
            raise ParseError(f"Config file didn't recieved !")

        try:
            with open(file) as f:
                file_content = json.load(f)
        except FileNotFoundError:
            raise ParseError(f"Config file '{file}' was not found :(")
        except PermissionError:
            raise ParseError(f"Theres no enough permissions to read the following file: '{file}' :(")
        except json.JSONDecodeError as e:
            raise ParseError(
                f"Invalid JSON format {e.msg}: (line {e.lineno}, column {e.colno})"
            )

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
        if not isinstance(player.get("hearts"), int) or player.get("hearts") <= 0:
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
                len(file_content.get("levels")) == 0):
            Config_Parser.Print_Warning(
                f"'levels' must be a non empty list :(\n"
                f"Using default: {default_levels}"
            )
            file_content["levels"] = [lvl.copy() for lvl in default_levels]

        levels = file_content["levels"]
        positive_int_keys = {"level", "width", "height", "time_limit", "pacgums"}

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
                        f"Level {i + 1} must be a dict and has no default, skipping :("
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
                            f"Level {i + 1}: '{key}' must be an int and has no default, removing field :("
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
                            f"Level {i + 1}: '{key}' must be > 0 and has no default, removing field :("
                        )
                        del level[key]

        file_content["levels"] = [lvl for lvl in levels if lvl is not None]
        return file_content


if __name__ == "__main__":
    try:
        data = Config_Parser.parse_config("game_config.json")
        print(data)
    except ParseError as msg:
        print(msg)
