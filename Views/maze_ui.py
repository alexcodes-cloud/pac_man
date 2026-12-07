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

        """Game states Waiting for Yassine to handle it proprly !"""
        self._init_ui_config()
        self.font = pygame.font.Font(
            None, size=int(self.hud_h * 0.6)
        )

        self.gum_image = pygame.image.load("assets/gum.png")
        self.super_gum_image = pygame.image.load(
            "assets/super_gum.png"
        )
        self.hurt_image = pygame.image.load("assets/hurt.png")

    def _draw_game_states(self) -> None:
        score = self.font.render(
            f"SCORE: {self.game.score}", True, self.text_color
        )
        level = self.font.render(
            f"LEVEL: {self.game.level}", True, self.text_color
        )
        time = self.font.render(
            f"TIME: {self.game.get_remaining_time()}", True, self.text_color
        )
        lives = self.font.render(
            f"LIVES:", True, self.text_color
        )

        texts = [score, level, time]

        available_width = self.game.width * self.cell_size
        total_text_width = sum(text.get_width() for text in texts)

        number_of_gaps = len(texts) - 1
        gap = max(0, (available_width - total_text_width) // number_of_gaps)

        x = self.start_x
        y = self.start_y - self.hud_h * 0.70

        for text in texts:
            self.screen.blit(text, (x, y))
            x += text.get_width() + gap

        y = self.start_y + (self.game.height * self.cell_size) + 20
        self.screen.blit(lives, (self.start_x, y))

        y -=  (self.hurt_image.get_height() * 0.34)
        x = self.start_x + lives.get_width() - self.hurt_image.get_width() * 0.20

        for _ in range(self.game.hearts):
            self.screen.blit(self.hurt_image, (x, y))
            x += self.hurt_image.get_width() * 0.3
            self.screen

    def _init_ui_config(self):

        self.wall_color = "#0690EC"
        self.text_color = "#B8DCE2"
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

    def render(self, dt: float = 0) -> None:
        self.screen.blit(self.background, (0, 0))
        self._update_render_positions(dt)   # <-- new
        self._draw_maze()
        self._draw_pacgums()
        self._draw_characters()
        self._draw_game_states()

    def _update_render_positions(self, dt: float) -> None:
        """Advance every character's render position toward its logical cell."""
        for character in self.game.characters:
            character.update_render(dt)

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
            # render_x/y are floats — get_screen_position handles that now
            x, y = self.get_screen_position(
                character.render_x,
                character.render_y,
                character.image.get_width(),
                character.image.get_height(),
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
        x: float,
        y: float,
        image_w: int,
        image_h: int,
    ) -> tuple[int, int]:
        screen_x = self.start_x + x * self.cell_size + (self.cell_size - image_w) / 2
        screen_y = self.start_y + y * self.cell_size + (self.cell_size - image_h) / 2
        return int(screen_x), int(screen_y)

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
            self.game.pause_time()
            return "menu"

        if self.game.is_won():
            return "exit"
