import pygame
from typing import Any
from Views.View import View
from helpers.loder import Loader
from helpers.draw import Drawer


class Menu(View):
    """Displays the main menu and handles menu selection."""

    def __init__(
        self, screen: pygame.Surface, window: Any
    ) -> None:
        """
            Set up the menu buttons and display settings.

            Args:
                screen: Surface used to draw the menu.
                window: Window that manages view switching.
        """
        self.screen = screen
        self.window = window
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
        """Draw the menu."""

        self.draw()

    def draw_button(
            self, text: str, x: int, y: int, index: int
    ) -> None:
        """
            Draw a menu button and its label.

            Args:
                text: Label displayed on the button.
                x: Button's horizontal position.
                y: Button's vertical position.
                index: Button index used to determine selection styling.
        """

        fill_color = (
            self.selected_color if self.selected == index
            else self.background_color
        )

        Drawer.draw_rect(
            self.screen,
            x, y,
            self.button_width, self.button_height,
            fill_color,
        )

        text_surface = self.font.render(text, True, self.text_color)

        x += (self.button_width - text_surface.get_width()) // 2
        y += (self.button_height - text_surface.get_height()) // 2

        self.screen.blit(text_surface, (x, y))

    def draw(self) -> None:
        """Draw the background and all menu buttons."""

        self.screen.blit(self.background, (0, 0))

        for index, text in enumerate(self.buttons):
            button_y = self.start_y + index * (self.button_height + self.gap)
            self.draw_button(
                text,
                self.center_x - self.button_width // 2,
                button_y,
                index
            )

    def handle_event(
        self, event: pygame.event.Event
    ) -> None:
        """
            Handle menu navigation and button selection.

            Args:
                event: Keyboard event to process.
        """

        if event.key in (pygame.K_w, pygame.K_UP):
            self.selected = (self.selected - 1) % len(self.buttons)
        elif event.key in (pygame.K_s, pygame.K_DOWN):
            self.selected = (self.selected + 1) % len(self.buttons)

        elif event.key == pygame.K_RETURN:
            if self.selected == 0:
                self.window.switch_view("maze")
            elif self.selected == 1:
                self.window.switch_view("leaderboard")
            elif self.selected == 2:
                self.window.switch_view("instructions")
            elif self.selected == 3:
                self.window.switch_view("exit")

        elif event.key == pygame.K_ESCAPE:
            self.window.switch_view("exit")
