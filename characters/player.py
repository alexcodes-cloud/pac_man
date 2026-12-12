import pygame


class PacMan:
    def __init__(self, x: int, y: int, v_x: float, v_y: float) -> None:

        self.speed = 250
        self.eat = 0
        self._init_position(x, y, v_x, v_y)
        self._init_images()

    def move(self, x: int, y: int, target_pxl_x: int, target_pxl_y: int) -> None:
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

        self.target_pxl_x = target_pxl_x
        self.target_pxl_y = target_pxl_y

        self.target_x = x
        self.target_y = y

        self.moving = True

    def get_position(self) -> tuple[int, int]:
        return (self.x, self.y)

    def update(self, dt: float) -> None:
        if not self.moving:
            return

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
        self.target_pxl_x = v_x
        self.target_pxl_y = v_y
        self.moving = False

    def sync_visual_position(self, screen_x: float, screen_y: float) -> None:
        self.visual_x = screen_x
        self.visual_y = screen_y
        self.target_pxl_x = screen_x
        self.target_pxl_y = screen_y
