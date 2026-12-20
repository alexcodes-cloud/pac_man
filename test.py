import pygame




pygame.init()

screen = pygame.display.set_mode(
    (1280, 720)
)

running = True


while running:
    for event in pygame.event.get():
        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_ESCAPE:
                running = False
    draw_line(screen, (0, 200), (300, 300), "yellow")

    # pygame.draw.line(screen, "red", (100, 100), (100, 200))

    pygame.display.flip()

