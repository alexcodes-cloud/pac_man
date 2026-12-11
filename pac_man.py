from main.game_manager import GameManager
import sys
from config.game_parser import ParseError


try:
    manager = GameManager(sys.argv[1])
except ParseError as e:
    print(e)
except KeyboardInterrupt:
    print("CTRL + C")
