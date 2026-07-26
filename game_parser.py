import json


class ParseError(Exception):
    ...


class Parse:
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
        required_keys = [
            "highscore_filename",
            "player",
            "score",
            "levels"
        ]
        for key in required_keys:
            if key not in json_data:
                raise ParseError(
                    f"Missing required key: '{key}'"
                )
        player = json_data["player"]
        if not isinstance(player, dict):
            raise ParseError("'player' must be a dict")

        if "hearts" not in player:
            raise ParseError(
                "Missing required key: 'hearts' inside the player dict"
            )

        if not isinstance(player["hearts"], int):
            raise ParseError("player 'hearts' must be an integer")

        if player["hearts"] <= 0:
            raise ParseError("player 'hearts' must be > 0")

        score = json_data["score"]
        if not isinstance(score, dict):
            raise ParseError("'score' must be a dict")

        score_keys = [
            "pacgum",
            "super_pacgum",
            "ghost"
        ]

        for key in score_keys:
            if key not in score:
                raise ParseError(f"Missing required key: inside score '{key}'")
            if not isinstance(score[key], int):
                raise ParseError(f"score {key} must be an integer")
            if score[key] <= 0:
                raise ParseError(f"score {key} must be > 0")

        levels = json_data["levels"]
        if not isinstance(levels, list):
            raise ParseError("'levels' must be a list of dict items")

        if len(levels) == 0:
            raise ParseError("'levels' cannot be empty")

        level_keys = {
            "level_name": 1,
            "width": 40,
            "height": 40,
            "seed": 42, # (-1 random)
            "time_limit": 90,
            "pacgums": 30 #        (width * hight) - 4
        }

        for i, level in enumerate(levels, start=1):
            if not isinstance(level, dict):
                raise ParseError(f"Level {i} must be a dict")

            for key in level_keys:
                if key not in level:
                    raise ParseError(
                        f"Missing required key {key} in level {i}"
                    )

            if not isinstance(level["level_name"], int):
                raise ParseError(f"Level {i}: 'level_name' must be an integer")

            if level["level_name"] <= 0:
                raise ParseError(f"Level {i}: 'level_name' must be > 0")

            for key in ("width", "height", "time_limit", "pacgums"):
                if not isinstance(level[key], int):
                    raise ParseError(
                        f"Level {i}: '{key}' must be an integer"
                    )
                if level[key] <= 0:
                    raise ParseError(
                        f"Level {i}: 'key' must be > 0"
                    )

            if not isinstance(level["seed"], int):
                raise ParseError(f"Level {i}: 'seed' must be an integer")

        return json_data


if __name__ == "__main__":
    try:
        data = Parse.parse_config_file("./json_data/game_config.json")
    except ParseError as msg:
        print(msg)
