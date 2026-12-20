import pygame
from typing import Any


class View:

    def __init__(self, screen: pygame.Surface) -> None:
        self.screen = screen

    def render(self) -> None:
        """
            Method That render the current View
        """
        ...

    def handle_event(self, event: pygame.Event) -> Any:
        """
            Handle the received event base on the View Type .
        """
        ...

    def update(self, dt: float) -> Any:
        ...
