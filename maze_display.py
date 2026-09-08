import arcade
import random
from mazegenerator import MazeGenerator
from enum import Enum


class Directions(Enum):
    UP = 1
    DOWN = 4
    LEFT = 8
    RIGHT = 2


class MazeView(arcade.View):
    def __init__(
            self,
            pac_man,
            width: int,
            height: int,
            pacgums_num: int
            ) -> None:

        super().__init__()
        self.WALL_COLOR = arcade.color.CYAN
        self.background_color = arcade.color.BLACK
        self.MARGIN = 120
        self.WALL_THICKNESS = 8
        self.MAZE_WIDTH = width
        self.MAZE_HEIGHT = height

        self.available_height = self.height - self.MARGIN

        self.pacgums_num = pacgums_num

        self.CELL_SIZE = min(
            self.width / self.MAZE_WIDTH,
            self.available_height / self.MAZE_HEIGHT
        )

        self.maze_w = self.MAZE_WIDTH * self.CELL_SIZE
        self.maze_h = self.MAZE_HEIGHT * self.CELL_SIZE

        maze_gen = MazeGenerator(
            size=(self.MAZE_WIDTH, self.MAZE_HEIGHT)
        )
        print(maze_gen)
        self.maze = maze_gen.maze
        self.pac_man = pac_man

        data = []
        for row in range(self.MAZE_HEIGHT):
            for col in range(self.MAZE_WIDTH):
                if self.maze[row][col] != 15:
                    data.append((col, row))
        """Crash was happen before this if if the number of pacgums larger then
            cells random raise an error so if it larger make as the max (pacgums == to cells number)
            add in parsing but for each level chech the cell number then decide ans make sure to 
            remove 18 (42) cells.
        """
        if self.pacgums_num > len(data) - 18:
            self.pacgums_num = len(data)
        
        self.pacgums = set(random.sample(data, self.pacgums_num))
        """
            Convert it to set to make it O(1) search i case we have a huge amount 
            of pacgums 
        """

        self.pacgums_eaten = 0

    def on_draw(self):

        self.clear()
        self.draw_maze()
        self.draw_pacman()

    def on_update(self, delta_time):
        """
            i add this method to solve the game logic 
            like what happen in each state ans some future stuff we well 
            descover it 
        """
        pos = (self.pac_man.x, self.pac_man.y)
        if pos in self.pacgums:
            self.pacgums.remove(pos)
            self.pacgums_eaten += 1

            if self.pacgums_eaten == self.pacgums_num:
                arcade.exit()
                print("\033[32mYou've completed the game successfully !\033[0m")
    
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
        offset_x = (self.width - self.maze_w) / 2
        offset_y = (self.height - self.maze_h) / 2
        
        for row in range(self.MAZE_HEIGHT):
            for col in range(self.MAZE_WIDTH):

                cell = self.maze[row][col]


                x = offset_x + col * self.CELL_SIZE
                y = offset_y + self.maze_h - (row + 1) * self.CELL_SIZE

                center_x = x + self.CELL_SIZE / 2
                center_y = y + self.CELL_SIZE / 2

                if (col, row) in self.pacgums:
                    arcade.draw_circle_filled(
                        center_x,
                        center_y,
                        self.CELL_SIZE * 0.08,
                        arcade.color.YELLOW
                    )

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
        if key == arcade.key.ESCAPE or\
              key == arcade.key.M:
            self.window.show_view(self.window.menu)

        if key == arcade.key.UP or \
                key == arcade.key.W:
            self.pac_man.image = self.pac_man.up
            if self.wall_check(Directions.UP):
                self.pac_man.y -= 1

        elif key == arcade.key.DOWN or\
                key == arcade.key.S:
            self.pac_man.image = self.pac_man.down
            if self.wall_check(Directions.DOWN):
                self.pac_man.y += 1

        elif key == arcade.key.RIGHT or\
                key == arcade.key.D:
            self.pac_man.image = self.pac_man.right
            if self.wall_check(Directions.RIGHT):
                self.pac_man.x += 1

        elif key == arcade.key.LEFT or\
                key == arcade.key.A:
            self.pac_man.image = self.pac_man.left
            if self.wall_check(Directions.LEFT):
                self.pac_man.x -= 1


    def wall_check(self, direction: str):
        """
            Take the direction where you want to move and check
            if the wall open or not by binary check
        """
        if direction == Directions.RIGHT:
            if 0 <= self.pac_man.x + 1 < self.MAZE_WIDTH and\
                    not self.maze[self.pac_man.y][self.pac_man.x] & 2:
                return True
        elif direction == Directions.LEFT:
            if 0 <= self.pac_man.x - 1 < self.MAZE_WIDTH and\
                    not self.maze[self.pac_man.y][self.pac_man.x] & 8:
                return True
        elif direction == Directions.UP:
            if 0 <= self.pac_man.y - 1 < self.MAZE_WIDTH and\
                    not self.maze[self.pac_man.y][self.pac_man.x] & 1:
                return True
        elif direction == Directions.DOWN:
            if 0 <= self.pac_man.y + 1 < self.MAZE_WIDTH and\
                    not self.maze[self.pac_man.y][self.pac_man.x] & 4:
                return True
        return False


def main():
    view = arcade.Window()
    view.show_view(MazeWindow())
    arcade.run()


if __name__ == "__main__":
    main()
