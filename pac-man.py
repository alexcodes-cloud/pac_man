import sys
import pygame
from main.game_manager import GameManager
from errors.errors import ParseError, ImageLoadingError


try:
    if len(sys.argv) != 2:
        print(
            "\nThe program must receive exactly one argument, 'config file'"
            "\nUsage example: 'uv run pac_man.py game_config.json'"
        )
        exit()

    manager = GameManager(sys.argv[1])

except ValueError as e:
    print(e)
except ParseError as e:
    print(e)
except KeyboardInterrupt:
    print("CTRL + C")
except ImageLoadingError as e:
    print(e)
except pygame.error as e:
    print(
        "there is an unexpected issue with pygame:"
        f"\n{e}"
    )
