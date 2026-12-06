
import pygame

from Views.View import View
from helpers.draw import draw_line
from backend.maze import MazeCore


class MazeUI(View):

    def __init__(
        self,
        screen: pygame.Surface,
        config: dict
    ) -> None:

        self.screen = screen

        self.background = pygame.image.load(
            "assets/game_background.png"
        )

        self.game = MazeCore(config)

        self._init_ui_config()

        self.gum_image = pygame.image.load("assets/gum.png")
        self.super_gum_image = pygame.image.load(
            "assets/super_gum.png"
        )

    def _init_ui_config(self):

        self.wall_color = "#0690EC"
        self.hud_h = 60

        self.cell_size = min(
            self.screen.get_width() // self.game.width,
            (self.screen.get_height() - self.hud_h * 2)
            // self.game.height
        )

        self.start_x = (
            self.screen.get_width()
            - self.game.width * self.cell_size
        ) // 2

        self.start_y = self.hud_h

    def render(self) -> None:

        self.screen.blit(self.background, (0, 0))

        self._draw_maze()
        self._draw_pacgums()
        self._draw_characters()

    def _draw_maze(self):

        for row in range(self.game.height):

            for col in range(self.game.width):

                cell = self.game.maze[row][col]

                x = self.start_x + col * self.cell_size
                y = self.start_y + row * self.cell_size

                self._draw_wall(cell, x, y)

    def _draw_wall(self, cell: int, x: int, y: int):

        if cell & self.game.NORTH:
            draw_line(
                self.screen, x, y,
                x + self.cell_size, y,
                self.wall_color
            )

        if cell & self.game.WEST:
            draw_line(
                self.screen, x, y,
                x, y + self.cell_size,
                self.wall_color
            )

        if cell & self.game.SOUTH:
            draw_line(
                self.screen, x, y + self.cell_size,
                x + self.cell_size, y + self.cell_size,
                self.wall_color
            )

        if cell & self.game.EAST:
            draw_line(
                self.screen, x + self.cell_size, y,
                x + self.cell_size, y + self.cell_size,
                self.wall_color
            )

    def _draw_characters(self):

        for character in self.game.characters:

            x, y = self.get_screen_position(
                character.x,
                character.y,
                character.image.get_width(),
                character.image.get_height()
            )

            self.screen.blit(character.image, (x, y))

    def _draw_pacgums(self):

        for x, y in self.game.gums_pos:
            self._draw_gum(x, y, self.gum_image)

        for x, y in self.game.super_gums_pos:
            self._draw_gum(x, y, self.super_gum_image)

    def _draw_gum(self, x, y, image):

        screen_x, screen_y = self.get_screen_position(
            x, y,
            image.get_width(),
            image.get_height()
        )

        self.screen.blit(image, (screen_x, screen_y))

    def get_screen_position(
        self,
        x: int,
        y: int,
        image_w: int,
        image_h: int
    ) -> tuple[int, int]:

        screen_x = self.start_x + x * self.cell_size
        screen_y = self.start_y + y * self.cell_size

        screen_x += (self.cell_size - image_w) // 2
        screen_y += (self.cell_size - image_h) // 2

        return screen_x, screen_y

    def handle_event(self, key: pygame.event.Event):

        pacman = self.game.pacman

        if key.key in (pygame.K_UP, pygame.K_w):
            self.game.player_move(pacman.x, pacman.y - 1)

        elif key.key in (pygame.K_RIGHT, pygame.K_d):
            self.game.player_move(pacman.x + 1, pacman.y)

        elif key.key in (pygame.K_LEFT, pygame.K_a):
            self.game.player_move(pacman.x - 1, pacman.y)

        elif key.key in (pygame.K_DOWN, pygame.K_s):
            self.game.player_move(pacman.x, pacman.y + 1)

        elif key.key == pygame.K_ESCAPE:
            return "menu"

        if self.game.is_won():
            return "won"
