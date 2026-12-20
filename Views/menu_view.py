import pygame
from helpers.draw import draw_rect
from Views.View import View
from helpers.loder import Loader
from typing import Any


class Menu(View):
    def __init__(self, screen: pygame.Surface) -> None:

        self.screen = screen

        self.width = screen.get_width()
        self.height = screen.get_height()

        self.background = Loader.load_image(
            "./assets/menu/backgound_Menu.jpeg"
        )

        self.font = pygame.font.Font(None, 40)

        self.buttons = ["PLAY", "LEADERBOARD", "INSTRUCTIONS", "EXIT"]

        self.button_width = 250
        self.button_height = 60
        self.gap = 20
        self.selected = 0

        self.total_height = (
            len(self.buttons) * self.button_height
            + (len(self.buttons) - 1) * self.gap
        )

        self.start_y = (self.height - self.total_height) // 2
        self.center_x = self.width // 2

        self.background_color = "#101F40"
        self.selected_color = "#3569CD"
        self.text_color = (255, 255, 255)

    def render(self) -> None:
        self.draw()

    def draw_button(
            self, text: str, x: int, y: int, index: int
    ) -> None:
        fill_color = (
            self.selected_color if self.selected == index
            else self.background_color
        )

        draw_rect(
            self.screen,
            x, y,
            self.button_width, self.button_height,
            fill_color,
        )

        text_surface = self.font.render(text, True, self.text_color)
        text_rect = text_surface.get_rect(
            center=(x + self.button_width // 2, y + self.button_height // 2)
        )
        self.screen.blit(text_surface, text_rect)

    def draw(self) -> None:
        self.screen.blit(self.background, (0, 0))

        for index, text in enumerate(self.buttons):
            button_y = self.start_y + index * (self.button_height + self.gap)
            self.draw_button(
                text,
                self.center_x - self.button_width // 2,
                button_y,
                index
            )

    def handle_event(self, event: pygame.event.Event) -> Any:
        if event.key in (pygame.K_w, pygame.K_UP):
            self.selected = (self.selected - 1) % len(self.buttons)

        elif event.key in (pygame.K_s, pygame.K_DOWN):
            self.selected = (self.selected + 1) % len(self.buttons)

        elif event.key == pygame.K_RETURN:
            if self.selected == 0:
                return "maze"
            elif self.selected == 1:
                return "leaderboard"
            elif self.selected == 2:
                return "instructions"
            elif self.selected == 3:
                return "exit"

        elif event.key == pygame.K_ESCAPE:
            return "exit"
