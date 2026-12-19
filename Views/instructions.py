
from .View import View
import pygame


class Instructions(View):

    def __init__(self, screen) -> None:
        self.screen = screen
        self.background_color = "#020D1D"
        self.title_color = "#FACC15"
        self.text_color = "#B8DCE2"
        self.highlight_color = "#38BDF8"

        self.screen_w = screen.get_width()
        self.screen_h = screen.get_height()

        self.title_font = pygame.font.Font(None, 52)
        self.section_font = pygame.font.Font(None, 34)
        self.text_font = pygame.font.Font(None, 26)
        self.small_font = pygame.font.Font(None, 21)


        self.description = [
            "Pac-Man is a maze game where your goal is to collect",
            "pacgums scattered throughout the maze while avoiding",
            "ghosts. Explore the maze, collect points, and try to",
            "complete each level before the time runs out.",
        ]

        self.controls = [
            ("UP ARROW / W", "Move Pac-Man upward"),
            ("DOWN ARROW / S", "Move Pac-Man downward"),
            ("LEFT ARROW / D", "Move Pac-Man to the left"),
            ("RIGHT ARROW / A", "Move Pac-Man to the right"),
            ("ESC", "Return to the previous screen or Exit"),
        ]

        self.rules = [
            "Collect pacgums to increase your score.",
            "Collect all pacgums to complete the level.",
            "Avoid ghosts because touching them costs a life.",
            "Collect super pacgums to temporarily eat ghosts.",
            "You lose a life when a ghost catches you.",
            "Complete the level before the timer reaches zero.",
            "You lose the game when you run out of lives.",
        ]

        self.cheat_mode = [
            ("C + T", "Used to freeze Ghosts and the time"),
            ("C + P", "Used to Pass through the Ghosts"),
            ("C + S", "Used to Skip the current level")
        ]

    def render(self) -> None:
        self.screen.fill(self.background_color)

        center_x = self.screen_w // 2
        y = 25

        self._draw_centered(
            "INSTRUCTIONS",
            self.title_font,
            self.title_color,
            center_x, y
        )

        y += 65

        self._draw_centered(
            "GAME DESCRIPTION",
            self.section_font,
            self.highlight_color,
            center_x, y
        )

        y += 40

        for line in self.description:
            self._draw_centered(
                line, self.text_font, self.text_color,
                center_x, y
            )
            y += 25

        y += 15

        self._draw_centered(
            "CONTROLS",
            self.section_font,
            self.highlight_color,
            center_x, y
        )

        y += 40

        for key, action in self.controls:
            self._draw_control(key, action, center_x, y)
            y += 30

        y += 10

        self._draw_centered(
            "GAME RULES",
            self.section_font,
            self.highlight_color,
            center_x, y
        )

        y += 35

        for rule in self.rules:
            self._draw_centered(
                f"- {rule}",
                self.small_font,
                self.text_color,
                center_x, y
            )
            y += 23


    def _draw_centered(
        self, text: str, font, color: str,
        center_x: int, y: int
    ) -> None:
        surface = font.render(text, True, color)
        x = center_x - surface.get_width() // 2
        self.screen.blit(surface, (x, y))

    def _draw_control(
        self, key: str, action: str,
        center_x: int, y: int
    ) -> None:
        key_surface = self.text_font.render(
            key, True, self.title_color
        )
        action_surface = self.text_font.render(
            action, True, self.text_color
        )

        total_width = key_surface.get_width() + 30 + action_surface.get_width()
        x = center_x - total_width // 2

        self.screen.blit(key_surface, (x, y))
        self.screen.blit(
            action_surface,
            (x + key_surface.get_width() + 30, y)
        )

    def handle_event(self, event):
        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_ESCAPE:
                return "menu"
