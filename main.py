import pygame
from mazegenerator import MazeGenerator
from draw import draw_line

pygame.init()
screen = pygame.display.set_mode((1280, 720), pygame.RESIZABLE)

running = True

while running:

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
        elif event.type == pygame.KEYDOWN:
            if event.key == pygame.K_ESCAPE:
                running = False
    draw_line(screen, 100, 200, 200, 200, "skyblue")
    pygame.display.flip()

pygame.quit()
