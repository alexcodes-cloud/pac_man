import pygame
from .View import View
from typing import Any
from pathlib import Path
from helpers.loder import Loader


class LeaderBoard(View):
    """Displays the highest scores from a file."""

    def __init__(
        self, screen: pygame.Surface, file: Path, window: Any
    ) -> None:
        """
            Set up the leaderboard view and load its score data.

            Args:
                screen: Surface used to draw the leaderboard.
                file: Path to the file containing leaderboard data.
                window: Window that manages view switching.
        """
        self.screen = screen
        self.window = window
        self.file = file
        self.background = Loader.load_image(
            "assets/leaderboard/leaderboard_background.png"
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
        """Draw the leaderboard or a message when no scores are available."""

        if not self.loded:
            self.data = self._load_data()
            self.loded = True

        self.screen.blit(self.background, (0, 0))

        if self.data:
            self._draw_scores()
            return

        self._draw_msg()

    def _load_data(self) -> dict:
        """
            Load and validate leaderboard data from the file.

            Returns:
                dict: Valid player names and their scores, or an empty dictionary
                    if the data cannot be loaded.
        """
        try:
            loded = Loader.load_commented_json(self.file)
            return self._validated_loded_data(loded)

        except ValueError as e:
            print(e)
        except Exception:
            print(
                "Unexpected Error khla3ni while processing the file"
            )

        return {}

    def _validated_loded_data(self, loded: dict) -> dict:
        """
            Keep entries with non-empty names and non-negative integer scores.

            Args:
                loded: Raw leaderboard data to validate.

            Returns:
                dict: Valid player names and scores.
        """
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
        """Draw a message when there are no scores to display."""

        Text = "Theres No Scores To Display For Now"

        surf = self.msg_font.render(Text, True, "red")
        x, y = self.screen.get_width(), self.screen.get_height()

        x = (x // 2) - 250
        y //= 2

        self.screen.blit(surf, (x, y))

    def _draw_scores(self) -> None:
        """
            Draw a score at the given position.

            Args:
                score: Score value to display.
                x: Horizontal position.
                y: Vertical position.
                color: Text color.
        """
        data = [(name, score) for name, score in self.data.items()]
        sorted_scores = sorted(
            data, key=lambda x: x[1], reverse=True
        )

        y = 180
        x = 140

        for rank, n_s in enumerate(sorted_scores[:10], start=1):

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
        self, score: int, x: int, y: int, color: str
    ) -> None:
        """
            Draw a score at the given position.

            Args:
                score: Score value to display.
                x: Horizontal position.
                y: Vertical position.
                color: Text color.
        """
        score_text = str(score)

        if score > 99999:
            score_text = "+99999"

        score_sur = self.font.render(score_text, True, color)
        score_x = (x - score_sur.get_width()) + 62

        self.screen.blit(score_sur, (score_x, y))

    def _draw_rank(
        self, rank: int, x: int, y: int, color: str
    ) -> None:
        """
            Draw a rank at the given position.

            Args:
                rank: Rank number to display.
                x: Horizontal position.
                y: Vertical position.
                color: Text color.
        """
        rank_txt = str(rank)
        if rank < 10:
            rank_txt = "0" + rank_txt

        rank_sur = self.font.render(rank_txt, True, color)

        self.screen.blit(rank_sur, (x, y))

    def _draw_name(
        self, name: str, x: int, y: int, color: str
    ) -> None:
        """
            Draw a player name at the given position.

            Args:
                name: Player name to display.
                x: Horizontal position.
                y: Vertical position.
                color: Text color.
        """
        name = name[:10]
        name_sur = self.font.render(name, True, color)
        self.screen.blit(name_sur, (x, y))

    def handle_event(self, event: pygame.event.Event) -> Any:
        """
            Handle keyboard input for the leaderboard view.

            Args:
                event: Pygame event to process.

            Returns:
                Any: The result of handling the event, if applicable.
        """
        if event.key == pygame.K_ESCAPE:
            self.loded = False
            self.window.switch_view("menu")

    def get_color(self, rank: int) -> str:
        """
            Get the display color for a leaderboard rank.

            Args:
                rank: Rank number.

            Returns:
                str: Color assigned to the rank.
        """
        if rank in range(1, 4):
            return 'yellow'
        if rank == 4:
            return 'cyan'
        return 'white'
