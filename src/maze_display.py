import arcade
from mazegenerator import MazeGenerator
from enum import Enum

class Directions(Enum):
    UP = 1
    DOWN = 4
    LEFT = 8
    RIGHT = 2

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
            if self.border_check(self.pac_man.x, self.pac_man.y - 1) and\
                self.wall_check(Directions.UP):
                self.pac_man.y -= 1

        elif key==arcade.key.DOWN:
            self.pac_man.image = self.pac_man.down
            if self.border_check(self.pac_man.x, self.pac_man.y + 1) and\
                self.wall_check(Directions.DOWN):
                self.pac_man.y += 1

        elif key==arcade.key.RIGHT:
            self.pac_man.image = self.pac_man.right
            if self.border_check(self.pac_man.x + 1, self.pac_man.y) and\
                self.wall_check(Directions.RIGHT):
                self.pac_man.x += 1
        elif key==arcade.key.LEFT:
            self.pac_man.image = self.pac_man.left
            if self.border_check(self.pac_man.x - 1, self.pac_man.y) and\
                self.wall_check(Directions.LEFT):
                self.pac_man.x -= 1
    def border_check(self, x, y):
        """
            Use it to check if you out of the border (out of maze range)
        """
        if 0 <= x < self.MAZE_WIDTH and\
            0 <= y < self.MAZE_HEIGHT:
            return True
        return False

    def wall_check(self, direction: str):
        """
            Take the direction where you want to move and check if the wall open or not 
            by binary check
            ex:
            direction == Left == West == (1,0,0,0)
            maze[self.pac_man.y][self.pac_man.x] & 8 ==>  (8 == 0b1000)
            
            if it open well get 0 else 1
            because 1000 & 1000 == 1 ||| 0000 & 1000 == 0

            i do my best to explain hhhh sry if it not clear, (delete the explain whene done with it)
        """
        if direction == Directions.RIGHT:
            if not self.maze[self.pac_man.y][self.pac_man.x] & 2:
                return True
        elif direction == Directions.LEFT:
            if not self.maze[self.pac_man.y][self.pac_man.x] & 8:
                return True
        elif direction == Directions.UP:
            if not self.maze[self.pac_man.y][self.pac_man.x] & 1:
                return True
        elif direction == Directions.DOWN:
            if not self.maze[self.pac_man.y][self.pac_man.x] & 4:
                return True
        return False


def main():
    view = arcade.Window()
    view.show_view(MazeWindow())
    arcade.run()


if __name__ == "__main__":
    main()
