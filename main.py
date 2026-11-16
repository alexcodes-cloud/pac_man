
import pygame
from mazegenerator import MazeGenerator

print(dir(MazeGenerator))

pygame.init()
screen = pygame.display.set_mode((1280, 720), pygame.RESIZABLE)
image = pygame.image.load('gif/pac_man.png').convert_alpha()
running = True

while running:
    screen.fill("#000000")
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
        elif event.type == pygame.KEYDOWN:
            if event.key == pygame.K_ESCAPE:
                running = False
    screen.blit(image, ((screen.get_width() - image.get_width()) / 2, (screen.get_height() - image.get_height()) / 2))
    pygame.display.flip()
