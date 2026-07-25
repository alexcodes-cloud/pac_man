import arcade
from mazegenerator import MazeGenerator


class MazeWindow(arcade.Window):
    def __init__(self):

        self.background_color = arcade.color.BLACK
        self.CELL_SIZE = 32
        self.WALL_THICKNESS = 3
        self.WALL_COLOR = arcade.color.CYAN
        self.MAZE_WIDTH = 20
        self.MAZE_HEIGHT = 20
        self.WINDOW_WIDTH = self.MAZE_WIDTH * self.CELL_SIZE
        self.WINDOW_HEIGHT =self.MAZE_HEIGHT * self.CELL_SIZE

        super().__init__(self.WINDOW_WIDTH, self.WINDOW_HEIGHT, "Maze", resizable=True)

        maze_gen = MazeGenerator(
            size=(self.MAZE_WIDTH, self.MAZE_HEIGHT)
        )

        self.maze = maze_gen.maze

    def on_draw(self):

        self.clear()

        for row in range(self.MAZE_HEIGHT):

            for col in range(self.MAZE_WIDTH):
                cell = self.maze[row][col]

                x = col * self.CELL_SIZE
                y = self.WINDOW_HEIGHT - (row + 1) * self.CELL_SIZE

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
