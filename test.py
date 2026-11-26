import pygame


class View:
    def __init__(self, screen, name):
        self.screen = screen
        self.name = name

    def draw(self):
        """Draw the current page."""
        self.screen.fill("black")

    def handle_event(self, event):
        """Handle events belonging to this page."""
        pass


class MainMenu(View):
    def __init__(self, screen):
        super().__init__(screen, "menu")

    def draw(self):
        self.screen.fill("black")

        font = pygame.font.Font(None, 60)
        text = font.render("MAIN MENU", True, "white")
        self.screen.blit(text, (500, 150))

        font = pygame.font.Font(None, 35)
        self.screen.blit(font.render("1 - Play", True, "white"), (550, 300))
        self.screen.blit(font.render("2 - Highscores", True, "white"), (550, 350))

    def handle_event(self, event):
        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_1:
                return "game"
            elif event.key == pygame.K_2:
                return "highscores"


class GameView(View):
    def __init__(self, screen):
        super().__init__(screen, "game")

    def draw(self):
        self.screen.fill("darkblue")

        font = pygame.font.Font(None, 60)
        text = font.render("PACMAN GAME", True, "yellow")
        self.screen.blit(text, (450, 250))

        font = pygame.font.Font(None, 30)
        text = font.render("ESC - Main Menu", True, "white")
        self.screen.blit(text, (500, 400))

    def handle_event(self, event):
        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_ESCAPE:
                return "menu"


class HighscoresView(View):
    def __init__(self, screen):
        super().__init__(screen, "highscores")

    def draw(self):
        self.screen.fill("darkgreen")

        font = pygame.font.Font(None, 60)
        text = font.render("HIGHSCORES", True, "white")
        self.screen.blit(text, (450, 200))

        font = pygame.font.Font(None, 30)
        text = font.render("ESC - Main Menu", True, "white")
        self.screen.blit(text, (500, 400))

    def handle_event(self, event):
        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_ESCAPE:
                return "menu"


class Game:
    def __init__(self):
        pygame.init()

        self.screen = pygame.display.set_mode((1280, 720))
        pygame.display.set_caption("Pacman")

        self.views = {
            "menu": MainMenu(self.screen),
            "game": GameView(self.screen),
            "highscores": HighscoresView(self.screen)
        }

        self.current_view = self.views["menu"]
        self.running = True

    def switch_view(self, view_name):
        if view_name in self.views:
            self.current_view = self.views[view_name]

    def run(self):
        while self.running:
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    self.running = False

                else:
                    next_view = self.current_view.handle_event(event)

                    if next_view:
                        self.switch_view(next_view)

            self.current_view.draw()
            pygame.display.flip()

        pygame.quit()


if __name__ == "__main__":
    game = Game()
    game.run()
