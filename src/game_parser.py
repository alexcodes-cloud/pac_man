import json


class ParseError(Exception):
    ...


class Parse:
    @staticmethod
    def ParseWarn(msg: str):
        print(f"[Parse Warning]: {msg}")

    @staticmethod
    def parse_config_file(file_name: str):
        try:
            with open(file_name) as file:
                json_data = json.load(file)
        except FileNotFoundError:
            raise ParseError(f"Config file '{file_name}' was not found.")
        except json.JSONDecodeError as e:
            raise ParseError(
                f"Invalid JSON: {e.msg} (line {e.lineno}, column {e.colno})"
            )

        player_defaults = {"hearts": 3}
        if ("player" not in json_data or
                not isinstance(json_data["player"], dict)):
            Parse.ParseWarn("'player' must be a dict. Using defaults.")
            json_data["player"] = player_defaults.copy()

        player = json_data["player"]
        if (not isinstance(player.get("hearts"), int) or
                player.get("hearts", 0) <= 0):
            Parse.ParseWarn(
                f"player 'hearts' must be an int > 0. "
                f"Using default: {player_defaults['hearts']}"
            )
            player["hearts"] = player_defaults["hearts"]

        score_defaults = {
            "pacgum": 10,
            "super_pacgum": 50,
            "ghost": 200
        }
        if ("score" not in json_data or
                not isinstance(json_data["score"], dict)):
            Parse.ParseWarn("'score' must be a dict. Using defaults.")
            json_data["score"] = score_defaults.copy()
        score = json_data["score"]

        for key, default_val in score_defaults.items():
            if not isinstance(score.get(key), int) or score.get(key, 0) <= 0:
                Parse.ParseWarn(
                    f"score '{key}' must be an int > 0. "
                    f"Using default: {default_val}"
                )
                score[key] = default_val

        level_keys = {
            "level": 1,
            "width": 40,
            "height": 40,
            "seed": 42,
            "time_limit": 90,
            "pacgums": 30
        }
        if ("levels" not in json_data or
                not isinstance(json_data["levels"], list) or
                len(json_data["levels"]) == 0):
            Parse.ParseWarn(
                "'levels' must be a non-empty list. Using defaults."
            )
            json_data["levels"] = [level_keys.copy()]
        levels = json_data["levels"]

        for i, level in enumerate(levels, start=1):
            if not isinstance(level, dict):
                Parse.ParseWarn(
                    f"Level {i} must be a dict. Replacing with defaults."
                )
                levels[i - 1] = level_keys.copy()
                continue

            for key, default_val in level_keys.items():
                if key not in level:
                    Parse.ParseWarn(
                        f"Level {i}: missing '{key}'. "
                        f"Using default: '{default_val}'"
                    )
                    level[key] = default_val
                    continue

<<<<<<< HEAD:src/game_parser.py
            if not isinstance(level["level"], int):
                raise ParseError(f"Level {i}: 'level' must be an integer")

            if level["level"] <= 0:
                raise ParseError(f"Level {i}: 'level_' must be > 0")

            for key in ("width", "height", "time_limit", "pacgums"):
=======
>>>>>>> 642e770fb7b874bd4e1e85042735d393d188fb3e:game_parser.py
                if not isinstance(level[key], int):
                    Parse.ParseWarn(
                        f"Level {i}: '{key}' must be an int. "
                        f"Using default: '{default_val}'"
                    )
                    level[key] = default_val
                    continue

                if key != "seed" and level[key] <= 0:
                    Parse.ParseWarn(
                        f"Level {i}: '{key}' must be > 0. "
                        f"Using default: '{default_val}'"
                    )
                    level[key] = default_val

        return json_data


if __name__ == "__main__":
    try:
        data = Parse.parse_config_file("./json_data/game_config.json")
    except ParseError as msg:
        print(msg)
