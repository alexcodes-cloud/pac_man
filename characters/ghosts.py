import pygame
from pathlib import Path
from collections import deque


class Ghosts:
    def __init__(self, x: int, y: int, image: Path):
        self.NORTH = 0b0001
        self.SOUTH = 0b0100
        self.WEST = 0b1000
        self.EAST = 0b0010

        self.x = x
        self.y = y
        self.image = pygame.image.load(image)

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

    def update(self, pacman_position: tuple[int, int], maze):
        path = self.bfs((self.x, self.y), pacman_position, maze)
        if len(path) >= 2:
            self.x, self.y = path[1]

        if (self.x, self.y) == pacman_position:
            print("You lost!")
            exit(1)

    @property
    def get_position(self) -> tuple[int, int]:
        return (self.x, self.y)