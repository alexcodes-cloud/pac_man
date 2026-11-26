import pygame


class View:
    def render(self) -> bool:
        """
            Method That render the curent View
        """
        pass

    def event_handler(self, event: pygame.Event):
        """
            Handle the recieved event base on the View Type .
        """
        pass
