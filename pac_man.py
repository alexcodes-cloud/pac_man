import sys
import pygame
from game_parser import Config_Parser
from Views import (
    game_interface
)


class GameManager:
    """
        Class That manage the game logic and Views switching .
    """

    def __init__(self, configue_file: str) -> None:
        """
            Initialize the game manager obj
        """

        """pygame logic ."""
        pygame.init()        

        self.screen = pygame.display.set_mode(
            size=(1280, 720)
        )

        """game config"""
        self.game_configue = Config_Parser.parse_config(
            configue_file
        )

        """Views"""
        self.Menu = ""
        self.LeaderBoard = ""
        self.Maze = game_interface.MazeUI(
            self.screen, self.game_configue
        )
        self.name_page = ""

        """Curent View"""
        self.view = self.Maze

        self.run()

    def run(self) -> None:
        """Method That run the Game ."""
        running = True

        while running:
            self.screen.fill("black")
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    running = False
                if event.type == pygame.KEYDOWN:
                    if event.key == pygame.K_ESCAPE:
                        running = False
            self.view.render()

            pygame.display.flip()

manager = GameManager(sys.argv[1])
