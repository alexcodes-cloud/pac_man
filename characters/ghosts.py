from typing import Any
from pathlib import Path
from collections import deque
from helpers.loder import Loader


class Ghosts:
    def __init__(self, x: int, y: int, image: Path, speed: int = 150):
        self.NORTH = 0b0001
        self.SOUTH = 0b0100
        self.WEST = 0b1000
        self.EAST = 0b0010

        self.running_img = "characters/images/ghosts/run.png"
        self.dead_img = "characters/images/ghosts/dead.png"
        self.speed = speed

        self.normal_image = Loader.load_image(image)
        self.scared_image = Loader.load_image(self.running_img)
        self.dead_image = Loader.load_image(self.dead_img)
        self.image = self.normal_image

        self._init_position(x, y)

    def _init_position(self, x: int, y: int) -> None:
        self.x = x
        self.y = y

        self.visual_x = 0.0
        self.visual_y = 0.0

        self.target_pxl_x = 0.0
        self.target_pxl_y = 0.0

        self.target_x = x
        self.target_y = y

        self.moving = False
        self.is_scared = False
        self.is_dead = False
        self.flee_target = None

    def sync_visual_position(self, screen_x: float, screen_y: float) -> None:
        self.visual_x = screen_x
        self.visual_y = screen_y
        self.target_pxl_x = screen_x
        self.target_pxl_y = screen_y

    def bfs(
        self,
        current_position: tuple[int, int],
        target_position: tuple[int, int],
        maze: list[list[int]]
    ) -> list[tuple[int, int]]:
        queue = deque([current_position])
        visited: dict[
            tuple[int, int],
            tuple[int, int] | None
        ] = {current_position: None}

        while queue:
            (x, y) = queue.popleft()

            if (x, y) == target_position:
                path = []
                pos: tuple[int, int] | None = (x, y)
                while pos is not None:
                    path.append(pos)
                    pos = visited[pos]
                path.reverse()
                return path

            if maze[y][x] & self.NORTH == 0:
                n = (x, y - 1)
                if n not in visited:
                    visited[n] = (x, y)
                    queue.append(n)

            if maze[y][x] & self.SOUTH == 0:
                n = (x, y + 1)
                if n not in visited:
                    visited[n] = (x, y)
                    queue.append(n)

            if maze[y][x] & self.WEST == 0:
                n = (x - 1, y)
                if n not in visited:
                    visited[n] = (x, y)
                    queue.append(n)

            if maze[y][x] & self.EAST == 0:
                n = (x + 1, y)
                if n not in visited:
                    visited[n] = (x, y)
                    queue.append(n)

        return []

    def move(
        self, x: int, y: int, target_pxl_x: float, target_pxl_y: float
    ) -> None:
        if self.moving:
            return

        self.target_x = x
        self.target_y = y

        self.target_pxl_x = target_pxl_x
        self.target_pxl_y = target_pxl_y

        self.moving = True

    def update(
        self, dt: float,
        pacman_position: tuple[int, int],
        maze: list[list[int]],
        get_screen_position: Any,
        is_chasing: bool
    ) -> None:
        if self.is_dead:
            return

        if self.moving:
            distance = self.speed * dt

            dx = self.target_pxl_x - self.visual_x
            dy = self.target_pxl_y - self.visual_y

            if abs(dx) <= distance and abs(dy) <= distance:
                self.visual_x = self.target_pxl_x
                self.visual_y = self.target_pxl_y

                self.x = self.target_x
                self.y = self.target_y

                self.moving = False
                return

            if dx != 0:
                self.visual_x += (1 if dx > 0 else -1) * distance

            if dy != 0:
                self.visual_y += (1 if dy > 0 else -1) * distance
            return

        if is_chasing:
            if self.flee_target is None:
                self.flee_target = self.farthest_cell_from(
                    pacman_position,
                    maze
                )
            target: Any = self.flee_target
        else:
            target = pacman_position

        path = self.bfs((self.x, self.y), target, maze)

        if len(path) < 2:
            return

        next_x, next_y = path[1]

        target_pxl, y_pxl = get_screen_position(
            next_x, next_y, self.image.get_width(), self.image.get_height()
        )

        self.move(next_x, next_y, target_pxl, y_pxl)

    def get_position(self) -> tuple[int, int]:
        return (self.x, self.y)

    def farthest_cell_from(
        self, pacman_position: tuple[int, int], maze: list[list[int]]
    ) -> Any:
        """BFS running from Pac-Man, return the cell with max distance"""
        queue = deque([pacman_position])
        visited = {pacman_position: 0}

        while queue:
            (x, y) = queue.popleft()
            d = visited[(x, y)]

            neighbors = []
            if maze[y][x] & self.NORTH == 0:
                neighbors.append((x, y - 1))
            if maze[y][x] & self.SOUTH == 0:
                neighbors.append((x, y + 1))
            if maze[y][x] & self.WEST == 0:
                neighbors.append((x - 1, y))
            if maze[y][x] & self.EAST == 0:
                neighbors.append((x + 1, y))

            for n in neighbors:
                if n not in visited:
                    visited[n] = d + 1
                    queue.append(n)

        max_d = max(visited.values())
        farthest = [pos for pos, d in visited.items() if d == max_d]
        return farthest[0]

    def set_scared(self, is_scared: bool) -> None:
        """
            Swap images between normal and running image and track ghost state
        """
        self.is_scared = is_scared
        if not self.is_dead:
            self.image = self.scared_image if is_scared else self.normal_image
        if not is_scared:
            self.flee_target = None

    def set_dead(self, is_dead: bool) -> None:
        """
            Swap to the dead image and freeze the ghost on its place
            or restore it to normal or scared once it's done being dead
        """
        self.is_dead = is_dead
        if is_dead:
            self.image = self.dead_image
            self.moving = False
        else:
            self.image = self.scared_image\
                if self.is_scared else self.normal_image
