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
        self.loded = False

    def render(self) -> None:
        if not self.loded:
            self.data = self._load_data()
            self.loded = True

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
            return self._validated_loded_data(loded)
    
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

    def _validated_loded_data(self, loded: dict) -> dict:
        validated = {}

        for name, score in loded.items():

            try:
                nb = int(score)

                if not name.strip() or nb < 0:
                    continue
            except Exception:
                continue

            validated[name] = nb

        return validated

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

            color = self.get_color(rank)

            self._draw_rank(rank, x, y, color)

            self._draw_name(
                n_s[0], x + self.name_gap, y, color
            )

            self._draw_score(
                n_s[1], x + self.score_gap, y, color
            )

            y += 47

    def _draw_score(
        self, score: str, x: int, y: int, color: str
    ) -> None:
        score_text = str(score)

        if score > 99999:
            score_text = "+99999"

        score_sur = self.font.render(score_text, True, color)
        score_x = (x - score_sur.get_width()) + 62

        self.screen.blit(score_sur, (score_x, y))

    def _draw_rank(
        self, rank: int, x: int, y: int, color: str
    ) -> None:
        rank_txt = str(rank)
        
        if rank < 10:
            rank_txt = "0" + rank_txt

        rank_sur = self.font.render(rank_txt, True, color)

        self.screen.blit(rank_sur, (x, y))

    def _draw_name(
        self, name: str, x: int, y: int, color: str
    ) -> None:
        name = name[:10]
        name_sur = self.font.render(name, True, color)
        self.screen.blit(name_sur, (x, y))

    def handle_event(self, event):
        if event.key == pygame.K_ESCAPE:
            self.loded = False
            return "menu"

    def get_color(self, rank: int):
        if rank in range(1, 4):
            return 'yellow'
        if rank == 4:
            return 'cyan'
        return 'white'