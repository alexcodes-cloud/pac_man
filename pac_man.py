import sys
import time
import pygame
from config.game_parser import Config_Parser, ParseError
from Views.maze_ui import MazeUI
from Views.menu_view import Menu


class GameManager:
    """Manage game logic and view switching."""

    def __init__(self, config_file: str) -> None:
        pygame.init()

        self.screen = pygame.display.set_mode(size=(1280, 720))

        self.game_config = Config_Parser.parse_config(config_file)

        self.VIEWS = {
            "menu": Menu(self.screen),
            "leaderboard": "",
            "maze": MazeUI(self.screen, self.game_config),
            "name_page": "",
        }

        self.view = self.VIEWS["menu"]

        self.run()

    def run(self) -> None:
        self.running = True

        previous_time = time.perf_counter()

        while self.running:

            current_time = time.perf_counter()
            dt = current_time - previous_time
            previous_time = current_time

            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    self.running = False
                    continue

                if event.type == pygame.KEYDOWN:
                    switch = self.view.handle_event(event)

                    if switch:
                        if switch == "exit":
                            self.running = False
                            continue

                        self.view = self.VIEWS[switch]

            if not self.running:
                break

            self.view.update(dt)

            self.view.render()

            pygame.display.flip()


try:
    manager = GameManager(sys.argv[1])
except ParseError as e:
    print(e)
except KeyboardInterrupt:
    print("CTRL + C")