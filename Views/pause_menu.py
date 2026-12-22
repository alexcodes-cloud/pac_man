from .View import View
import pygame
from helpers.loder import Loader
from typing import Any
from helpers.draw import Drawer


class PauseMenu(View):
    """Displays pause options and handles pause menu input."""

    def __init__(
        self, screen: pygame.Surface, window: Any
    ) -> None:
        """
            Set up the pause menu buttons and display settings.

            Args:
                screen: Surface used to draw the pause menu.
                window: Window that manages view switching.
        """
        self.background = Loader.load_image(
            image_path="assets/pause_menu/pause_menu_background.png"
        )
        self.window = window
        self.screen = screen

        self.width = screen.get_width()
        self.height = screen.get_height()

        self.buttons = ["RESUME GAME", "MAIN MENU", "EXIT"]

        self.button_width = 250
        self.button_height = 75
        self.gap = 20

        self.total_height = (
            len(self.buttons) * self.button_height
            + (len(self.buttons)) * self.gap
        )

        self.start_y = (self.height - self.total_height) // 2
        self.center_x = (self.width // 2) - (self.button_width // 2)

        self.selected = 0

        self.font = pygame.font.Font(None, 40)

        self.background_color = "#101F40"
        self.selected_color = "#3569CD"
        self.text_color = "white"

    def render(self) -> None:
        """Draw the pause menu background and buttons."""

        self.screen.blit(self.background)
        self.draw_buttons()

    def draw_buttons(self) -> None:
        """Draw the pause menu buttons and highlight the selected option."""

        for index, button in enumerate(self.buttons):
            x = self.center_x
            y = self.start_y + index * (self.button_height + self.gap)

            color = (
                self.selected_color
                if self.selected == index
                else self.background_color
            )

            Drawer.draw_rect(
                self.screen, x, y,
                self.button_width, self.button_height, color
            )

            text = self.font.render(button, True, self.text_color)

            x += (self.button_width - text.get_width()) // 2
            y += (self.button_height - text.get_height()) // 2

            self.screen.blit(text, (x, y))

    def handle_event(self, event: pygame.event.Event) -> None:
        """
            Handle menu navigation and pause menu selections.

            Args:
                event: Keyboard event to process.
        """

        if event.key in (pygame.K_w, pygame.K_UP):
            self.selected = (self.selected - 1) % len(self.buttons)
        elif event.key in (pygame.K_s, pygame.K_DOWN):
            self.selected = (self.selected + 1) % len(self.buttons)

        elif event.key == pygame.K_ESCAPE:
            self.window.switch_view(
                "maze"
            )

        elif event.key == pygame.K_RETURN:
            if self.selected == 0:
                self.window.switch_view("maze")
                self.window.view.game.resume_time()

            elif self.selected == 1:
                self.window.switch_view("maze")
                self.window.view.game.restart_game()
                self.window.view._init_ui_config()
                self.window.view._sync_character_positions()
                self.window.switch_view("menu")

            elif self.selected == 2:
                self.window.switch_view("exit")

            self.selected = 0
