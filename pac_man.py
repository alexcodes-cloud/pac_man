import sys
import pygame
from game_parser import Config_Parser, ParseError
from Views.game_interface import MazeUI
from Views.menu import Menu
from Views.interface import View


class GameManager:
    """
        Class That manage the game logic and Views switching .
    """

    def __init__(self, config_file: str) -> None:
        """
            Initialize the game manager obj
        """

        """pygame logic ."""
        pygame.init()

        self.screen = pygame.display.set_mode(
            size=(1280, 720)
        )

        """game config"""
        self.game_config = Config_Parser.parse_config(
            config_file
        )

        """Views"""
        views = {
            "menu": Menu(self.screen),
            "leaderboard": "",
            "maze": MazeUI(self.screen, self.game_config,),
            "name_page": "",
        }

        """Current View"""
        self.view = views.get("maze")

        self.run()

    def run(self) -> None:
        """Method That run the Game ."""
        running = True

        while running:
            self.screen.fill("#19191E")

            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    running = False
                if event.type == pygame.KEYDOWN:
                    if event.key == pygame.K_ESCAPE:
                        running = False

            self.view.render()

            pygame.display.flip()


try:
    manager = GameManager(sys.argv[1])
except ParseError as e:
    print(e)
except KeyboardInterrupt:
    print("TRL + C")
