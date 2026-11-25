import pygame
from mazegenerator import MazeGenerator
from draw import draw_line
from game_interface import MazeUI
pygame.init()
screen = pygame.display.set_mode((1280, 720), pygame.RESIZABLE)

running = True
MAZE = MazeUI(screen, 15, 15, 42)
while running:
    screen.fill('black')

    for event in pygame.event.get():

        if event.type == pygame.QUIT:
            running = False
        elif event.type == pygame.KEYDOWN:
            if event.key == pygame.K_ESCAPE:
                running = False

    running = MAZE.render()

    pygame.display.flip()

pygame.quit()
class Window:
    def __init__(self, width: int, hight: int  ) ->None:
        pass