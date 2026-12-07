import pygame
import math


class PacMan:
    # Must match MOVE_DELAY in GameManager so the animation finishes
    # exactly as the next step fires.
    SPEED = 1.0 / 200  # cells per millisecond

    def __init__(self, x: int, y: int):
        self.x = x
        self.y = y

        # Float position in cell-space — only used for rendering.
        self.render_x = float(x)
        self.render_y = float(y)

        self.start = pygame.image.load("characters/images/pacman_images/start.png")
        self.down  = pygame.image.load("characters/images/pacman_images/down.png")
        self.right = pygame.image.load("characters/images/pacman_images/right.png")
        self.left  = pygame.image.load("characters/images/pacman_images/left.png")
        self.up    = pygame.image.load("characters/images/pacman_images/up.png")
        self.image = self.start
        self.eat   = 0

    def move(self, x: int, y: int) -> None:
        if   x > self.x: self.image = self.right
        elif x < self.x: self.image = self.left
        elif y > self.y: self.image = self.down
        elif y < self.y: self.image = self.up
        self.x = x
        self.y = y

    def update_render(self, dt: float) -> None:
        """Advance render_x/y toward the logical grid cell at constant speed."""
        max_step = self.SPEED * dt

        dx = self.x - self.render_x
        self.render_x = (
            float(self.x)
            if abs(dx) <= max_step
            else self.render_x + math.copysign(max_step, dx)
        )

        dy = self.y - self.render_y
        self.render_y = (
            float(self.y)
            if abs(dy) <= max_step
            else self.render_y + math.copysign(max_step, dy)
        )

    def snap_render(self) -> None:
        """Hard-teleport the render position (call this after a reset)."""
        self.render_x = float(self.x)
        self.render_y = float(self.y)

    def get_position(self) -> tuple[int, int]:
        return (self.x, self.y)