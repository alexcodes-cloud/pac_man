import pygame
from .View import View
from pathlib import Path


class LeaderBoard(View):
    def __init__(
        self, screen: pygame.Surface, file: Path
    ) -> None:
        self.screen = screen
        self.file = file

        self.background = pygame.image.load(
            "assets/leaderboard_background.png"
        )
        self.font = pygame.font.Font(
            None, 40
        )

    def render(self) -> None:
        self.screen.blit(self.background, (0, 0))
        data: dict = self._laod_date()
        if data:
            self._draw_scores(data)
            return
        self._draw_msg()

    def _load_data(self) -> dict:
        data = {}

        return data

    def draw_msg(self) -> None:
        pass

    def draw_scores(self) -> None:
        pass

    def handle_event(self, event):
        if event.key == pygame.K_ESCAPE:
            return "menu"
    