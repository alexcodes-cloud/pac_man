import arcade
from mazegenerator import MazeGenerator


class MazeWindow(arcade.Window):
    def __init__(self):

        super().__init__(
            title="Maze", resizable=True
        )
        self.background_color = arcade.color.BLACK
        self.WALL_THICKNESS = 3
        self.WALL_COLOR = arcade.color.CYAN
        self.MAZE_WIDTH = 30
        self.MAZE_HEIGHT = 15
        self.CELL_SIZE = min(self.width / self.MAZE_WIDTH, self.height - 300 / self.MAZE_HEIGHT)
        self.WINDOW_WIDTH = self.MAZE_WIDTH * self.CELL_SIZE
        self.WINDOW_HEIGHT = self.MAZE_HEIGHT * self.CELL_SIZE

        maze_gen = MazeGenerator(
            size=(self.MAZE_WIDTH, self.MAZE_HEIGHT)
        )

        self.maze = maze_gen.maze

    def on_draw(self):

        self.clear()

        for row in range(self.MAZE_HEIGHT):

            for col in range(self.MAZE_WIDTH):

                cell = self.maze[row][col]

                offset_x = (self.width - self.WINDOW_WIDTH) / 2
                offset_y = (self.height - self.WINDOW_HEIGHT) / 2

                x = offset_x + col * self.CELL_SIZE
                y = offset_y + self.WINDOW_HEIGHT - (row + 1) * self.CELL_SIZE

                if cell & 1:  # North
                    arcade.draw_line(
                        x, y + self.CELL_SIZE,
                        x + self.CELL_SIZE,
                        y + self.CELL_SIZE,
                        self.WALL_COLOR,
                        self.WALL_THICKNESS
                    )
                if cell & 2:  # East
                    arcade.draw_line(x + self.CELL_SIZE,
                        y,
                        x + self.CELL_SIZE,
                        y + self.CELL_SIZE,
                        self.WALL_COLOR,
                        self.WALL_THICKNESS
                    )
                if cell & 4:  # South
                    arcade.draw_line(
                        x, y, x + self.CELL_SIZE, y,
                        self.WALL_COLOR, self.WALL_THICKNESS
                    )
                if cell & 8:  # West
                    arcade.draw_line(
                        x, y, x, y + self.CELL_SIZE,
                        self.WALL_COLOR, self.WALL_THICKNESS
                    )


def main():
    MazeWindow()
    arcade.run()


if __name__ == "__main__":
    main()
