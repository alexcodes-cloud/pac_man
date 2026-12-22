import json
import pygame
from typing import Any
from pathlib import Path
from Views.View import View
from helpers.loder import Loader
from backend.events import GameEvent


class NameView(View):
    """Collects a player's name and saves their score."""

    def __init__(
        self, screen: pygame.Surface, file: str,
        window: Any, max_length: int = 10
    ) -> None:
        """
            Set up the name entry view.

            Args:
                screen: Surface used to draw the view.
                file: Path to the score file.
                window: Window that manages view switching.
                max_length: Maximum number of characters in the name.
        """
        self.screen = screen
        self.window = window
        self.name = ""
        self.max_length = max_length
        self.name_font = pygame.font.Font(None, 80)
        self.msg_font = pygame.font.Font(None, 50)
        self.color = "#FFD43B"
        self.upper = False
        self.image = Loader.load_image(
            "assets/name/name_view_background.jpeg"
        )
        self.ui_result: Any = None

        self.file = Path(file)

        self.key_map = {
            **{
                getattr(pygame, f"K_{letter}"): letter
                for letter in "abcdefghijklmnopqrstuvwxyz0123456789."
                if hasattr(pygame, f"K_{letter}")
            },
            pygame.K_SPACE: " "
        }

    def handle_event(self, event: pygame.event.Event) -> Any:
        """
            Handle name entry, deletion, capitalization, and submission.

            Args:
                event: Keyboard event to process.

            Returns:
                Any: None.
        """
        if event.key == pygame.K_CAPSLOCK:
            self.upper = not self.upper

        if event.key == pygame.K_BACKSPACE:
            self.name = self.name[:-1]

        elif event.key == pygame.K_RETURN:
            if self.name.strip():
                self.assigne_the_score(
                    name=self.name.strip(),
                    score=self.ui_result.game_result.score
                )
                self.name = ""
                self.window.switch_view("menu")

        elif event.key in self.key_map:
            if len(self.name) < self.max_length:
                self.name += self.key_map[event.key] if not self.upper\
                    else self.key_map[event.key].upper()

        return None

    def render(self) -> None:
        """Draw the result message and current name entry."""

        self.screen.blit(self.image)

        name = self.name

        if len(self.name) < self.max_length:
            name = self.name + "_"

        text = self.name_font.render(
            name,
            True,
            self.color
        )

        x = (self.screen.get_width() * 0.5) - (text.get_width() * 0.5)
        y = (self.screen.get_height() // 2) + 16

        self._draw_message(self.ui_result.game_result)

        self.screen.blit(text, (x, y))

    def _draw_message(self, result: GameEvent) -> None:
        """
            Draw the game result message and final score.

            Args:
                result: Game result to display.
        """
        message = result.message + f" Your final score: {str(result.score)}"
        text = self.msg_font.render(message, True, result.color)

        x = (self.screen.get_width() * 0.5) - (text.get_width() * 0.5)
        y = (self.screen.get_height() * 0.5) - 100

        self.screen.blit(text, (x, y))

    def assigne_the_score(self, name: str, score: int) -> None:
        """
            Save a player's score unless their existing score is higher.

            Args:
                name: Player name to save.
                score: Score to save.
        """
        if not self.file.is_file():
            self.update_file({name: score})
            return

        try:
            data = Loader.load_commented_json(self.file)
            isexist = data.get(name)

            if isexist is not None and isexist > score:
                return

            data[name] = score
            self.update_file(data=data)

        except ValueError as e:
            print(e)
        except Exception:
            print(
                "Unexpected Error khla3ni while processing the file"
            )

    def update_file(self, data: dict) -> None:
        """
            Write score data to the score file.

            Args:
                data: Player names and scores to write.
        """
        try:
            with self.file.open("w") as f:
                json.dump(data, f, indent=3)

        except OSError as e:
            print(
                "Failed to Update the score file",
                "\nBecause of :", e.strerror or e
            )
        return
