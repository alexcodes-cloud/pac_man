import time
import pygame
from config.game_parser import Config_Parser
from Views.maze_ui import MazeUI
from Views.menu_view import Menu
from Views.name import NameView
from Views.leaderboard import LeaderBoard
from Views.instructions import Instructions
from Views.pause_menu import PauseMenu


class GameManager:
    """Sets up the game, manages views, and runs the main loop."""

    def __init__(self, config_file: str) -> None:
        """
            Initialize Pygame, load configuration,
            build views, and start the game.

            Args:
                config_file: Path to the game configuration file.
        """
        pygame.init()

        self.screen = pygame.display.set_mode(size=(1280, 720))
        self.game_config = Config_Parser.parse_config(config_file)
        self._build_views()
        self.view = self.VIEWS["menu"]
        self.FPS = 60
        self.FRAME_TIME = 1 / self.FPS
        self.run()

    def _build_views(self) -> None:
        """Create the game views and store them by name."""

        menu = Menu(self.screen, self)
        leaderboard = LeaderBoard(
            self.screen,
            self.game_config.get("highscore_filename", ""), self
        )
        maze = MazeUI(self.screen, self.game_config, self)
        name = NameView(
                self.screen,
                self.game_config.get("highscore_filename", ""), self
        )
        instruction = Instructions(self.screen, self)
        pause = PauseMenu(self.screen, self)

        self.VIEWS = {
            "menu": menu,
            "leaderboard": leaderboard,
            "maze": maze,
            "name": name,
            "instructions": instruction,
            "pause": pause
        }
        name.ui_result = maze

    def switch_view(self, view_name: str) -> None:
        """
            Switch to a named view or stop the game when asked to exit.

            Args:
                view_name: Name of the view to display, or "exit".
        """
        if view_name in self.VIEWS:
            self.view = self.VIEWS[view_name]

            if isinstance(self.view, MazeUI):
                self.view.game.resume_time()

        elif view_name == "exit":
            self.running = False

    def run(self) -> None:
        """
            Run the main game loop, processing events
            and updating the view.
        """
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
                    self.view.handle_event(event)

            self.view.update(dt)
            self.view.render()

            frame_duration = time.perf_counter() - current_time

            if frame_duration < self.FRAME_TIME:
                remaining = self.FRAME_TIME - frame_duration
                time.sleep(remaining)

            pygame.display.flip()
