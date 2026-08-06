import arcade
from mazegenerator import MazeGenerator


class MazeWindow(arcade.View):
    def __init__(self):

        super().__init__()
        self.background_color = arcade.color.BLACK
        self.TOP_MARGIN = 80
        self.BOTTOM_MARGIN = 80
        self.available_height = (
            self.height
            - self.TOP_MARGIN
            - self.BOTTOM_MARGIN
        )
        self.WALL_THICKNESS = 6
        self.WALL_COLOR = arcade.color.CYAN
        self.MAZE_WIDTH = 30
        self.MAZE_HEIGHT = 15

        self.CELL_SIZE = min(
            self.width / self.MAZE_WIDTH,
            self.available_height / self.MAZE_HEIGHT
        )

        self.maze_w = self.MAZE_WIDTH * self.CELL_SIZE
        self.maze_h = self.MAZE_HEIGHT * self.CELL_SIZE

        maze_gen = MazeGenerator(
            size=(self.MAZE_WIDTH, self.MAZE_HEIGHT)
        )

        self.maze = maze_gen.maze

    def on_draw(self):

        self.clear()
        self.draw_maze()

    def draw_maze(self):
        for row in range(self.MAZE_HEIGHT):
        
            for col in range(self.MAZE_WIDTH):

                cell = self.maze[row][col]

                offset_x = (self.width - self.maze_w) / 2
                offset_y = (self.height - self.maze_h) / 2

                x = offset_x + col * self.CELL_SIZE
                y = offset_y + self.maze_h - (row + 1) * self.CELL_SIZE

                if cell & 1:  # North
                    arcade.draw_line(
                        x, y + self.CELL_SIZE,
                        x + self.CELL_SIZE,
                        y + self.CELL_SIZE,
                        self.WALL_COLOR,
                        self.WALL_THICKNESS
                    )
                if cell & 2:  # East
                    arcade.draw_line(
                        x + self.CELL_SIZE, y,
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

    def on_key_press(self, key, modifiers):
        if key == arcade.key.ESCAPE or key == arcade.key.M:
            self.window.show_view(self.window.menu)


def main():
    view = arcade.Window()
    view.show_view(MazeWindow())
    arcade.run()


if __name__ == "__main__":
    main()
