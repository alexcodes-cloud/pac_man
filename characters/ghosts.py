import pygame
import math
from pathlib import Path
from collections import deque


class Ghost:
    """Shared BFS, render interpolation, and update loop."""

    NORTH = 0b0001
    EAST  = 0b0010
    SOUTH = 0b0100
    WEST  = 0b1000

    SPEED = 1.0 / 500  # cells per millisecond — matches GHOST_DELAY

    def __init__(self, x: int, y: int, image: Path, maze_w: int, maze_h: int):
        self.x = x
        self.y = y
        self.render_x = float(x)
        self.render_y = float(y)
        self.image = pygame.image.load(image)
        self.maze_w = maze_w
        self.maze_h = maze_h

    # ------------------------------------------------------------------ #
    #  Target — the only thing subclasses need to override                 #
    # ------------------------------------------------------------------ #

    def _get_target(
        self,
        pacman_x: int, pacman_y: int,
        pacman_dx: int, pacman_dy: int,
        blinky_x: int, blinky_y: int,
    ) -> tuple[int, int]:
        """Default: head straight for Pac-Man."""
        return (pacman_x, pacman_y)

    def _clamp(self, x: int, y: int) -> tuple[int, int]:
        """Keep target inside maze bounds so BFS always finds it."""
        return (
            max(0, min(self.maze_w - 1, x)),
            max(0, min(self.maze_h - 1, y)),
        )

    # ------------------------------------------------------------------ #
    #  Pathfinding                                                         #
    # ------------------------------------------------------------------ #

    def bfs(self, start: tuple, goal: tuple, maze) -> list:
        queue   = deque([start])
        visited = {start: None}

        while queue:
            x, y = queue.popleft()
            if (x, y) == goal:
                path, pos = [], (x, y)
                while pos is not None:
                    path.append(pos)
                    pos = visited[pos]
                path.reverse()
                return path

            for nx, ny, wall in [
                (x,     y - 1, self.NORTH),
                (x,     y + 1, self.SOUTH),
                (x - 1, y,     self.WEST),
                (x + 1, y,     self.EAST),
            ]:
                if not (maze[y][x] & wall) and (nx, ny) not in visited:
                    visited[(nx, ny)] = (x, y)
                    queue.append((nx, ny))
        return []

    def update(
        self,
        pacman_pos: tuple[int, int],
        pacman_dir: tuple[int, int],
        blinky_pos: tuple[int, int],
        maze,
    ) -> None:
        px, py = pacman_pos
        dx, dy = pacman_dir
        bx, by = blinky_pos
        target = self._clamp(*self._get_target(px, py, dx, dy, bx, by))
        path = self.bfs((self.x, self.y), target, maze)
        if len(path) >= 2:
            self.x, self.y = path[1]

    # ------------------------------------------------------------------ #
    #  Render interpolation                                                #
    # ------------------------------------------------------------------ #

    def update_render(self, dt: float) -> None:
        max_step = self.SPEED * dt

        dx = self.x - self.render_x
        self.render_x = (
            float(self.x) if abs(dx) <= max_step
            else self.render_x + math.copysign(max_step, dx)
        )

        dy = self.y - self.render_y
        self.render_y = (
            float(self.y) if abs(dy) <= max_step
            else self.render_y + math.copysign(max_step, dy)
        )

    def snap_render(self) -> None:
        self.render_x = float(self.x)
        self.render_y = float(self.y)

    @property
    def get_position(self) -> tuple[int, int]:
        return (self.x, self.y)


# ------------------------------------------------------------------ #
#  Personalities                                                       #
# ------------------------------------------------------------------ #

class Blinky(Ghost):
    """
    Shadow — always targets Pac-Man's exact cell.
    The reference point every other ghost depends on.
    """
    # def _get_target(self, px, py, dx, dy, bx, by):
    #     return (px, py)


class Pinky(Ghost):
    """
    Speedy — targets 4 cells ahead of Pac-Man's current direction.
    Tries to cut Pac-Man off rather than chase from behind.
    """
    # def _get_target(self, px, py, dx, dy, bx, by):
    #     return (px + dx * 4, py + dy * 4)


class Inky(Ghost):
    """
    Bashful — flanks using a vector from Blinky through a point
    2 cells ahead of Pac-Man.  Harmless alone, dangerous with Blinky.

        pivot  = PacMan + 2 * direction
        target = pivot + (pivot - Blinky)   ← reflect Blinky through pivot
    """
    # def _get_target(self, px, py, dx, dy, bx, by):
    #     pivot_x = px + dx * 2
    #     pivot_y = py + dy * 2
    #     return (
    #         pivot_x + (pivot_x - bx),
    #         pivot_y + (pivot_y - by),
    #     )


class Clyde(Ghost):
    """
    Pokey — chases like Blinky when more than 8 cells away,
    but retreats to his scatter corner (bottom-left) when close.
    Keeps him from being too effective by himself.
    """
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self._corner = (0, self.maze_h - 1)

    # def _get_target(self, px, py, dx, dy, bx, by):
    #     dist = abs(self.x - px) + abs(self.y - py)
    #     return (px, py) if dist > 8 else self._corner