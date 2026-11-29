import pygame


class View:
    def render(self) -> bool:
        """
            Method That render the current View
        """
        ...

    def event_handler(self, event: pygame.Event):
        """
            Handle the received event base on the View Type .
        """
        ...
