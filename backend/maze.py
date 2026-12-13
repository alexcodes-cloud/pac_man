import random
import time
from mazegenerator import MazeGenerator
from characters.player import PacMan
from characters.ghosts import Ghosts


class MazeCore:

    NORTH = 0b0001
    EAST = 0b0010
    SOUTH = 0b0100
    WEST = 0b1000

    def __init__(self, config: dict):
        self.config = config
        self.score_config = config.get("score")
        self.player_config = config.get("player")
        self.hearts = self.player_config.get("hearts")

        self.score = 0
        self.game_over = False
        self.game_won = False

        self._load_level(config.get("levels").pop(0))

    def _load_level(self, level: dict):
        self.level_name = level.get("level")
        self.width = level.get("width")
        self.height = level.get("height")
        self.seed = level.get("seed")
        self.pacgums_count = min(
            level.get("pacgums"),
            self.width * self.height
        )
        self.time_limit = level.get("time_limit")

        self.maze_generator = MazeGenerator(
            (self.width, self.height),
            seed=self.seed
        )
        self.maze = self.maze_generator.maze

        self.characters = []
        self._init_characters()
        self._init_pacgums()

        self.game_timer = time.monotonic()
        self.pause_started = None

        self.level = level.get("level")

    def _init_characters(self):

        pacman_x = (
            self.width // 2 - 1
            if self.width % 2 == 0
            else self.width // 2
        )

        pacman_y = self.height // 2

        self.pacman = PacMan(
            x=pacman_x,
            y=pacman_y,
            v_x=0.0,
            v_y=0.0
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

        self.start_positions = {
            "pacman": self.pacman.get_position(),
            "pinky": self.Pinky.get_position,
            "blinky": self.Blinky.get_position,
            "inky": self.Inky.get_position,
            "clyde": self.Clyde.get_position
        }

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

    def player_move(
        self, new_x: int, new_y: int, next_target_x: int, next_target_y: int
    ) -> bool:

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

        self.pacman.move(
            new_x, new_y, next_target_x, next_target_y
        )

        self._eat_gums()

        return True

    def _eat_gums(self):
        if self.pacman.moving:
            return

        position = self.pacman.get_position()

        if position in self.gums_pos:
            self.gums_pos.discard(position)
            self.pacman.eat += 1
            self.score += self.score_config.get("pacgum")

        elif position in self.super_gums_pos:
            self.super_gums_pos.discard(position)
            self.pacman.eat += 1
            self.score += self.score_config.get("super_pacgum")

    def is_won(self) -> bool:
        return self.pacman.eat == self.gums_total

    def get_remaining_gums(self) -> int:
        """get the remaining time in seconds for the game"""
        return (
            len(self.gums_pos) +
            len(self.super_gums_pos)
        )

    def pause_time(self) -> None:
        """pause_started variable filled with the current time the game stopped at"""
        if self.pause_started is None:
            self.pause_started = time.monotonic()

    def resume_time(self) -> None:
        """
        Resume the game timer after a pause

        Example:
            game_timer = 1000.0        #Original start time
            pause_started = 1020.0     #Paused after 20 seconds

            #Player stays paused for 1 hour
            current_time = 4620.0

            paused_duration = 4620.0 - 1020.0
            # paused_duration = 3600 seconds

            game_timer += paused_duration
            # game_timer = 1000.0 + 3600.0
            # game_timer = 4600.0

            # Player resumes at 4620.0
            # Only 20 seconds of gameplay have elapsed:
            # 4620.0 - 4600.0 = 20 seconds

            # The 1 hour pause is excluded from the game timer
        """
        if self.pause_started is not None:
            paused_duration = time.monotonic() - self.pause_started
            self.game_timer += paused_duration
            self.pause_started = None

    def get_remaining_time(self) -> int:
        """Return the remaining gameplay time in seconds excluding paused time"""
        current_time = (
            self.pause_started
            if self.pause_started is not None
            else time.monotonic()
        )

        elapsed = current_time - self.game_timer

        return max(0, int(self.time_limit - elapsed))

    def is_time_over(self) -> bool:
        """track the time is it over or not, True if over False if not"""
        return self.get_remaining_time() <= 0

    def check_ghost_lose(self) -> bool:
        """checking for all ghost characters if you got ate by them"""

        pacman_position = self.pacman.get_position()
        pacman_target = (self.pacman.target_x, self.pacman.target_y)


        for ghost in self.characters[1:]:
            ghost_position = ghost.get_position
            ghost_target = (ghost.target_x, ghost.target_y)

            same_cell = ghost_position == pacman_position
            crossed_paths = (
                ghost_position == pacman_target and
                ghost_target == pacman_position
            )

            if same_cell or crossed_paths:
                self.hearts -= 1

                if self.hearts <= 0:
                    self.game_over = True
                else:
                    self.reset_game()

                return True

        return False

    def reset_game(self):
        """reset all characters to there original position
        + quick note: told you to add the target stuffs i added them now"""

        for character, (x, y) in [
            (self.pacman, self.start_positions["pacman"]),
            (self.Pinky, self.start_positions["pinky"]),
            (self.Blinky, self.start_positions["blinky"]),
            (self.Inky, self.start_positions["inky"]),
            (self.Clyde, self.start_positions["clyde"]),
        ]:
            character.x = x
            character.y = y
            character.target_x = x
            character.target_y = y
            character.moving = False

        self.pacman.image = self.pacman.start
        self.pacman.direction = "start"
        self.pacman.next_direction = "start"

    def _can_move(self, new_x: int, new_y: int) -> bool:
        """Check whether Pac-Man can move to the target cell."""

        old_x, old_y = self.pacman.get_position()

        if not (0 <= new_x < self.width and
                0 <= new_y < self.height):
            return False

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

        current_cell = self.maze[old_y][old_x]

        return not (current_cell & wall)

    def _load_next_level(self) -> str:
        remain_levels = self.config.get("levels")

        if remain_levels:
            self._load_level(remain_levels.pop(0))
            return "next_level"

        self.game_won = True
        return "won"

    def update_stats(self) -> str:
        if self.game_over:
            return "game_over"

        if self.check_ghost_lose():
            return "game_over" if self.game_over else "hit"

        if self.is_time_over():
            self.game_over = True
            return "time_over"

        self._eat_gums()

        if self.is_won():
            return self._load_next_level()

        return None
