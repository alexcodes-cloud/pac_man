import pygame


class PacMan:
    def __init__(self, x: int, y: int):
        self.x = x
        self.y = y
        self.start = pygame.image.load("characters/images/pacman_images/start.png")
        self.down = pygame.image.load("characters/images/pacman_images/down.png")
        self.right = pygame.image.load("characters/images/pacman_images/right.png")
        self.left = pygame.image.load("characters/images/pacman_images/left.png")
        self.up = pygame.image.load("characters/images/pacman_images/up.png")
        self.image = self.start
        self.eat = 0

    def move(self, x: int, y: int) -> None:
        if x > self.x:
            self.image = self.right
        elif x < self.x:
            self.image = self.left
        elif y > self.y:
            self.image = self.down
        elif y < self.y:
            self.image = self.up

        self.x = x
        self.y = y

    def get_position(self) -> tuple[int, int]:
        return (self.x, self.y)