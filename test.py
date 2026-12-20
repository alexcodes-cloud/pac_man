import pygame




pygame.init()

screen = pygame.display.set_mode(
    (1280, 720)
)

running = True

def draw_line(start: tuple, end: tuple) -> None:
    pass


while running:
    for event in pygame.event.get():
        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_ESCAPE:
                running = False



