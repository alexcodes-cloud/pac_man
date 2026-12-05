import pygame
from pathlib import Path

class Ghosts:
    def __init__(self, x: int, y: int, image: Path):
        self.x = x
        self.y = y
        self.image = pygame.image.load(image)

    def update(self, pacman_position: tuple[int, int]):
        ...