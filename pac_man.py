from main.game_manager import GameManager
import sys
from config.game_parser import ParseError


try:
    if len(sys.argv) <= 1:
        print(
            "\nThe program most recieve the configue file !"
            "\nUsage example: 'uv run pac_man.py game_config.json'"
        )
        exit()
    manager = GameManager(sys.argv[1])
except ParseError as e:
    print(e)
except KeyboardInterrupt:
    print("CTRL + C")
