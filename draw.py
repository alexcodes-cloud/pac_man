"""
    This file is for creating our methods that subject forbed like draw line and other ...
"""
from typing import Any


def draw_line(
        surface: Any, x1: int, y1: int,
        x2: int, y2: int, color: Any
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


# We still need draw circle for the pacgums