
import random

from mazegenerator import MazeGenerator
from characters.player import PacMan
from characters.ghosts import Ghosts


class MazeCore:

    NORTH = 0b0001
    EAST = 0b0010
    SOUTH = 0b0100
    WEST = 0b1000

    def __init__(self, config: dict):

        self.level = config.get("levels").pop(0)

        self.level_name = self.level.get("level")
        self.width = self.level.get("height")
        self.height = self.level.get("width")
        self.seed = self.level.get("seed")

        self.pacgums_count = min(
            self.level.get("pacgums"),
            self.width * self.height
        )

        self.time = self.level.get("time_limit")

        self.maze_generator = MazeGenerator(
            (self.width, self.height),
            seed=self.seed
        )

        self.maze = self.maze_generator.maze

        self.characters = []

        self._init_characters()
        self._init_pacgums()

    def _init_characters(self):

        pacman_x = (
            self.width // 2 - 1
            if self.width % 2 == 0
            else self.width // 2
        )

        pacman_y = self.height // 2

        self.pacman = PacMan(
            x=pacman_x,
            y=pacman_y
        )

        self.Pinky = Ghosts(
            x=0, y=0,
            image="characters/images/ghosts/pinky.png"
        )

        self.Blinky = Ghosts(
            x=self.width - 1, y=0,
            image="characters/images/ghosts/blinky.png"
        )

        self.Inky = Ghosts(
            x=0, y=self.height - 1,
            image="characters/images/ghosts/inky.png"
        )

        self.Clyde = Ghosts(
            x=self.width - 1,
            y=self.height - 1,
            image="characters/images/ghosts/clyde.png"
        )

        self.characters = [
            self.pacman,
            self.Pinky,
            self.Blinky,
            self.Inky,
            self.Clyde
        ]

    def _init_pacgums(self):

        self.super_gums_pos = set()
        self.gums_pos = set()

        reserved = set()

        for row in range(self.height):
            for col in range(self.width):

                if self.maze[row][col] == 0b1111:
                    reserved.add((col, row))

        for character in self.characters:

            position = character.get_position

            reserved.add(position)

            if character is not self.pacman:
                self.super_gums_pos.add(position)

        available_cells = [
            (x, y)
            for y in range(self.height)
            for x in range(self.width)
            if (x, y) not in reserved
        ]

        if self.pacgums_count == -1:

            self.gums_pos = set(available_cells)

        else:

            count = min(
                self.pacgums_count,
                len(available_cells)
            )

            self.gums_pos = set(
                random.sample(available_cells, count)
            )

        self.gums_total = (
            len(self.gums_pos) +
            len(self.super_gums_pos)
        )

    def player_move(self, new_x: int, new_y: int) -> bool:

        old_x, old_y = self.pacman.get_position()

        if not (0 <= new_x < self.width and
                0 <= new_y < self.height):
            return False

        current_cell = self.maze[old_y][old_x]

        if new_x > old_x:
            wall = self.EAST
        elif new_x < old_x:
            wall = self.WEST
        elif new_y > old_y:
            wall = self.SOUTH
        elif new_y < old_y:
            wall = self.NORTH
        else:
            return False

        if current_cell & wall:
            return False

        self.pacman.move(new_x, new_y)

        self._eat_gums()

        return True

    def _eat_gums(self):

        position = self.pacman.get_position()

        if position in self.gums_pos:
            self.gums_pos.discard(position)
            self.pacman.eat += 1

        elif position in self.super_gums_pos:
            self.super_gums_pos.discard(position)
            self.pacman.eat += 1

    def is_won(self) -> bool:
        return self.pacman.eat == self.gums_total

    def get_remaining_gums(self) -> int:
        return (
            len(self.gums_pos) +
            len(self.super_gums_pos)
        )
