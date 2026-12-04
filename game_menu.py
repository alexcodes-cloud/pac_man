import pygame
from helpers.draw import draw_rect


class Menu:
    def __init__(self):
        self.width = 1280
        self.height = 720

        pygame.init()
        self.screen = pygame.display.set_mode(
            (self.width, self.height)
        )
        pygame.display.set_caption("Pac-Man Menu")

        self.background = pygame.image.load(
            "./resourses/backgound_Menu.jpeg"
        ).convert()

        self.font = pygame.font.Font(None, 40)

        self.buttons = ["PLAY", "LEADERBOARD", "INSTRUCTIONS", "EXIT"]

        self.button_width  = 250
        self.button_height = 60
        self.gap           = 20
        self.selected      = 0

        self.background_color = (16,  31,  64)
        self.selected_color   = (53, 105, 205)
        self.border_color     = (53, 105, 205)
        self.text_color       = (255, 255, 255)

    def draw_button(self, text, x, y, index):
        fill_color = (
            self.selected_color if self.selected == index
            else self.background_color
        )

        draw_rect(
            self.screen,
            x, y,
            self.button_width, self.button_height,
            fill_color,
            fill=True,
            border_radius=10
        )

        for i in range(3):
            draw_rect(
                self.screen,
                x + i, y + i,
                self.button_width - i * 2, self.button_height - i * 2,
                self.border_color,
                fill=False,
                border_radius=10 - i
            )

        text_surface = self.font.render(text, True, self.text_color)
        text_rect = text_surface.get_rect(
            center=(x + self.button_width // 2, y + self.button_height // 2)
        )
        self.screen.blit(text_surface, text_rect)

    def draw(self):
        self.screen.blit(self.background, (0, 0))

        total_height = (
            len(self.buttons) * self.button_height
            + (len(self.buttons) - 1) * self.gap
        )
        start_y  = (self.height - total_height) // 2
        center_x = self.width // 2

        for index, text in enumerate(self.buttons):
            button_y = start_y + index * (self.button_height + self.gap)
            self.draw_button(
                text,
                center_x - self.button_width // 2,
                button_y,
                index
            )

        pygame.display.flip()

    def handle_event(self, event):
        if event.type == pygame.KEYDOWN:

            if event.key in (pygame.K_w, pygame.K_UP):
                self.selected = (self.selected - 1) % len(self.buttons)

            elif event.key in (pygame.K_s, pygame.K_DOWN):
                self.selected = (self.selected + 1) % len(self.buttons)

            elif event.key in (pygame.K_RETURN, pygame.K_SPACE):
                if self.selected == 0:
                    print("PLAY selected!")
                elif self.selected == 1:
                    print("LEADERBOARD selected!")
                elif self.selected == 2:
                    print("INSTRUCTIONS selected!")
                elif self.selected == 3:
                    return False

            elif event.key == pygame.K_ESCAPE:
                return False

        return True


def main():
    menu = Menu()
    running = True

    while running:
        menu.draw()

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False
                break
            if not menu.handle_event(event):
                running = False
                break

    pygame.quit()


if __name__ == "__main__":
    main()