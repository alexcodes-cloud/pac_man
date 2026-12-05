import pygame
from Views.interface import View
from helpers.draw import draw_line
from mazegenerator import MazeGenerator
from characters.player import PacMan
from characters.ghosts import Ghosts

class MazeUI(View):

    def __init__(
            self, screen: pygame.Surface, config: dict
    ) -> None:
        self.screen = screen
        self.background = pygame.image.load("assets/game_play_background.jpeg")

        self._init_maze_config(config)
        self.__init_characters()
        self.__init_ghosts()

        self.maze = MazeGenerator(
            (self.width, self.height),
            seed=self.seed
        )

        self.NORTH = 0b0001
        self.SOUTH = 0b0100
        self.WEST = 0b1000
        self.EAST = 0b0010

    def render(self) -> None:
        """Render Game Logic"""
        self.screen.blit(self.background, (0,0))
        self._draw_maze()
        self._draw_characters()

    def _draw_characters(self):
        x, y = self.get_screen_position(
            self.pacman.x,
            self.pacman.y,
            self.pacman.image.get_width(),
            self.pacman.image.get_height()
        )
        self.screen.blit(self.pacman.image, (x, y))
        
        x, y = self.get_screen_position(
            self.Pinky.x,
            self.Pinky.y,
            self.Pinky.image.get_width(),
            self.Pinky.image.get_height()
        )
        self.screen.blit(self.Pinky.image, (x, y))

        x, y = self.get_screen_position(
            self.Blinky.x,
            self.Blinky.y,
            self.Blinky.image.get_width(),
            self.Blinky.image.get_height()
        )
        self.screen.blit(self.Blinky.image, (x, y))

        x, y = self.get_screen_position(
            self.Inky.x,
            self.Inky.y,
            self.Inky.image.get_width(),
            self.Inky.image.get_height()
        )
        self.screen.blit(self.Inky.image, (x, y))

        x, y = self.get_screen_position(
            self.Clyde.x,
            self.Clyde.y,
            self.Clyde.image.get_width(),
            self.Clyde.image.get_height()
        )
        self.screen.blit(self.Clyde.image, (x, y))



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

                self._draw_wall(cell, x, y)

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

    def __init_ghosts(self) -> None:
        self.Pinky = Ghosts(x=0, y=0, image="characters/images/ghosts/pinky.png")
        self.Blinky = Ghosts(x=self.width - 1, y=0, image="characters/images/ghosts/blinky.png")
        self.Inky = Ghosts(x=0, y=self.height - 1, image="characters/images/ghosts/inky.png")
        self.Clyde = Ghosts(x=self.width - 1, y=self.height - 1, image="characters/images/ghosts/clyde.png")


    def _init_maze_config(self, config: dict) -> None:
        self.config = config
        self.level = config.get("levels").pop(0)
        self.level_name = self.level.get('level')
        self.height = self.level.get('width')
        self.width = self.level.get('height')
        self.seed = self.level.get('seed')
        self.pacgums = self.level.get('pacgums')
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
