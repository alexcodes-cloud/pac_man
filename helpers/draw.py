
from pygame import Surface


class Drawer:
    """
    Provides static drawing methods for basic shapes
    on Pygame surfaces.
    """

    @staticmethod
    def draw_line(
        surface: Surface, start: tuple,
        end: tuple, color: str
    ) -> None:
        """
        Draws a horizontal or vertical line between two points.

        Args:
            surface (Surface): Surface on which to draw the line.
            start (tuple): Starting point as (x, y).
            end (tuple): Ending point as (x, y).
            color (str): Color of the line.

        Returns:
            None
        """
        x1, y1 = start
        x2, y2 = end

        if y1 == y2:
            step = 1 if x1 < x2 else -1
            for x in range(x1, x2 + 1, step):
                surface.set_at((x, y1), color)
                surface.set_at((x, y1+1), color)

        elif x1 == x2:
            step = 1 if y1 < y2 else -1
            for y in range(y1, y2 + 1, step):
                surface.set_at((x1, y), color)
                surface.set_at((x1+1, y), color)

    @staticmethod
    def draw_rect(
        surface: Surface, x: int, y: int,
        w: int, h: int, color: str
    ) -> None:
        """
        Draws a filled rectangle using horizontal lines.

        Args:
            surface (Surface): Surface on which to draw the rectangle.
            x (int): X-coordinate of the rectangle's top-left corner.
            y (int): Y-coordinate of the rectangle's top-left corner.
            w (int): Width of the rectangle in pixels.
            h (int): Height of the rectangle in pixels.
            color (str): Color used to fill the rectangle.

        Returns:
            None
        """
        for row in range(y, y + h):
            Drawer.draw_line(surface, (x, row), (x + w, row), color)
