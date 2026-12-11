import pygame


class PacMan:
    def __init__(self, x: int, y: int):
        self.x = x
        self.y = y

        self.visual_x = 0.0
        self.visual_y = 0.0
        self.target_x = 0
        self.target_y = 0

        self.speed = 120
        self.eat = 0
        self.moving = False

        self.x_pxl = 0
        self.y_pxl = 0

        self._init_images()

    def move(self, x: int, y: int, x_pxl: float, y_pxl: float) -> None:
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

        self.x_pxl = x_pxl
        self.y_pxl = y_pxl

        self.target_x = x
        self.target_y = y

        self.moving = True

    def get_position(self) -> tuple[int, int]:
        return (self.x, self.y)

    def update(self, dt: float) -> None:
        if not self.moving:
            return

        

    def _init_images(self) -> None:
        self.start = pygame.image.load("characters/images/pacman_images/start.png")
        self.down = pygame.image.load("characters/images/pacman_images/down.png")
        self.right = pygame.image.load("characters/images/pacman_images/right.png")
        self.left = pygame.image.load("characters/images/pacman_images/left.png")
        self.up = pygame.image.load("characters/images/pacman_images/up.png")
        self.image = self.start
