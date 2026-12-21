import pygame
from typing import Any
from Views.View import View
from helpers.loder import Loader
from helpers.draw import draw_line
from characters.player import PacMan
from backend.maze_logic import MazeCore
from backend.events import GameEventType


class MazeUI(View):
    def __init__(
        self, screen: pygame.Surface, config: dict, window: Any
    ) -> None:

        self.screen = screen
        self.window = window
        self.game = MazeCore(config)

        self.assets_init()
        self._init_ui_config()
        self._sync_character_positions()

        self.font = pygame.font.Font(
            None, size=int(self.hud_h * 0.6)
        )

        self.events_directions = {
            pygame.K_RIGHT: "right",
            pygame.K_d: "right",
            pygame.K_LEFT: "left",
            pygame.K_a: "left",
            pygame.K_UP: "up",
            pygame.K_w: "up",
            pygame.K_DOWN: "down",
            pygame.K_s: "down"
        }
        self.game_result: Any = None

        self.cheat_codes = {
            "freeze": [pygame.K_c, pygame.K_t],
            "pass_through": [pygame.K_c, pygame.K_p],
            "skip_level": [pygame.K_c, pygame.K_s]
        }
        self._cheat_max_len = max(
            len(code) for code in self.cheat_codes.values()
        )
        self.cheat_buffer: list = []

    def assets_init(self) -> None:
        self.background = Loader.load_image(
            "assets/maze/game_background.png"
        )

        self.gum_image = Loader.load_image("assets/maze/gum.png")

        self.super_gum_image = Loader.load_image(
            "assets/maze/super_gum.png"
        )

        self.hurt_image = Loader.load_image("assets/maze/hurt.png")

    def _sync_character_positions(self) -> None:
        for character in self.game.characters:
            screen_x, screen_y = self.get_screen_position(
                character.x, character.y,
                character.image.get_width(),
                character.image.get_height()
            )
            character.sync_visual_position(screen_x, screen_y)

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
            "LIVES:", True, self.text_color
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

        y -= (self.hurt_image.get_height() * 0.34)
        x = (
                self.start_x + lives.get_width() -
                self.hurt_image.get_width() * 0.20
            )

        for _ in range(self.game.hearts):
            self.screen.blit(self.hurt_image, (x, y))
            x += self.hurt_image.get_width() * 0.3
            self.screen

    def _init_ui_config(self) -> None:

        self.wall_color: str = "#0690EC"
        self.text_color: str = "#B8DCE2"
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
        self._draw_game_states()

    def _draw_maze(self) -> None:

        for row in range(self.game.height):

            for col in range(self.game.width):

                cell = self.game.maze[row][col]

                x = self.start_x + col * self.cell_size
                y = self.start_y + row * self.cell_size

                self._draw_wall(cell, x, y)

    def _draw_wall(self, cell: int, x: int, y: int) -> None:

        if cell & self.game.NORTH:
            draw_line(
                self.screen, (x, y),
                (x + self.cell_size, y),
                self.wall_color
            )

        if cell & self.game.WEST:
            draw_line(
                self.screen, (x, y),
                (x, y + self.cell_size),
                self.wall_color
            )

        if cell & self.game.SOUTH:
            draw_line(
                self.screen, (x, y + self.cell_size),
                (x + self.cell_size, y + self.cell_size),
                self.wall_color
            )

        if cell & self.game.EAST:
            draw_line(
                self.screen, (x + self.cell_size, y),
                (x + self.cell_size, y + self.cell_size),
                self.wall_color
            )

    def _draw_characters(self) -> None:
        for character in self.game.characters:
            self.screen.blit(
                character.image,
                (int(character.visual_x), int(character.visual_y))
            )

    def _draw_pacgums(self) -> None:

        for x, y in self.game.gums_pos:
            self._draw_gum(x, y, self.gum_image)

        for x, y in self.game.super_gums_pos:
            self._draw_gum(x, y, self.super_gum_image)

    def _draw_gum(self, x: int, y: int, image: pygame.Surface) -> None:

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

    def handle_event(
        self, key: pygame.event.Event
    ) -> Any:

        if key.key == pygame.K_ESCAPE:
            self.game.pause_time()
            self.window.switch_view("pause")

        self._handle_cheat_code(key.key)

        direction = self.events_directions.get(key.key)

        if direction:
            self.game.pacman.set_direction(direction)

    def update(self, dt: float) -> Any:
        pacman_position = self.game.pacman.get_position()

        for char in self.game.characters:
            if isinstance(char, PacMan):
                char.update(dt)
            elif not self.game.frozen:
                char.update(
                    dt, pacman_position, self.game.maze,
                    self.get_screen_position, char.is_scared
                )

        """Update the following stats with the correct event type"""
        result = self.game.update_stats()

        if result:
            if result.event_type == GameEventType.HIT:
                self._sync_character_positions()

            elif result.event_type == GameEventType.EAT_GHOST:
                for ghost in self.game.eaten_ghosts:
                    screen_x, screen_y = self.get_screen_position(
                        ghost.x, ghost.y,
                        ghost.image.get_width(),
                        ghost.image.get_height()
                    )
                    ghost.sync_visual_position(screen_x, screen_y)

            elif result.event_type == GameEventType.GAME_OVER:
                self.game_result = result
                self.game.restart_game()
                self._init_ui_config()
                self._sync_character_positions()
                self.window.switch_view("name")

            elif result.event_type == GameEventType.NEXT_LEVEL:
                self._init_ui_config()
                self._sync_character_positions()

        self._player_movement()

    def _player_movement(self) -> None:
        pacman = self.game.pacman

        if pacman.moving:
            return

        if self.game._can_move(
            *pacman.get_next_position(pacman.next_direction)
        ):
            pacman.direction = pacman.next_direction

        dx, dy = pacman.set_of_directions[
            self.game.pacman.direction
        ]

        new_x = pacman.x + dx
        new_y = pacman.y + dy

        screen_x, screen_y = self.get_screen_position(
            new_x,
            new_y,
            pacman.image.get_width(),
            pacman.image.get_height()
        )

        self.game.player_move(
            new_x, new_y, screen_x, screen_y
        )

    def _skip_level(self) -> None:
        if self.game.level_index + 1 >= len(self.game.levels):
            return None
        result = self.game._load_next_level()

        if result.event_type == GameEventType.GAME_OVER:
            self.game_result = result

        self._init_ui_config()
        self._sync_character_positions()

    def _handle_cheat_code(self, key: int) -> None:
        self.cheat_buffer.append(key)
        self.cheat_buffer = self.cheat_buffer[-self._cheat_max_len:]

        for name, code in self.cheat_codes.items():
            if self.cheat_buffer[-len(code):] == code:
                if name == "freeze":
                    self.game.toggle_cheat_freeze()
                elif name == "pass_through":
                    self.game.toggle_pass_through()
                elif name == "skip_level":
                    self._skip_level()

                self.cheat_buffer = []
                break
