import pygame
from .View import View
from typing import Any
from helpers.loder import Loader
from helpers.draw import Drawer


class Instructions(View):
    """Displays the game instructions, controls, rules, and cheat sheet."""

    def __init__(self, screen: pygame.Surface, window: Any) -> None:
        """
            Set up the instructions view.

            Args:
                screen: Surface used to draw the view.
                window: Window that manages view switching.
        """
        self.screen = screen
        self.window = window
        self.background_image = Loader.load_image(
            "assets/instructions/instruction_background.jpeg"
        )

        self.section_title_color = "#FACC15"
        self.section_text_color = "#B8DCE2"
        self.section_lable_color = "#269EFF"

        self.section_title_font = pygame.font.Font(None, 35)
        self.section_text_font = pygame.font.Font(None, 24)

        self.left_half_w = (screen.get_width() // 2)
        self.start_y = 70

        self._init_text()

    def draw_right_side(self) -> None:
        """Draw the controls and cheat sheet on the right side."""
        start_x = self.left_half_w + 30
        start_y = self.start_y + 10

        controle_text = self.section_title_font.render(
            "CONTROLE", True, self.section_title_color
        )

        self.screen.blit(controle_text, (start_x, start_y))

        start_y += 50

        for lable, text in self.controls:
            lable += " : "
            lable_surf = self.section_text_font.render(
                lable, True, self.section_lable_color
            )

            text_surf = self.section_text_font.render(
                text, True, self.section_text_color
            )

            self.screen.blit(lable_surf, (start_x, start_y))

            self.screen.blit(
                text_surf,
                (
                    start_x + lable_surf.get_width() + 10,
                    start_y
                )
            )

            start_y += 28

        start_y += 50
        controle_text = self.section_title_font.render(
            "CHEAT SHEET", True, self.section_title_color
        )
        self.screen.blit(controle_text, (start_x, start_y))

        start_y += 50
        for lable, text in self.cheat_mode:
            lable += " : "
            lable_surf = self.section_text_font.render(
                lable, True, self.section_lable_color
            )

            text_surf = self.section_text_font.render(
                text, True, self.section_text_color
            )

            self.screen.blit(lable_surf, (start_x, start_y))

            self.screen.blit(
                text_surf, (
                    start_x + lable_surf.get_width() + 10,
                    start_y
                )
            )

            start_y += 28

    def draw_left_side(self) -> None:
        """Draw the description and rules on the left side."""

        des_text = self.section_title_font.render(
            "DESCRIPTION", True, self.section_title_color
        )

        des_title_y = self.start_y + 10

        des_text_y = des_title_y + 50
        text_x = self.left_half_w * 0.15

        self.screen.blit(des_text, (text_x, des_title_y))

        for line in self.description:
            des_text = self.section_text_font.render(
                line, True, self.section_text_color
            )
            self.screen.blit(des_text, (text_x, des_text_y))
            des_text_y += 40

        rules_start_y = des_text_y + 20

        rules_titile = self.section_title_font.render(
                    "RULES", True, self.section_title_color
                )

        self.screen.blit(rules_titile, (text_x, rules_start_y))

        rules_text_x = text_x
        rules_text_y = rules_start_y + 50

        for line in self.rules:
            des_text = self.section_text_font.render(
                line, True, self.section_text_color
            )
            self.screen.blit(des_text, (rules_text_x, rules_text_y))
            rules_text_y += 40

    def _init_text(self) -> None:
        """Initialize the description, controls, rules, and cheat sheet text."""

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
            "-  Collect pacgums to increase your score.",
            "-  Collect all pacgums to complete the level.",
            "-  Avoid ghosts because touching them costs a life.",
            "-  Collect super pacgums to temporarily eat ghosts.",
            "-  You lose a life when a ghost catches you.",
            "-  Complete the level before the timer reaches zero.",
            "-  You lose the game when you run out of lives.",
        ]

        self.cheat_mode = [
            ("C + T", "Used to freeze Ghosts and the time"),
            ("C + P", "Used to Pass through the Ghosts"),
            ("C + N", "Used to Skip the current level")
        ]

    def render(self) -> None:
        """Draw the background, divider, and instruction sections."""

        self.screen.blit(self.background_image)
        self._draw_spliter()
        self.draw_left_side()
        self.draw_right_side()

    def _draw_spliter(self) -> None:
        """Draw the vertical divider between the instruction sections."""

        x1, y1 = self.screen.get_width() // 2, self.start_y
        x2, y2 = x1, self.screen.get_height() - self.start_y

        Drawer.draw_line(
            self.screen, (x1, y1), (x2, y2), '#269EFF'
        )

        Drawer.draw_line(
            self.screen, (x1+1, y1),
            (x2+1, y2), '#5882A6'
        )

        Drawer.draw_line(
            self.screen, (x1-1, y1),
            (y1, y2), '#5882A6'
        )

    def handle_event(self, event: pygame.event.Event) -> Any:
        """
            Handle keyboard input for the instructions view.

            Args:
                event: Pygame event to process.

            Returns:
                Any: The result of handling the event, if applicable.
        """
        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_ESCAPE:
                self.window.switch_view("menu")
