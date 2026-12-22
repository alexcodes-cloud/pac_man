import pygame


class View:
    """Base class that defines the methods each game view should implement."""

    def __init__(self, screen: pygame.Surface) -> None:
        """
            Initialize the view with a surface for drawing.

            Args:
                screen: Surface used to draw the view.
        """
        self.screen = screen

    def render(self) -> None:
        """Draw the current view."""
        ...

    def handle_event(self, event: pygame.Event) -> None:
        """
            Handle an event for the current view.

            Args:
                event: Event to process.
        """
        ...

    def update(self, dt: float) -> None:
        """
            Update the view state.

            Args:
                dt: Time elapsed since the previous update.
        """
        ...
