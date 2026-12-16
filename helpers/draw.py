from pygame import Surface


def draw_line(
        surface: Surface, x1: int, y1: int,
        x2: int, y2: int, color: tuple
) -> None:
    """Bresenham's Line Algorithm."""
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


def draw_rect(
        surface: Surface, x: int, y: int,
        w: int, h: int, color: tuple,
        fill: bool = False
) -> None:

    if fill:
        for row in range(y, y + h):

            draw_line(surface, x, row, x + w - 1 , row, color)
