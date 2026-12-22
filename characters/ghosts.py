from typing import Any
from pathlib import Path
from collections import deque
from helpers.loder import Loader


class Ghosts:
    """A class used to Define the Ghosts behavior"""
    def __init__(self, x: int, y: int, image: Path, speed: int = 150):
        """A ghost class used either to chases Pac-Man using BFS
        or run to the farthest reachable cell when scared"""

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
        """Reset grid position, pixel position, and all state flags

        Args:
            x: Grid column to place the ghost at
            y: Grid row to place the ghost at
        """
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
        """Set the ghost's visual position to a given screen position

        Args:
            screen_x: The x position on the screen.
            screen_y: The y position on the screen.
        """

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
        """Find the shortest path to a target cell using BFS

        Args:
            current_position: The ``(x, y)`` cell to search from
            target_position: The ``(x, y)`` cell to search for
            maze: The maze grid

        Returns:
            The list of ``(x, y)`` cells from ``current_position`` to
            ``target_position`` inclusive, in order, or an empty list
            if no path exists.
        """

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
        """Start moving the ghost toward an adjacent cell.

        Args:
            x: Target grid column
            y: Target grid row
            target_pxl_x: Target pixel x coordinate to animate toward
            target_pxl_y: Target pixel y coordinate to animate toward
        """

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
        """Advance the ghost's animation by one frame.

        Args:
            dt: Elapsed time in seconds since the last frame
            pacman_position: Pac-Man's current ``(x, y)`` grid cell
            maze: The maze grid
            get_screen_position: Callback that converts a grid cell
                into pixel coordinates
            is_chasing: Whether ghosts are currently scared and should
                flee instead of chase
        """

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
        """Get the ghost's current grid position.

        Returns:
            The ``(x, y)`` grid cell the ghost currently occupies
        """
        return (self.x, self.y)

    def farthest_cell_from(
        self, pacman_position: tuple[int, int], maze: list[list[int]]
    ) -> Any:
        """Find the reachable cell with the greatest distance from Pac-Man

        Runs a full BFS outward from Pac-Man position and returns one
        of the cells with the maximum path length found, used as a
        flee target for scared ghosts

        Args:
            pacman_position: Pac-Man current ``(x, y)`` grid cell
            maze: The maze grid

        Returns:
            The ``(x, y)`` cell that is farthest from ``pacman_position``
        """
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
        """Enable the ghost's scared state and swap its image

        Args:
            is_scared:
                ``True`` to mark the ghost as scared
                ``False`` to return it to its normal chasing state
        """
        self.is_scared = is_scared
        if not self.is_dead:
            self.image = self.scared_image if is_scared else self.normal_image
        if not is_scared:
            self.flee_target = None

    def set_dead(self, is_dead: bool) -> None:
        """Enable the ghost's dead state and swap its image

        Args:
            is_dead:
                ``True`` to mark the ghost as dead (switches to
                    its dead sprite and stops moving
                ``False`` to revive it, restoring image (scared or normal)
        """
        self.is_dead = is_dead
        if is_dead:
            self.image = self.dead_image
            self.moving = False
        else:
            self.image = self.scared_image\
                if self.is_scared else self.normal_image
