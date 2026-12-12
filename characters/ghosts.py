import pygame
from pathlib import Path
from collections import deque


class Ghosts:
    def __init__(self, x: int, y: int, image: Path, speed: int = 150):
        self.NORTH = 0b0001
        self.SOUTH = 0b0100
        self.WEST = 0b1000
        self.EAST = 0b0010

        self.image = pygame.image.load(image)
        self.speed = speed
        self._init_position(x, y)

    def _init_position(self, x: int, y: int):
        self.x = x
        self.y = y

        self.visual_x = 0.0
        self.visual_y = 0.0

        self.target_pxl_x = 0.0
        self.target_pxl_y = 0.0

        self.target_x = x
        self.target_y = y

        self.moving = False

    def sync_visual_position(self, screen_x: float, screen_y: float):
        self.visual_x = screen_x
        self.visual_y = screen_y
        self.target_pxl_x = screen_x
        self.target_pxl_y = screen_y

    def bfs(self, current_position, target_position, maze):
        queue = deque([current_position])
        visited = {current_position: None}

        while queue:
            (x, y) = queue.popleft()

            if (x, y) == target_position:
                path = []
                pos = (x, y)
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

    def move(self, x: int, y: int, target_pxl_x: float, target_pxl_y: float):
        if self.moving:
            return

        self.target_x = x
        self.target_y = y

        self.target_pxl_x = target_pxl_x
        self.target_pxl_y = target_pxl_y

        self.moving = True

    def update(self, dt: float, pacman_position: tuple[int, int], maze, get_screen_position):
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

        path = self.bfs((self.x, self.y), pacman_position, maze)

        if len(path) < 1:
            print("you lost")
            exit(1)

        if len(path) == 1:
            return


        next_x, next_y = path[1]

        target_pxl, y_pxl = get_screen_position(
            next_x, next_y, self.image.get_width(), self.image.get_height()
        )

        self.move(next_x, next_y, target_pxl, y_pxl)

    @property
    def get_position(self) -> tuple[int, int]:
        return (self.x, self.y)