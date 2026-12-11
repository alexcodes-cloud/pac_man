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

        self._init_images()

    def move(self, x: int, y: int) -> None:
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

        self.target_x = x
        self.target_y = y

    def get_position(self) -> tuple[int, int]:
        return (self.x, self.y)

    def update(self, dt: float) -> None:
        pass

    def _init_images(self) -> None:
        self.start = pygame.image.load("characters/images/pacman_images/start.png")
        self.down = pygame.image.load("characters/images/pacman_images/down.png")
        self.right = pygame.image.load("characters/images/pacman_images/right.png")
        self.left = pygame.image.load("characters/images/pacman_images/left.png")
        self.up = pygame.image.load("characters/images/pacman_images/up.png")
        self.image = self.start
