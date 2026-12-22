import pygame
from typing import Any
from Views.View import View
from helpers.loder import Loader
from helpers.draw import Drawer
from characters.player import PacMan
from backend.maze_logic import MazeCore
from backend.events import GameEventType


class MazeUI(View):
    """Displays the maze and manages its game view."""
    def __init__(
        self, screen: pygame.Surface, config: dict, window: Any
    ) -> None:
        """
            Set up the maze view and initialize the game.

            Args:
                screen: Surface used to draw the game.
                config: Configuration used to create the game.
                window: Window that manages view switching.
        """

        self.screen = screen
        self.window = window
        self.game = MazeCore(config)

        self.assets_init()
        self._init_ui_config()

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

        self.cheat_keys = {
            pygame.K_c: "c",
            pygame.K_t: "t",
            pygame.K_p: "p",
            pygame.K_n: "n",
        }

        self.game_result: Any = None

    def assets_init(self) -> None:
        """Load the images used by the maze view."""

        self.background = Loader.load_image(
            "assets/maze/game_background.png"
        )

        self.gum_image = Loader.load_image("assets/maze/gum.png")

        self.super_gum_image = Loader.load_image(
            "assets/maze/super_gum.png"
        )

        self.hurt_image = Loader.load_image("assets/maze/hurt.png")

    def _sync_character_positions(self) -> None:
        """Update character visual positions to match their game positions."""

        for character in self.game.characters:
            screen_x, screen_y = self.get_screen_position(
                character.x, character.y,
                character.image.get_width(),
                character.image.get_height()
            )
            character.sync_visual_position(screen_x, screen_y)

    def get_state_texts(self) -> list[pygame.Surface]:
        """
            Create surfaces for the score, level, and remaining time.

            Returns:
                list[pygame.Surface]: Text surfaces for the current game state.
        """
        score_text = str(self.game.score)

        if len(score_text) >= 9:
            score_text = "+999999999"

        score = self.font.render(
            f"SCORE: {score_text}", True, self.text_color
        )

        level = self.font.render(
            f"LEVEL: {self.game.level}", True, self.text_color
        )

        time_str = str(self.game.get_remaining_time())

        if len(time_str) >= 9:
            time_str = "+999999999"

        time = self.font.render(
            f"TIME: {time_str}", True, self.text_color
        )

        return [score, level, time]

    def _draw_game_states(self) -> None:
        """Draw the score, level, time, lives, and cheat status."""

        texts = self.get_state_texts()

        available_width = self.game.width * self.cell_size
        total_text_width = sum(text.get_width() for text in texts)

        gap = (available_width - total_text_width) // (len(texts) - 1)

        x = self.start_x
        y = self.start_y - self.hud_h * 0.70

        for text in texts:
            self.screen.blit(text, (x, y))
            x += text.get_width() + gap

        lives = self.font.render(
            "LIVES:", True, self.text_color
        )
        y = self.start_y + (self.game.height * self.cell_size) + 20
        self.screen.blit(lives, (self.start_x, y))

        y -= (self.hurt_image.get_height() * 0.34)
        x = self.start_x + (lives.get_width() * 0.80)

        for _ in range(self.game.hearts):
            self.screen.blit(self.hurt_image, (x, y))
            x += self.hurt_image.get_width() * 0.3

        self._draw_cheat_state()

    def _draw_cheat_state(self) -> None:
        """Draw the active cheat mode status, if any."""

        text = ""
        if self.game.is_passable:
            text += "GHOSTES PASSABLE"
        if self.game.is_freezed:
            if text:
                text += " | "
            text += "TIME IS FREEZED"

        if text:
            text = "CHEAT MODE: " + text
            text_surf = self.font.render(text, True, self.text_color)
            x = (self.screen.get_width() // 2) - (text_surf.get_width() // 2)
            y = self.start_y + (self.game.height * self.cell_size) + 20

            self.screen.blit(text_surf, (x, y))

    def _init_ui_config(self) -> None:
        """Set the maze layout and HUD display settings."""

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

        self._sync_character_positions()

    def render(self) -> None:
        """Draw the background, maze, items, characters, and game status."""

        self.screen.blit(self.background, (0, 0))

        self._draw_maze()
        self._draw_pacgums()
        self._draw_characters()
        self._draw_game_states()

    def _draw_maze(self) -> None:
        """Draw the maze walls."""

        for row in range(self.game.height):

            for col in range(self.game.width):

                cell = self.game.maze[row][col]

                x = self.start_x + col * self.cell_size
                y = self.start_y + row * self.cell_size

                self._draw_wall(cell, x, y)

    def _draw_wall(
        self, cell: int, x: int, y: int
    ) -> None:
        """
            Draw the walls marked in a maze cell.

            Args:
                cell: Maze cell wall data.
                x: Cell's horizontal screen position.
                y: Cell's vertical screen position.
        """

        if cell & self.game.NORTH:
            Drawer.draw_line(
                self.screen, (x, y),
                (x + self.cell_size, y),
                self.wall_color
            )

        if cell & self.game.WEST:
            Drawer.draw_line(
                self.screen, (x, y),
                (x, y + self.cell_size),
                self.wall_color
            )

        if cell & self.game.SOUTH:
            Drawer.draw_line(
                self.screen, (x, y + self.cell_size),
                (x + self.cell_size, y + self.cell_size),
                self.wall_color
            )

        if cell & self.game.EAST:
            Drawer.draw_line(
                self.screen, (x + self.cell_size, y),
                (x + self.cell_size, y + self.cell_size),
                self.wall_color
            )

    def _draw_characters(self) -> None:
        """Draw the game characters."""

        for character in self.game.characters:
            self.screen.blit(
                character.image,
                (int(character.visual_x), int(character.visual_y))
            )

    def _draw_pacgums(self) -> None:
        """Draw regular and super pacgums."""

        for x, y in self.game.gums_pos:
            self._draw_gum(x, y, self.gum_image)

        for x, y in self.game.super_gums_pos:
            self._draw_gum(x, y, self.super_gum_image)

    def _draw_gum(
        self, x: int, y: int, image: pygame.Surface
    ) -> None:
        """
            Draw a gum image centered in its maze cell.

            Args:
                x: Gum's horizontal maze position.
                y: Gum's vertical maze position.
                image: Gum image to draw.
        """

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
        """
            Convert a maze position to a centered screen position.

            Args:
                x: Horizontal maze position.
                y: Vertical maze position.
                image_w: Image width in pixels.
                image_h: Image height in pixels.

            Returns:
                tuple[int, int]: Image's screen coordinates.
        """

        screen_x = self.start_x + x * self.cell_size
        screen_y = self.start_y + y * self.cell_size

        screen_x += (self.cell_size - image_w) // 2
        screen_y += (self.cell_size - image_h) // 2

        return screen_x, screen_y

    def handle_event(
        self, key: pygame.event.Event
    ) -> Any:
        """
            Handle keyboard input for pausing, cheats, and movement.

            Args:
                key: Keyboard event to process.

            Returns:
                Any: The result of handling the event, if applicable.
        """

        if key.key == pygame.K_ESCAPE:
            self.game.pause_time()
            self.window.switch_view("pause")

        self.game._cheat(
            self.cheat_keys.get(key.key, ""), self._init_ui_config
        )

        direction = self.events_directions.get(key.key)

        if direction:
            self.game.pacman.set_direction(direction)

    def update(
        self, dt: float
    ) -> Any:
        """
            Update characters and game state for a frame.

            Args:
                dt: Time elapsed since the previous update.

            Returns:
                Any: The result of the game state update, if applicable.
        """
        pacman_position = self.game.pacman.get_position()

        for char in self.game.characters:
            if isinstance(char, PacMan):
                char.update(dt)
            elif not self.game.is_freezed:
                char.update(
                    dt, pacman_position, self.game.maze,
                    self.get_screen_position, char.is_scared
                )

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
                self.window.switch_view("name")

            elif result.event_type == GameEventType.NEXT_LEVEL:
                self._init_ui_config()

        self._player_movement()

    def _player_movement(self) -> None:
        """Move Pac-Man when it is ready to enter the next maze cell."""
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
