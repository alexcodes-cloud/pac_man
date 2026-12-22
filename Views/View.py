import pygame


class View:
    """
        Inerface that should evry view in the game follow.
    """

    def __init__(self, screen: pygame.Surface) -> None:
        self.screen = screen

    def render(self) -> None:
        """
            Method That render the current View for the GameManger.
        """
        ...

    def handle_event(self, event: pygame.Event) -> None:
        """
            Handle the received event base on the curent.
        """
        ...

    def update(self, dt: float) -> None:
        """
            Update the View state evry dt
            dt = delta time = time of processing evry single frame
        """
        ...
