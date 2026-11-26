from mazegenerator import MazeGenerator
import pygame
from draw import draw_line, draw_circle

NORTH = ""
SOUTH = ""
WEST = ""
EAST = ""

class MazeUI:
    def __init__(self, screen, w: int, h: int, seed: int):
        self.screen = screen
        self.width = w
        self.height = h
        self.generator = MazeGenerator(
            (self.width, self.height),
            seed=seed
        )
        self.lvl = 0
        self.hud_h = 40

    def render(self) -> None:
        """Render Game Logic"""
        running = True
        
        
        while running:
            self.screen.fill("black")
            
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    running = False
                elif event.type == pygame.KEYDOWN:
                    if event.key == pygame.K_ESCAPE:
                        running = False

            # self._draw_maze()
            # fill the circle with the color
            draw_circle(self.screen, 100, 100, 50, "yellow", True)
            # draw the circle without filling
            draw_circle(self.screen, 400, 400, 50, "yellow", False)
            pygame.display.flip()

        return running

    def _draw_maze(self) -> None:
        """
            Draw maze structure and its component .
        """

        maze = self.generator.maze
        start_y = self.hud_h
        cell_size = min(self.screen.width // self.width, (self.screen.height - (start_y * 2)) // self.height)

        start_x = (self.screen.width - (self.width * cell_size)) // 2
        y = start_y
        
        for row in range(self.height):
            x = start_x
            for col in range(self.width):
                cell = maze[row][col]

                if cell & 0b0001:
                    draw_line(self.screen, x, y, x + cell_size, y, 'red')
                if cell & 0b1000:
                    draw_line(self.screen, x, y, x, y + cell_size, "red")
                if cell & 0b0100:
                    draw_line(self.screen, x, y + cell_size, x + cell_size, y + cell_size, "red")
                if cell & 0b0010:
                    draw_line(self.screen, x + cell_size, y, x + cell_size, y + cell_size, "red")
                x += cell_size
            y += cell_size


    def _ghosts(self) -> None:
        pass

    def _draw_pacgums(self) -> None:
        pass
