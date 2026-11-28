try:
    from Views import game_interface
    import pygame

    pygame.init()

    screen = pygame.display.set_mode(size=(1280, 720))
    pygame.display.set_caption("Bak-man ?")

    game = game_interface.MazeUI(screen=screen, w=20,h=15, seed=0)

    running = True

    while running:
        screen.fill("black")

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_ESCAPE:
                    running = False
        game.render()
        pygame.display.flip()


except KeyboardInterrupt:
    print("trl + c !")