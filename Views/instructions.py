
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
        self.section_title_font = pygame.font.Font(None, 35)
        self.section_text_font = pygame.font.Font(None, 24)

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

        self.gap = 25
        self.left_half_w = (screen.get_width() // 2) - self.gap
        self.start_y = 70

    def render(self) -> None:
        self.draw_title()
        self.draw_left_side()

    def draw_title(self) -> None:
        title = self.title_font.render()

    def draw_left_side(self) -> None:
        pass

    def handle_event(self, event):
        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_ESCAPE:
                return "menu"
