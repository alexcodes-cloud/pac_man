import pygame


class PacMan:
    def __init__(self, x: int, y: int):
        self.x = x
        self.y = y
        self.image = pygame.image.load("resourses/pacman-right/1.png")

    def move(self, x: int, y: int) -> None:
        self.x = x
        self.y = y
