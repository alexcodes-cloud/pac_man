import pygame


class View:

    def __init__(self, screen) -> None:
        self.screen = screen

    def render(self) -> bool:
        """
            Method That render the current View
        """
        ...

    def handle_event(self, event: pygame.Event):
        """
            Handle the received event base on the View Type .
        """
        ...

    def update(self, dt: float) -> None:
        ...
