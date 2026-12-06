import pygame
from Views.View import View
from helpers.draw import draw_line
from mazegenerator import MazeGenerator
from characters.player import PacMan
from characters.ghosts import Ghosts
import random


class MazeUI(View):

    def __init__(
            self, screen: pygame.Surface, config: dict
    ) -> None:
        self.screen = screen
        self.background = pygame.image.load("assets/test1_background.jpeg")
        self._init_maze_config(config)

        self.characters = []
        self.__init_characters()
        self.maze = MazeGenerator(
            (self.width, self.height),
            seed=self.seed
        )
        self._init_pacgums()
        self.score = 1337 # Waiting mr yassin to generate it :)
        self.time = 42 # mr yassin :)

        self.WEST = 0b1000
        self.SOUTH = 0b0100
        self.EAST = 0b0010
        self.NORTH = 0b0001

    def render(self) -> None:
        """Render Game Logic"""
        self.screen.blit(self.background, (0,0))
        self._draw_maze()
        self._draw_characters()
        self._draw_game_states()

    def _draw_characters(self):

        for ch in self.characters:
            x, y = self.get_screen_position(
                ch.x,
                ch.y,
                ch.image.get_width(),
                ch.image.get_height()
            )
            self.screen.blit(ch.image, (x, y))

    def player_move(self, new_x: int, new_y: int) -> None:
        old_x, old_y = self.pacman.x, self.pacman.y

        # Check maze boundaries
        if not (0 <= new_x < self.width and 0 <= new_y < self.height):
            return

        current_cell = self.maze.maze[old_y][old_x]

        if new_x > old_x:
            wall = self.EAST
        elif new_x < old_x:
            wall = self.WEST
        elif new_y > old_y:
            wall = self.SOUTH
        elif new_y < old_y:
            wall = self.NORTH

        if not current_cell & wall:
            self.pacman.move(new_x, new_y)
            self.__eat_gums()

    def handle_event(self, key: pygame.event.Event) -> None:
        """Handle the View Events ."""

        if key.key == pygame.K_UP or key.key == pygame.K_w:
            self.player_move(self.pacman.x, self.pacman.y - 1)

        elif key.key == pygame.K_RIGHT or key.key == pygame.K_d:
            self.player_move(self.pacman.x + 1, self.pacman.y)

        elif key.key == pygame.K_LEFT or key.key == pygame.K_a:
            self.player_move(self.pacman.x - 1, self.pacman.y)

        elif key.key == pygame.K_DOWN or key.key == pygame.K_s:
            self.player_move(self.pacman.x, self.pacman.y + 1)

        elif key.key == pygame.K_ESCAPE:
            return "menu"

    def _draw_maze(self) -> None:
        """
            Draw maze structure and its component .
        """
        x = self.start_x
        y = self.start_y

        for row in range(self.height):
            x = self.start_x
            for col in range(self.width):
                cell = self.maze.maze[row][col]
                pos = (col, row)

                self._draw_wall(cell, x, y)

                if pos in self.gums_pos or pos in self.super_gums_pos:
                    self._draw_pacgums(col, row)

                x += self.cell_size

            y += self.cell_size

    def _draw_wall(
        self, cell: int,
        x: int, y: int
    ) -> None:
        """Draw Wall"""

        if cell & self.NORTH:
            draw_line(self.screen, x, y, x + self.cell_size, y, self.wall_color)
        if cell & self.WEST:
            draw_line(self.screen, x, y, x, y + self.cell_size, self.wall_color)
        if cell & self.SOUTH:
            draw_line(
                self.screen, x, y + self.cell_size, x + self.cell_size,
                y + self.cell_size, self.wall_color
            )
        if cell & self.EAST:
            draw_line(
                self.screen, x + self.cell_size, y, x + self.cell_size,
                y + self.cell_size, self.wall_color
            )

    def get_screen_position(
            self, x: int, y: int, image_w: int, image_h: int
    ) -> tuple[int, int]:
        screen_x = self.start_x + x * self.cell_size
        screen_y = self.start_y + y * self.cell_size

        screen_x += (self.cell_size - image_w) // 2
        screen_y += (self.cell_size - image_h) // 2

        return screen_x, screen_y

    def __init_characters(self) -> None:
        self.pacman = PacMan(
            x=0, y=0
        )

        if self.width % 2 == 0:
            x = (self.width // 2) - 1
        else:
            x = self.width // 2

        y = self.height // 2

        self.pacman.x = x
        self.pacman.y = y
        self.characters.append(self.pacman)
        self.__init_ghosts()

    def __init_ghosts(self) -> None:
        self.Pinky = Ghosts(x=0, y=0, image="characters/images/ghosts/pinky.png")
        self.Blinky = Ghosts(x=self.width - 1, y=0, image="characters/images/ghosts/blinky.png")
        self.Inky = Ghosts(x=0, y=self.height - 1, image="characters/images/ghosts/inky.png")
        self.Clyde = Ghosts(x=self.width - 1, y=self.height - 1, image="characters/images/ghosts/clyde.png")

        self.characters.extend([self.Pinky, self.Blinky, self.Inky, self.Clyde])

    def _init_maze_config(self, config: dict) -> None:
        self.config = config
        self.level = config.get("levels").pop(0)
        self.level_name = self.level.get('level')
        self.height = self.level.get('width')
        self.width = self.level.get('height')
        self.seed = self.level.get('seed')
        self.pacgums_count = min(
            self.level.get('pacgums'), self.width * self.height
        )
        self.time = self.level.get('time_limit')
        self.wall_color = "#0690EC"

        self.hud_h = 60
        self.cell_size = min(
            self.screen.get_width() // self.width,
            (self.screen.get_height() - self.hud_h * 2) // self.height
        )
        self.start_x = (
            self.screen.get_width() - self.width * self.cell_size
        ) // 2
        self.start_y = self.hud_h

    def _init_pacgums(self):
        self.gum_image = pygame.image.load("assets/gum.png")
        self.super_gum_image = pygame.image.load("assets/super_gum.png")
        self.super_gums_pos = set()
        self.gums_pos = set()

        self.reserved = set()

        for row in range(self.height):
            for col in range(self.width):
                cell = self.maze.maze[row][col]
                if cell == 0b1111:
                    self.reserved.add((col, row))

        for ch in self.characters:
            self.reserved.add(ch.get_position)
            if type(ch) is not PacMan:
                self.super_gums_pos.add(ch.get_position)

        if self.pacgums_count == -1:
            """full maze"""
            self.pacgums_pos = {
                (x, y)
                for y in range(self.height)
                for x in range(self.width)
                if (x, y) not in self.reserved
            }

        else:
            available_cells = [
                (x, y)
                for y in range(self.height)
                for x in range(self.width)
                if (x, y) not in self.reserved
            ]

            self.gums_pos = set(
                random.sample(available_cells, self.pacgums_count)
            )

        self.gums_total = len(self.gums_pos) + len(self.super_gums_pos)

    def _draw_pacgums(self, x: int, y: int) -> None:
        if (x, y) in self.super_gums_pos:
            image = self.super_gum_image
        else:
            image = self.gum_image

        image_w = image.get_width()
        image_h = image.get_height()

        screen_x, screen_y = self.get_screen_position(
            x, y, image_w, image_h
        )

        self.screen.blit(
            image, (screen_x, screen_y)
        )

    def __eat_gums(self) -> None:
        player_position = self.pacman.get_position()

        if player_position in self.gums_pos:
            self.gums_pos.discard(player_position)
            self.pacman.eat += 1
        elif player_position in self.super_gums_pos:
            self.super_gums_pos.discard(player_position)
            self.pacman.eat += 1

        if (self.gums_total == self.pacman.eat):
            print("You won Congratulations!")
            exit(1)
            
        print("New record:", self.pacman.eat)
