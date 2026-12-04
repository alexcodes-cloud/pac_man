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
        pygame.init()
        self.screen = pygame.display.set_mode(
            size=(1280, 720)
        )

        self.game_config = Config_Parser.parse_config(
            config_file
        )

        self.VIEWS = {
            "menu": Menu(self.screen),
            "leaderboard": "",
            "maze": MazeUI(self.screen, self.game_config,),
            "name_page": "",
        }

        self.view = self.VIEWS.get("menu")

        self.run()

    def run(self) -> None:
        """Method That run the Game ."""
        self.running = True

        while self.running:
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    self.running = False

                if event.type == pygame.KEYDOWN:
                    switch = self.view.handle_event(event)
    
                    if switch:
                        if switch == "exit":
                            self.running = False
                            continue
                        self.view = self.VIEWS[switch]

            self.view.render()

            pygame.display.flip()


try:
    manager = GameManager(sys.argv[1])
except ParseError as e:
    print(e)
except KeyboardInterrupt:
    print("TRL + C")
