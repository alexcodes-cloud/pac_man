import time
import pygame
from config.game_parser import Config_Parser
from Views.maze_ui import MazeUI
from Views.menu_view import Menu
from Views.name import NameView
from Views.leaderboard import LeaderBoard
from Views.instructions import Instructions
from backend.events import GameEvent


class GameManager:
    """Manage game logic and view switching."""

    def __init__(self, config_file: str) -> None:

        pygame.init()

        self.screen = pygame.display.set_mode(size=(1280, 720))
        self.game_config = Config_Parser.parse_config(config_file)
        self._build_views()
        self.view = self.VIEWS["instructions"]
        self.FPS = 60
        self.FRAMRE_TIME = 1 / self.FPS
        self.run()

    def _build_views(self) -> None:
        menu = Menu(self.screen)
        leaderboard = LeaderBoard(
            self.screen,
            self.game_config.get("highscore_filename")
        )
        maze = MazeUI(self.screen, self.game_config)
        name = NameView(
                self.screen,
                self.game_config.get("highscore_filename")
        )
        instruction = Instructions(self.screen)

        self.VIEWS = {
            "menu": menu,
            "leaderboard": leaderboard,
            "maze": maze,
            "name": name,
            "instructions": instruction
        }
        name.ui_result = maze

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
                        if type(self.view) == MazeUI:
                            self.view.game.resume_time()

            if not self.running:
                break

            switch = self.view.update(dt)

            if switch:
                self.view = self.VIEWS[switch]
                if type(self.view) == MazeUI:
                    self.view.game.resume_time()

            self.view.render()

            frame_duration = time.perf_counter() - current_time

            if frame_duration < self.FRAMRE_TIME:
                remaining = self.FRAMRE_TIME - frame_duration
                time.sleep(remaining)

            pygame.display.flip()
