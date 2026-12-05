import pygame


class PacMan:
    def __init__(self, x: int, y: int):
        self.x = x
        self.y = y
        self.image = pygame.image.load("characters/images/pacman_images/up.png")

    def move(self, x: int, y: int) -> None:
        self.x = x
        self.y = y
