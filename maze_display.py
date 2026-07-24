import arcade
from mazegenerator import MazeGenerator

CELL_SIZE = 32
WALL_THICKNESS = 3
WALL_COLOR = arcade.color.WHITE

MAZE_WIDTH = 20
MAZE_HEIGHT = 20

WINDOW_WIDTH = MAZE_WIDTH * CELL_SIZE
WINDOW_HEIGHT = MAZE_HEIGHT * CELL_SIZE


class MazeWindow(arcade.Window):
    def __init__(self):
        super().__init__(WINDOW_WIDTH, WINDOW_HEIGHT, "Maze")
        self.background_color = arcade.color.BLACK

        maze_gen = MazeGenerator(size=(MAZE_WIDTH, MAZE_HEIGHT))
        self.maze = maze_gen.maze

    def on_draw(self):
        self.clear()
        for row in range(MAZE_HEIGHT):
            for col in range(MAZE_WIDTH):
                cell = self.maze[row][col]

                x = col * CELL_SIZE
                y = WINDOW_HEIGHT - (row + 1) * CELL_SIZE

                if cell & 1:  # North
                    arcade.draw_line(x, y + CELL_SIZE, x + CELL_SIZE, y + CELL_SIZE, WALL_COLOR, WALL_THICKNESS)
                if cell & 2:  # East
                    arcade.draw_line(x + CELL_SIZE, y, x + CELL_SIZE, y + CELL_SIZE, WALL_COLOR, WALL_THICKNESS)
                if cell & 4:  # South
                    arcade.draw_line(x, y, x + CELL_SIZE, y, WALL_COLOR, WALL_THICKNESS)
                if cell & 8:  # West
                    arcade.draw_line(x, y, x, y + CELL_SIZE, WALL_COLOR, WALL_THICKNESS)


def main():
    MazeWindow()
    arcade.run()


if __name__ == "__main__":
    main()
