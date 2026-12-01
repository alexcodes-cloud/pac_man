from Views.interface import View
import pygame

class Menu(View):
    def __init__(self, screen):
        super().__init__(screen)

    def render(self) -> None:
        self.screen.fill('red')

    def event_handling(self, event) -> None:
        if event == pygame.K_m:
            pass