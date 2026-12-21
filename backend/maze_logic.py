import time
import math
import random
from typing import Any
from pathlib import Path
from characters.player import PacMan
from characters.ghosts import Ghosts
from backend.events import (
    GameEvent, GameEventType
)
from mazegenerator import MazeGenerator


class MazeCore:

    NORTH = 0b0001
    EAST = 0b0010
    SOUTH = 0b0100
    WEST = 0b1000

    def __init__(self, config: dict) -> None:
        self.config = config
        self.score_config = config.get("score", {})
        self.player_config = config.get("player", {})
        self.initial_hearts = self.player_config.get("hearts")
        self.hearts = self.initial_hearts

        self.levels: list[dict] = config.get("levels") or []

        self.score = 0
        self.game_over = False

        self.level_index: int = 0

        self.cheat_keys = {"t", "p", "n"}
        self.pre_cheat = False
        self.is_freezed = False
        self.is_passable = False

        self._load_level(self.levels[self.level_index])
        self.pause_time()

    def _load_level(self, level: dict) -> None:
        self.level_name = level.get("level")
        self.width: int = level.get("width") or 0
        self.height: int = level.get("height") or 0
        self.seed = level.get("seed")
        if level.get("pacgums") == -1:
            self.pacgums_count = (self.width * self.height) - 5
        else:
            self.pacgums_count = level.get("pacgums")
        self.time_limit = level.get("time_limit", 0)

        self.maze_generator = MazeGenerator(
            (self.width, self.height),
            seed=self.seed
        )
        self.maze = self.maze_generator.maze

        self.characters: list[PacMan | Ghosts] = []
        self._init_characters()
        self._init_pacgums()

        self.game_timer = time.monotonic()
        self.pause_started: float | None = None

        self.level = level.get("level")

        self.chasing_until: float | None = None
        self.was_chasing = False
        self.dead_until: dict[Ghosts, float] = {}
        self.pre_cheat = False
        self.is_freezed = False
        self.is_passable = False

    def _init_characters(self) -> None:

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
            image=Path("characters/images/ghosts/pinky.png"),
            speed=145
        )

        self.Inky = Ghosts(
            x=0, y=self.height - 1,
            image=Path("characters/images/ghosts/inky.png"),
            speed=150
        )

        self.Clyde = Ghosts(
            x=self.width - 1,
            y=self.height - 1,
            image=Path("characters/images/ghosts/clyde.png"),
            speed=155
        )

        self.Blinky = Ghosts(
            x=self.width - 1, y=0,
            image=Path("characters/images/ghosts/blinky.png"),
            speed=160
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
            "pinky": self.Pinky.get_position(),
            "blinky": self.Blinky.get_position(),
            "inky": self.Inky.get_position(),
            "clyde": self.Clyde.get_position()
        }

        self.ghost_homes = {
            self.Pinky: self.start_positions["pinky"],
            self.Blinky: self.start_positions["blinky"],
            self.Inky: self.start_positions["inky"],
            self.Clyde: self.start_positions["clyde"],
        }

    def _init_pacgums(self) -> None:

        self.super_gums_pos = set()
        self.gums_pos = set()

        reserved = set()

        for row in range(self.height):
            for col in range(self.width):

                if self.maze[row][col] == 0b1111:
                    reserved.add((col, row))

        for character in self.characters:

            position = character.get_position()

            reserved.add(position)

            if character is not self.pacman:
                self.super_gums_pos.add(position)

        available_cells = [
            (x, y)
            for y in range(self.height)
            for x in range(self.width)
            if (x, y) not in reserved
        ]

        count = self.pacgums_count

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

    def _eat_gums(self) -> None:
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
            self.chasing_until = time.monotonic() + 5

    def is_won(self) -> bool:
        return self.pacman.eat == self.gums_total

    def get_remaining_gums(self) -> int:
        """get the remaining time in seconds for the game"""
        return (
            len(self.gums_pos) +
            len(self.super_gums_pos)
        )

    def pause_time(self) -> None:
        """
            pause_started variable filled with the current
            time the game stoped at
        """
        if self.pause_started is None:
            self.pause_started = time.monotonic()

    def resume_time(self) -> None:
        """
            Resume the game timer after a pause
        """
        if self.pause_started is not None:
            paused_duration = time.monotonic() - self.pause_started
            self.game_timer += paused_duration
            self.pause_started = None

    def get_remaining_time(self) -> int:
        """
            Return the remaining gameplay time in seconds excluding paused time
        """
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

    def check_ghost_lose(self) -> str | None:
        """checking for all ghost characters if you got ate by them"""

        pacman_x = self.pacman.visual_x
        pacman_y = self.pacman.visual_y

        self.eaten_ghosts = []

        for ghost in self.characters[1:]:
            if not isinstance(ghost, Ghosts):
                continue

            if ghost.is_dead:
                continue

            if self.is_passable:
                continue

            dx = ghost.visual_x - pacman_x
            dy = ghost.visual_y - pacman_y
            distance = math.sqrt(dx * dx + dy * dy)

            collision_distance = (
                self.pacman.image.get_width() + ghost.image.get_width()
            ) * 0.50

            if distance <= collision_distance:
                if ghost.is_scared:
                    self._eat_ghost(ghost)
                    self.eaten_ghosts.append(ghost)
                    continue

                self.hearts -= 1
                if self.hearts <= 0:
                    self.game_over = True
                else:
                    self.reset_game()
                return "hit"

        return "eat" if self.eaten_ghosts else None

    def reset_game(self) -> None:
        """reset all characters to there original position
        + quick note: told you to add the target stuffs i added them now"""
        characters: list[tuple[Any, tuple[int, int]]] = [
            (self.pacman, self.start_positions["pacman"]),
            (self.Pinky, self.start_positions["pinky"]),
            (self.Blinky, self.start_positions["blinky"]),
            (self.Inky, self.start_positions["inky"]),
            (self.Clyde, self.start_positions["clyde"]),
        ]

        for character, (x, y) in characters:
            character.x = x
            character.y = y
            character.target_x = x
            character.target_y = y
            character.moving = False

        self.dead_until.clear()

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

    def _load_next_level(self) -> GameEvent:
        self.level_index += 1

        if self.level_index < len(self.levels):
            self._load_level(self.levels[self.level_index])
            return GameEvent(GameEventType.NEXT_LEVEL)

        return GameEvent(
            GameEventType.GAME_OVER,
            message="CONGRATULATION !",
            color="#3CB371",
            score=self.score
        )

    def update_stats(self) -> GameEvent | None:
        if self.game_over:
            return GameEvent(
                GameEventType.GAME_OVER,
                message="Game over!",
                color="#DC143C",
                score=self.score
            )

        event = self.check_ghost_lose()

        if event == "hit":
            if self.game_over:
                return GameEvent(
                    GameEventType.GAME_OVER,
                    message="Game over!",
                    color="#DC143C",
                    score=self.score
                )
            return GameEvent(GameEventType.HIT)

        if event == "eat":
            return GameEvent(GameEventType.EAT_GHOST, score=self.score)

        if self.is_time_over():
            self.game_over = True
            return GameEvent(
                GameEventType.GAME_OVER,
                message="Game over!",
                color="#DC143C",
                score=self.score
            )

        self._update_ghost_images()
        self._update_dead_ghosts()
        self._eat_gums()

        if self.is_won():
            return self._load_next_level()

        return None

    def restart_game(self) -> None:
        """Reset the Game to the first level"""
        self.level_index = 0
        self._load_level(self.levels[self.level_index])
        self.score = 0
        self.game_over = False
        self.hearts = self.initial_hearts
        self.pause_time()

    def is_chasing(self) -> bool:
        """check if the ghosts must start running from you or not"""
        return (
            self.chasing_until is not None
            and time.monotonic() < self.chasing_until
        )

    def set_ghosts_images(self, is_chasing: bool = False) -> None:
        for ghost in self.characters[1:]:
            if isinstance(ghost, Ghosts):
                ghost.set_scared(is_chasing)

    def _update_ghost_images(self) -> None:
        """
            Swap ghost images one time, on the start or the end of the chasing
        """
        currently_chasing = self.is_chasing()

        if currently_chasing != self.was_chasing:
            self.set_ghosts_images(currently_chasing)
            self.was_chasing = currently_chasing

    def _eat_ghost(self, ghost: Ghosts) -> None:
        self.score += self.score_config.get("ghost", 0)

        home_x, home_y = self.ghost_homes[ghost]

        ghost.x = home_x
        ghost.y = home_y
        ghost.target_x = home_x
        ghost.target_y = home_y
        ghost.moving = False
        ghost.set_scared(False)
        ghost.set_dead(True)

        self.dead_until[ghost] = time.monotonic() + 5

    def _update_dead_ghosts(self) -> None:
        """Bring back any ghost who is 5 second dead timer has completed"""
        now = time.monotonic()
        revived = [
            ghost for ghost, revive_at in self.dead_until.items()
            if now >= revive_at
        ]
        for ghost in revived:
            ghost.set_dead(False)
            del self.dead_until[ghost]

    def _freeze_ghosts_time(self) -> None:
        if self.is_freezed:
            self.resume_time()
            self.is_freezed = False
        else:
            self.pause_time()
            self.is_freezed = True

    def _pass_through_ghosts(self) -> None:
        if self.is_passable:
            self.is_passable = False
        else:
            self.is_passable = True

    def _cheat(self, key: str, method: Any = None) -> None:

        if key == "c":
            self.pre_cheat = True
            return
        elif key not in self.cheat_keys:
            self.pre_cheat = False
            return

        if self.pre_cheat and key == "t":
            self._freeze_ghosts_time()
        elif self.pre_cheat and key == "p":
            self._pass_through_ghosts()
        elif self.pre_cheat and key == "n":
            self._load_next_level()
            method()

        self.pre_cheat = False
