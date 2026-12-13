import time
import pygame
from config.game_parser import Config_Parser
from Views.maze_ui import MazeUI
from Views.menu_view import Menu
from Views.name import NameView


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
            "name": NameView(
                self.screen,
                self.game_config.get("highscore_filename")
            ),
        }
        self.view = self.VIEWS["menu"]
        self.FPS = 60
        self.FRAMRE_TIME = 1 / self.FPS
        self.run()

    def run(self) -> None:
        self.running = True

        previous_time = time.perf_counter()

        while self.running:
            self.screen.fill('black')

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

            switch = self.view.update(dt)

            if switch:
                self.view = self.VIEWS[switch]

            self.view.render()

            frame_duration = time.perf_counter() - current_time

            if frame_duration < self.FRAMRE_TIME:
                remaining = self.FRAMRE_TIME - frame_duration
                time.sleep(remaining)

            pygame.display.flip()
