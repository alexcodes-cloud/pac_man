import pygame
from .View import View
from pathlib import Path
import json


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
            None, 35
        )
        self.msg_font = pygame.font.Font(
            None, 40
        )
        self.data = self._load_data()
        self.score_gap = 957
        self.name_gap = 437

    def render(self) -> None:
        self.screen.blit(self.background, (0, 0))
        if self.data:
            self._draw_scores()
            return
        self._draw_msg()

    def _load_data(self) -> dict:

        try:
            path = Path(self.file)

            with path.open("r") as f:
                loded = json.load(f)

            if type(loded) is not dict:
                print(
                    "Expected to load Scores As dict format ",
                    "But ", type(loded), "was Found"
                )
                return {}
            return loded

        except OSError as e:
            print(
                "Faild to load scores Because of:"
                "\n", e.strerror or e
            )
        except json.JSONDecodeError as e:
            print(
                "Faild to load Scores from the given file", f.name,
                "\nInvalid json format or Empty file"
            )

        return {}

    def _draw_msg(self) -> None:
        Text = "Theres No Scores To Display For Now"

        surf = self.msg_font.render(Text, True, "red")
        x, y = self.screen.get_width(), self.screen.get_height()

        x = (x // 2) - 250
        y //= 2

        self.screen.blit(surf, (x, y))

    def _draw_scores(self) -> None:
        data = [(name, score) for name, score in self.data.items()]
        sorted_scores = sorted(
            data, key=lambda x: x[1], reverse=True
        )

        y = 180
        x = 140

        for rank , n_s in enumerate(sorted_scores[:10], start=1):
            r = str(rank)
            name, score = n_s
            s = str(score)

            if rank < 10:
                r = "0" + r
            if len(name) > 10:
                name = name[:10]
            if score > 99999:
                s = "+99999"

            r = self.font.render(r, True, 'white')
            n = self.font.render(name, True, 'white')
            s = self.font.render(s, True, 'white')

            self._draw_rank(r, x, y)
            self._draw_name(n, x + self.name_gap, y)
            self._draw_score(s, x + self.score_gap, y)

            y += 47

    def _draw_score(
        self, name: str, x: int, y: int
    ) -> None:
        self.screen.blit(name, (x, y))

    def _draw_rank(
        self, name: str, x: int, y: int
    ) -> None:
        self.screen.blit(name, (x, y))

    def _draw_name(
        self, name: str, x: int, y: int
    ) -> None:
        self.screen.blit(name, (x, y))

    def handle_event(self, event):
        if event.key == pygame.K_ESCAPE:
            return "menu"
