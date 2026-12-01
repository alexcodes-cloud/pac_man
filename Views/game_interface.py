import pygame
from Views.interface import View
from helpers.draw import draw_line
from mazegenerator import MazeGenerator


class MazeUI(View):
    def __init__(
            self, screen: pygame.Surface, config: dict
    ) -> None:
        self.screen = screen
        self.config = config
        self.level = config.get("levels").pop(0)

        """Init the maze config base on the current lvl"""
        self.level_name = self.level.get('level')
        self.height = self.level.get('width')
        self.width = self.level.get('height')
        self.seed = self.level.get('seed')
        self.pacgums = self.level.get('pacgums')
        self.time = self.level.get('time_limit')

        """Generate the fk maze ."""
        self.generator = MazeGenerator(
            (self.width, self.height),
            seed=self.seed
        )

        self.hud_h = 60

        """Directions"""
        self.NORTH = 0b0001
        self.SOUTH = 0b0100
        self.WEST = 0b1000
        self.EAST = 0b0010

    def render(self) -> None:
        """Render Game Logic"""
        self._draw_maze("#DBDBDB")

    def event(self, key) -> None:
        """Handle the View Events ."""
        pass

    def _draw_maze(self, color: str) -> None:
        """
            Draw maze structure and its component .
        """

        maze = self.generator.maze
        start_y = self.hud_h
        cell_size = min(
            self.screen.width // self.width,
            (self.screen.height - (start_y * 2)) // self.height
        )

        start_x = (self.screen.width - (self.width * cell_size)) // 2
        y = start_y

        for row in range(self.height):
            x = start_x

            for col in range(self.width):
                cell = maze[row][col]

                self._draw_wall(cell, cell_size, x, y, color)

                x += cell_size

            y += cell_size

    def _draw_wall(
        self, cell: int, cell_size: int,
        x: int, y: int, color: str
    ) -> None:
        """Draw Wall"""

        if cell & self.NORTH:
            draw_line(self.screen, x, y, x + cell_size, y, color)
        if cell & self.WEST:
            draw_line(self.screen, x, y, x, y + cell_size, color)
        if cell & self.SOUTH:
            draw_line(
                self.screen, x, y + cell_size, x + cell_size,
                y + cell_size, color
            )
        if cell & self.EAST:
            draw_line(
                self.screen, x + cell_size, y, x + cell_size,
                y + cell_size, color
            )

    def _ghosts(self) -> None:
        pass

    def _draw_pacgums(self) -> None:
        pass
