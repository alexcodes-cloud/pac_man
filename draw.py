"""
    This file is for creating our methods that subject forbid like draw line and other ...
"""
from pygame import Surface


def draw_line(
        surface: Surface, x1: int, y1: int,
        x2: int, y2: int, color: str
) -> None:
    """
        Bresenham's Line Algorithm for drawing
        line from starting point (x1, y1) to ending
        point (x2, y2) with given color.
    """

    dx = abs(x2 - x1)
    dy = abs(y2 - y1)

    sx = 1 if x1 < x2 else -1
    sy = 1 if y1 < y2 else -1

    err = dx - dy

    while True:
        surface.set_at((x1, y1), color)

        if x1 == x2 and y1 == y2:
            break

        e2 = 2 * err

        if e2 > -dy:
            err -= dy
            x1 += sx

        if e2 < dx:
            err += dx
            y1 += sy

def draw_circle(
        surface: Surface, cx: int, cy: int,
        r: int, color: str, fill: bool = False
) -> None:
    """
    Bresenham's Circle Algorithm.
    Draws an outline or filled circle.
    """

    x, y, d = 0, r, 3 - 2*r

    while x <= y:

        if fill:
            draw_line(surface, cx-x, cy+y, cx+x, cy+y, color)
            draw_line(surface, cx-x, cy-y, cx+x, cy-y, color)
            draw_line(surface, cx-y, cy+x, cx+y, cy+x, color)
            draw_line(surface, cx-y, cy-x, cx+y, cy-x, color)

        else:
            for a, b in [
                (x, y), (-x, y), (x, -y), (-x, -y),
                (y, x), (-y, x), (y, -x), (-y, -x)
            ]:
                surface.set_at((cx+a, cy+b), color)

        d += 4*x+6 if d < 0 else 4*(x-y)+10
        x += 1

        if d >= 0:
            y -= 1