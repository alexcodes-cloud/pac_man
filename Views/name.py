from Views.View import View
import pygame
from pathlib import Path
import json
from backend.events import GameEvent
from typing import Any


class NameView(View):

    def __init__(
        self, screen: pygame.Surface, file: str,
        max_length: int = 10
    ) -> None:
        self.name = ""
        self.max_length = max_length
        self.screen = screen
        self.name_font = pygame.font.Font(None, 80)
        self.msg_font = pygame.font.Font(None, 50)
        self.color = "#FFD43B"
        self.upper = False
        self.image = pygame.image.load(
            "assets/name_view_background.jpeg"
        )
        self.ui_result: Any = None

        self.file = Path(file)

        self.key_map = {
            **{
                getattr(pygame, f"K_{letter}"): letter
                for letter in "abcdefghijklmnopqrstuvwxyz0123456789"
            },
            pygame.K_SPACE: " "
        }

    def handle_event(self, event):

        if event.type != pygame.KEYDOWN:
            return None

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
                return "menu"

        elif event.key in self.key_map:
            if len(self.name) < self.max_length:
                self.name += self.key_map[event.key] if not self.upper\
                    else self.key_map[event.key].upper()

        return None

    def _box_pos(self):
        return (495, 380)

    def _msg_pos(self):
        return (450, 270)

    def render(self):
        x , y = self._box_pos()

        self.screen.blit(self.image)

        name = self.name

        if len(self.name) < self.max_length:
            name = self.name + "_"

        text = self.name_font.render(
            name,
            True,
            self.color
        )

        self._draw_message(self.ui_result.game_result)

        self.screen.blit(text, (x, y))

    def _draw_message(self, result: GameEvent) -> None:
        x, y = self._msg_pos()

        text = self.msg_font.render(result.message, True, result.color)
        self.screen.blit(text, (x, y))

    def assigne_the_score(self, name: str, score: int) -> None:
        if not self.file.is_file():
            self.update_file({name: score})
            return

        try:
            with open(self.file, "r") as f:
                data = json.load(f)

                if type(data) is not dict:
                    self.update_file({name: score})
                    return

                isexist = data.get(name)

                if isexist is not None and isexist > score:
                    return

                data[name] = score
                self.update_file(data=data)

        except OSError as e:
            print(
                "Faild to save the score to the player: ", name,
                "\nBecause of :", e.strerror or e
            )
        except json.JSONDecodeError as e:
            self.update_file({name: score})

    def update_file(self, data: dict) -> None:
        try:
            with self.file.open("w") as f:
                json.dump(data, f)

        except OSError as e:
            print(
                "Faild to creat the score file",  #Update the error msg !!!!!!!!!
                "\nBecause of :", e.strerror or e
            )
        return
