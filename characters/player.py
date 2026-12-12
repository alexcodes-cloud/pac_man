import pygame


class PacMan:
    def __init__(self, x: int, y: int, v_x: float, v_y: float) -> None:

        self.speed = 250
        self.eat = 0
        self._init_position(x, y, v_x, v_y)
        self._init_images()

    def move(self, x: int, y: int, target_pxl: int, y_pxl: int) -> None:
        if self.moving:
            return

        if x > self.x:
            self.image = self.right
        elif x < self.x:
            self.image = self.left
        elif y > self.y:
            self.image = self.down
        elif y < self.y:
            self.image = self.up

        self.target_pxl = target_pxl
        self.y_pxl = y_pxl

        self.target_x = x
        self.target_y = y

        self.moving = True

    def get_position(self) -> tuple[int, int]:
        return (self.x, self.y)

    def update(self, dt: float) -> None:
        if not self.moving:
            return

        distance = self.speed * dt

        dx = self.target_pxl - self.visual_x
        dy = self.y_pxl - self.visual_y

        if abs(dx) <= distance and abs(dy) <= distance:
            self.visual_x = self.target_pxl
            self.visual_y = self.y_pxl

            self.x = self.target_x
            self.y = self.target_y

            self.moving = False
            return

        if dx != 0:
            self.visual_x += (1 if dx > 0 else -1) * distance

        if dy != 0:
            self.visual_y += (1 if dy > 0 else -1) * distance

    def _init_images(self) -> None:
        self.start = pygame.image.load("characters/images/pacman_images/start.png")
        self.down = pygame.image.load("characters/images/pacman_images/down.png")
        self.right = pygame.image.load("characters/images/pacman_images/right.png")
        self.left = pygame.image.load("characters/images/pacman_images/left.png")
        self.up = pygame.image.load("characters/images/pacman_images/up.png")
        self.image = self.start

    def _init_position(
        self, x: int, y: int, v_x: int, v_y: int,
        
    ) -> None:
        self.x = x
        self.y = y
        self.visual_x = v_x
        self.visual_y = v_y
        self.target_x = x
        self.target_y = y
        self.target_pxl = v_x
        self.y_pxl = v_y
        self.moving = False

    def _try_move(self) -> None:
        if self.next_direction is None:
            return

        directions = {
            "right": (1, 0),
            "left": (-1, 0),
            "up": (0, -1),
            "down": (0, 1),
        }

        dx, dy = directions[self.next_direction]

        new_x = self.x + dx
        new_y = self.y + dy
        # Need to validate from the core part to check the walls
        # if the move is possible !!!!!!!!!!