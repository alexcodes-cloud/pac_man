import arcade
from mazegenerator import MazeGenerator


class MazeWindow(arcade.View):
    def __init__(self, pac_man=None):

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
        self.pac_man = pac_man

    def on_draw(self):

        self.clear()
        self.draw_maze()

<<<<<<< HEAD:src/maze_display.py
        self.draw_maze()
        self.draw_pacman()

    def draw_pacman(self):
        offset_x = (self.width - self.maze_w) / 2
        offset_y = (self.height - self.maze_h) / 2

        x = offset_x + self.pac_man.x * self.CELL_SIZE
        y = offset_y + self.maze_h - (self.pac_man.y + 1) * self.CELL_SIZE

        center_x = x + self.CELL_SIZE / 2
        center_y = y + self.CELL_SIZE / 2

        size = self.CELL_SIZE * 0.6

        arcade.draw_texture_rect(
            self.pac_man.image,
            arcade.LBWH(
                center_x - size / 2,
                center_y - size / 2,
                size,
                size
            )
        )


=======
>>>>>>> 642e770fb7b874bd4e1e85042735d393d188fb3e:maze_display.py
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

        if key==arcade.key.UP:
            self.pac_man.image = self.pac_man.up
        elif key==arcade.key.DOWN:
            self.pac_man.image = self.pac_man.down
        elif key==arcade.key.RIGHT:
            self.pac_man.image = self.pac_man.right
            self.pac_man.x += 1
        elif key==arcade.key.LEFT:
            self.pac_man.image = self.pac_man.left

def main():
    view = arcade.Window()
    view.show_view(MazeWindow())
    arcade.run()


if __name__ == "__main__":
    main()
